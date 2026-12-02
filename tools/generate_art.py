#!/usr/bin/env python3
"""Generate game art through the OpenAI Images API, using the same prompts as ART_PROMPTS.md.

New pictures always land in art/drafts/ first. Once a draft has been reviewed,
`promote` copies it to its final path (and crops expression sheets into 4 faces).

Grown-ups only. Needs OPENAI_API_KEY for a dedicated project key with a budget, exported
on its own (never source another project's .env). See README "Art pipeline (grown-ups)".
Needs Python 3.8+ and `pip install -r tools/requirements.txt`.

    python3 tools/generate_art.py gen G-01 --add "The flag has no words."   # redo one picture
    python3 tools/generate_art.py gen --mvp --dry-run       # what would be sent; free
    python3 tools/generate_art.py promote G-01 latest       # or: promote G-01 v3
    python3 tools/generate_art.py prompt G-01               # print the prompt; free
    python3 tools/generate_art.py status                    # progress and estimated spend
    python3 tools/generate_art.py check                     # offline self-test

Group runs (--mvp/--optional/--all) skip finished pictures unless --redo is given.
Every paid run shows the estimated cost, asks before spending and stops at --max-cost.
"""

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_art_prompts as bap  # noqa: E402

ROOT = bap.ROOT
DRAFTS = ROOT / "art" / "drafts"
LOG = DRAFTS / "_generation_log.jsonl"          # local, gitignored: every API call
MANIFEST = ROOT / "art" / "manifest.jsonl"      # committed: how each final was made
API = "https://api.openai.com/v1/images"

SIZE = {"Landscape 3:2": "1536x1024", "Portrait 2:3": "1024x1536", "Square 1:1": "1024x1024"}

MODEL = os.environ.get("ART_MODEL", "gpt-image-2.6-sunburst")
# Standard prices per 1M tokens, checked 2026-12 (developers.openai.com/api/docs/pricing). Estimates only:
# the OpenAI usage dashboard is the real bill.
PRICE = {"gpt-image-2.6-sunburst": {"text_in": 5.0, "image_in": 8.0, "image_out": 30.0}}
EST_PER_IMAGE = 0.07   # observed ~$0.06 per image at quality=high
RETRY_STATUS = {429, 500, 502, 503}   # never 504: the image may still be made and billed


def sha256(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode("utf-8")).hexdigest()


def rel(path):
    return str(Path(path).relative_to(ROOT))


def ref_path(ref):
    return ROOT / bap.split_ref(ref)[0]


def missing_refs(p):
    return [bap.split_ref(r)[0] for r in p["refs"] if not ref_path(r).exists()]


def is_done(p):
    return (ROOT / p["file"]).exists()


def drafts_for(p):
    """Every draft for this picture: <stem>__anything.png (numbered tries are __vN)."""
    return sorted(DRAFTS.glob(f"{Path(p['file']).stem}__*.png"))


def next_draft_path(p):
    stem = Path(p["file"]).stem
    used = [int(m.group(1)) for f in drafts_for(p) if (m := re.search(r"__v(\d+)\.png$", f.name))]
    return DRAFTS / f"{stem}__v{max(used, default=0) + 1}.png"


def save_new(p, data):
    """Write a new numbered draft without ever overwriting one (safe with two runs at once)."""
    while True:
        out = next_draft_path(p)
        try:
            with out.open("xb") as f:
                f.write(data)
            return out
        except FileExistsError:
            continue


def redact(text):
    return re.sub(r"(sk-[A-Za-z0-9_*\-]{4,}|org-[A-Za-z0-9]+|proj_[A-Za-z0-9]+)", "[redacted]", text)


def estimate_cost(usage, model=MODEL, had_refs=False):
    if not usage:
        return None
    price = PRICE.get(model) or next(iter(PRICE.values()))
    din = usage.get("input_tokens_details")
    if din:
        cost_in = din.get("text_tokens", 0) * price["text_in"] + din.get("image_tokens", 0) * price["image_in"]
    else:  # no breakdown: be conservative when reference images were sent
        cost_in = usage.get("input_tokens", 0) * (price["image_in"] if had_refs else price["text_in"])
    dout = usage.get("output_tokens_details")
    if dout:
        cost_out = dout.get("image_tokens", 0) * price["image_out"] + dout.get("text_tokens", 0) * price["text_in"]
    else:
        cost_out = usage.get("output_tokens", 0) * price["image_out"]
    return round((cost_in + cost_out) / 1e6, 4)


def generate(p, prompt, args, key):
    import requests  # only needed for paid runs

    size = SIZE[bap.SHAPES[p["fmt"]]]
    refs = [ref_path(r) for r in p["refs"]]
    headers = {"Authorization": f"Bearer {key}"}
    fields = {"model": args.model, "prompt": prompt, "size": size, "quality": args.quality,
              "n": str(args.n), "output_format": "png"}
    if bap.is_transparent(p):
        fields["background"] = "transparent"
    payload = [("image[]", (r.name, r.read_bytes(), "image/png")) for r in refs]   # read once, nothing left open
    err = "no attempt made"
    for attempt in range(3):
        try:
            if payload:
                resp = requests.post(f"{API}/edits", headers=headers, data=fields, files=payload, timeout=(15, 600))
            else:
                resp = requests.post(f"{API}/generations", headers=headers, json=dict(fields, n=args.n),
                                     timeout=(15, 600))
        except requests.ConnectionError as e:   # includes ConnectTimeout: nothing was sent, safe to retry
            err = f"connection failed: {type(e).__name__}"
        except requests.ReadTimeout:
            return {"error": "timed out waiting for the image; not retrying (it may still be billed)", "maybe_billed": True}
        except requests.RequestException as e:
            return {"error": redact(str(e))[:300]}
        else:
            if resp.ok:
                try:
                    return resp.json()
                except ValueError:
                    return {"error": f"HTTP {resp.status_code}: response was not JSON", "maybe_billed": True}
            try:
                e = resp.json().get("error") or {}
                msg = f"{e.get('code') or e.get('type')}: {e.get('message', '')}"
            except ValueError:
                msg = resp.text[:200]
            err = redact(f"HTTP {resp.status_code} {msg}")[:300]
            if resp.status_code not in RETRY_STATUS:
                break
            if attempt < 2:
                time.sleep(float(resp.headers.get("Retry-After", 10 * (attempt + 1))))
            continue
        if attempt < 2:
            time.sleep(10 * (attempt + 1))
    return {"error": err}


def find(pid):
    p = next((x for x in bap.P if x["id"] == pid.upper()), None)
    if not p:
        raise SystemExit(f"Unknown picture ID {pid!r}")
    return p


def select(args):
    if args.ids:
        return [find(i) for i in args.ids]
    if args.mvp:
        return [p for p in bap.P if p["mvp"]]
    if args.optional:
        return [p for p in bap.P if not p["mvp"]]
    if args.all:
        return list(bap.P)
    raise SystemExit("Give picture IDs, or --mvp / --optional / --all")


def build_prompt(p, B, F, add=None):
    prompt = bap.assemble(p, B, F)
    if add:
        prompt += "\n\nFIX: " + add.strip()
    return prompt


def cmd_gen(args):
    if args.ids and (args.mvp or args.optional or args.all):
        raise SystemExit("Give either picture IDs or a group flag (--mvp/--optional/--all), not both.")
    B, F = bap.load_blocks()
    pics = select(args)
    if not args.ids and not args.redo:
        pics = [p for p in pics if not is_done(p)]
    if args.skip_drafted:
        pics = [p for p in pics if not drafts_for(p)]
    blocked = {p["id"]: missing_refs(p) for p in pics if missing_refs(p)}
    if args.model not in PRICE:
        print(f"WARN: no price on file for {args.model}; estimates use {next(iter(PRICE))} prices.")
    if not pics:
        print("Nothing to do (finished pictures are skipped; name IDs or use --redo).")
        return
    est = len(pics) * args.n * EST_PER_IMAGE
    if args.dry_run:
        for p in pics:
            refs = ", ".join(bap.ref_label(r) for r in p["refs"]) or "none"
            line = f"{p['id']:5} {SIZE[bap.SHAPES[p['fmt']]]:9} {'transparent ' if bap.is_transparent(p) else ''}refs: {refs}"
            if p["id"] in blocked:
                line += f"   BLOCKED: waiting for {', '.join(blocked[p['id']])}"
            print(line)
        print(f"{len(pics)} picture(s) × {args.n} ≈ ${est:.2f}. Dry run: nothing sent.")
        return
    if blocked:
        raise SystemExit("Blocked until these references exist: " +
                         "; ".join(f"{k} needs {', '.join(v)}" for k, v in blocked.items()))
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise SystemExit("OPENAI_API_KEY is not set (see README, 'Art pipeline (grown-ups)').")
    if est > args.max_cost:
        raise SystemExit(f"Estimated ${est:.2f} is more than --max-cost ${args.max_cost:.2f}. "
                         "Raise --max-cost to continue.")
    print(f"{len(pics)} picture(s) × {args.n} ≈ ${est:.2f} ({args.model}, quality {args.quality}).")
    if not args.yes:
        if not sys.stdin.isatty():
            raise SystemExit("A paid run needs --yes when it isn't interactive.")
        if input("Continue? [y/N] ").strip().lower() != "y":
            raise SystemExit("Cancelled. Nothing was sent.")
    DRAFTS.mkdir(parents=True, exist_ok=True)
    total = 0.0
    for p in pics:
        prompt = build_prompt(p, B, F, args.add)
        print(f"{p['id']:5} generating ...", flush=True)
        started = time.time()
        entry = {"id": p["id"], "prompt_sha256": sha256(prompt), "add": args.add, "model": args.model,
                 "quality": args.quality, "n": args.n, "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
        try:
            result = generate(p, prompt, args, key)
            if "error" in result:
                entry.update(error=result["error"], maybe_billed=result.get("maybe_billed", False))
            else:
                entry["usage"] = result.get("usage")
                entry["est_cost"] = estimate_cost(result.get("usage"), args.model, bool(p["refs"]))
                saved = []
                for item in result.get("data") or []:
                    b64 = item.get("b64_json")
                    if b64:
                        saved.append(rel(save_new(p, base64.b64decode(b64))))
                entry["files"] = saved
                if not saved:
                    entry["error"] = "the API answered but returned no image"
        finally:
            with LOG.open("a", encoding="utf-8") as f:   # logged even if saving crashed
                f.write(json.dumps(entry) + "\n")
        cost = entry.get("est_cost")
        total += cost or 0
        cost_txt = f"~${cost}" if cost is not None else "cost unknown"
        if entry.get("error"):
            print(f"      ✗ {entry['error']}")
        else:
            print(f"      ✓ {', '.join(entry['files'])}  ({time.time() - started:.0f}s, {cost_txt})")
        if total >= args.max_cost:
            print(f"Reached --max-cost ${args.max_cost:.2f}; stopping.")
            break
    print(f"Estimated cost this run: ${total:.2f}")


def resolve_draft(p, which, force):
    stem = Path(p["file"]).stem
    if which == "latest":
        found = drafts_for(p)
        if not found:
            raise SystemExit(f"No drafts for {p['id']} in art/drafts/ (expected {stem}__*.png).")
        return max(found, key=lambda f: f.stat().st_mtime)
    if re.fullmatch(r"v\d+", which):
        src = DRAFTS / f"{stem}__{which}.png"
    else:
        src = Path(which).expanduser()
        if not src.is_absolute():
            src = (Path.cwd() / src) if (Path.cwd() / src).exists() else (ROOT / src)
    src = src.resolve()
    if not src.exists():
        raise SystemExit(f"Draft not found: {src}")
    if not force:
        if DRAFTS.resolve() not in src.parents:
            raise SystemExit(f"{src.name} isn't in art/drafts/ (use --force to promote it anyway).")
        if not src.name.startswith(stem + "__"):
            raise SystemExit(f"{src.name} doesn't look like a draft of {p['id']} ({stem}__*.png). Use --force if it is.")
    return src


def cmd_promote(args):
    from PIL import Image

    p = find(args.id)
    src = resolve_draft(p, args.draft, args.force)
    dest = ROOT / p["file"]
    if dest.exists() and src == dest.resolve():
        raise SystemExit("That file is already the final picture.")
    faces = []
    with Image.open(src) as im:
        w, h = im.size
        want_w, want_h = map(int, SIZE[bap.SHAPES[p["fmt"]]].split("x"))
        if abs(w / h - want_w / want_h) > 0.05 * (want_w / want_h):
            print(f"WARN: {src.name} is {w}x{h}; {p['id']} expects about {want_w}x{want_h}.")
        if p.get("expr"):   # crop first, so a failure can't leave a half-updated sheet
            for i, value in enumerate(p["fmt_fill"]):
                x, y = (i % 2) * w // 2, (i // 2) * h // 2
                faces.append((value.split(" (")[0], im.crop((x, y, x + w // 2, y + h // 2))))
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    print(f"{p['id']}: {src.name} → {rel(dest)}")
    if faces:
        names = {f"{dest.stem}_{n}.png" for n, _ in faces}
        for name, face in faces:
            out = dest.with_name(f"{dest.stem}_{name}.png")
            face.save(out)
            print(f"      cropped {rel(out)}")
        for old in sorted(dest.parent.glob(f"{dest.stem}_*.png")):
            if old.name not in names:
                print(f"WARN: old crop {rel(old)} isn't used any more (not deleted).")
        print("      Check the 4 crops: faces near the edges can be cut off.")
    made = None
    if LOG.exists():
        for line in LOG.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if src.name in [Path(f).name for f in e.get("files", [])]:
                made = e
    record = {"id": p["id"], "file": p["file"], "draft": src.name, "promoted_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
              "sha256": sha256(dest.read_bytes())}
    if made:
        record.update({k: made.get(k) for k in ("prompt_sha256", "model", "quality", "add", "est_cost")})
    with MANIFEST.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    bap.write()   # refresh the ✅ ticks in ART_PROMPTS.md


def read_log():
    entries, bad = [], 0
    if LOG.exists():
        for line in LOG.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            try:
                entries.append(json.loads(line))
            except ValueError:
                bad += 1
    return entries, bad


def cmd_status(args):
    entries, bad = read_log()
    spent = sum(e.get("est_cost") or 0 for e in entries)
    maybe = sum(1 for e in entries if e.get("maybe_billed"))
    for label, group in (("MVP", [p for p in bap.P if p["mvp"]]), ("Optional", [p for p in bap.P if not p["mvp"]])):
        done = [p["id"] for p in group if is_done(p)]
        waiting = [p["id"] for p in group if drafts_for(p) and
                   (not is_done(p) or max(f.stat().st_mtime for f in drafts_for(p)) > (ROOT / p["file"]).stat().st_mtime)]
        todo = [p["id"] for p in group if not is_done(p) and not drafts_for(p)]
        print(f"{label}: {len(done)}/{len(group)} final · drafts newer than final: {' '.join(waiting) or '-'} "
              f"· not started: {len(todo)}")
    stems = [Path(p["file"]).stem for p in bap.P]
    stray = [f.name for f in DRAFTS.glob("*.png") if not any(f.name.startswith(s + "__") for s in stems)]
    if stray:
        print(f"Unrecognised drafts (name them <file name>__something.png): {', '.join(sorted(stray))}")
    note = f" (+{maybe} call(s) that may have been billed)" if maybe else ""
    print(f"Estimated API spend so far: ${spent:.2f}{note}. The OpenAI usage dashboard is the real bill.")
    if bad:
        print(f"({bad} unreadable log line(s) skipped)")


def cmd_prompt(args):
    p = find(args.id)
    B, F = bap.load_blocks()
    print(f"{p['id']} · {p['title']} → {p['file']}")
    print(f"size {SIZE[bap.SHAPES[p['fmt']]]} · transparent: {'yes' if bap.is_transparent(p) else 'no'}")
    for r in p["refs"]:
        print(f"ref  {bap.ref_label(r)}{'   BLOCKED: missing' if not ref_path(r).exists() else ''}")
    print()
    print(build_prompt(p, B, F, args.add))


def cmd_check(args):
    errors, warns = bap.check()
    sample = {"input_tokens": 2006, "input_tokens_details": {"image_tokens": 1536, "text_tokens": 470},
              "output_tokens": 1756, "output_tokens_details": {"image_tokens": 1756, "text_tokens": 0}}
    if abs((estimate_cost(sample) or 0) - 0.0674) > 0.001:
        errors.append(f"estimate_cost(sample) = {estimate_cost(sample)}, expected about 0.0674")
    if estimate_cost(None) is not None:
        errors.append("estimate_cost(None) should be None")
    if "sk-" in redact("Incorrect API key provided: sk-proj-abcd1234"):
        errors.append("redact() let a key fragment through")
    global DRAFTS
    saved = DRAFTS
    with tempfile.TemporaryDirectory() as tmp:
        DRAFTS = Path(tmp)
        fake = {"file": "art/props/x.png"}
        for name in ("x__v1.png", "x__v3.png", "x__grace.png"):
            (DRAFTS / name).write_bytes(b"")
        if next_draft_path(fake).name != "x__v4.png":
            errors.append(f"next_draft_path gave {next_draft_path(fake).name}, expected x__v4.png")
        if len(drafts_for(fake)) != 3:
            errors.append("drafts_for should see all 3 drafts")
        if save_new(fake, b"a").name != "x__v4.png" or save_new(fake, b"b").name != "x__v5.png":
            errors.append("save_new didn't pick fresh numbers")
    DRAFTS = saved
    for w in warns:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print("OK" if not errors else f"{len(errors)} error(s)")
    sys.exit(1 if errors else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("gen", help="generate drafts (paid; asks first)")
    g.add_argument("ids", nargs="*", help="picture IDs such as G-01 M-02 (named pictures are always made)")
    grp = g.add_mutually_exclusive_group()
    grp.add_argument("--mvp", action="store_true", help="all MVP pictures that aren't final yet")
    grp.add_argument("--optional", action="store_true", help="all optional pictures that aren't final yet")
    grp.add_argument("--all", action="store_true", help="every picture that isn't final yet")
    g.add_argument("--redo", action="store_true", help="with a group flag: include pictures that are already final")
    g.add_argument("--skip-drafted", "--skip-done", dest="skip_drafted", action="store_true",
                   help="also skip pictures that already have a draft waiting")
    g.add_argument("--add", metavar="TEXT", help="one extra fix sentence added to the end of the prompt (logged)")
    g.add_argument("--model", default=MODEL, help=f"image model (default {MODEL}; or set ART_MODEL)")
    g.add_argument("--quality", default="high", choices=["low", "medium", "high", "xhigh", "max", "auto"],
                   help="image quality (default high, about 6¢ per image)")
    g.add_argument("--n", type=int, default=1, choices=range(1, 5), metavar="1-4", help="versions per picture (default 1)")
    g.add_argument("--max-cost", type=float, default=1.00, metavar="DOLLARS",
                   help="refuse or stop when the estimate reaches this (default $1.00)")
    g.add_argument("--yes", action="store_true", help="don't ask before spending")
    g.add_argument("--dry-run", action="store_true", help="show what would be sent and the estimate; free")
    g.set_defaults(func=cmd_gen)

    pr = sub.add_parser("promote", help="copy a reviewed draft to its final path (and crop expression sheets)")
    pr.add_argument("id", help="picture ID, e.g. G-01")
    pr.add_argument("draft", nargs="?", default="latest", help="'latest' (default), a version like v3, or a file path")
    pr.add_argument("--force", action="store_true", help="allow a file outside art/drafts/ or with another name")
    pr.set_defaults(func=cmd_promote)

    pp = sub.add_parser("prompt", help="print the full prompt for one picture; free")
    pp.add_argument("id", help="picture ID, e.g. G-01")
    pp.add_argument("--add", metavar="TEXT", help="preview an extra fix sentence")
    pp.set_defaults(func=cmd_prompt)

    st = sub.add_parser("status", help="show progress and estimated spend")
    st.set_defaults(func=cmd_status)

    ck = sub.add_parser("check", help="offline self-test of prompts, docs and this tool")
    ck.set_defaults(func=cmd_check)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
