#!/usr/bin/env python3
"""Generate game art through the OpenAI Images API, using the same prompts as ART_PROMPTS.md.

New pictures always land in art/drafts/ first. Once a draft has been reviewed,
`promote` copies it to its final path (and crops expression sheets into 4 faces).

Needs OPENAI_API_KEY in the environment. Never put the key in this repo.

    python3 tools/generate_art.py gen M-01 M-02          # specific pictures
    python3 tools/generate_art.py gen --mvp --skip-done  # every MVP picture not made yet
    python3 tools/generate_art.py gen --all --dry-run    # show what would be sent, no cost
    python3 tools/generate_art.py promote M-01 art/drafts/m01_morgan_select__v1.png
    python3 tools/generate_art.py status
"""

import argparse
import base64
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_art_prompts as bap  # noqa: E402

ROOT = bap.ROOT
DRAFTS = ROOT / "art" / "drafts"
LOG = DRAFTS / "_generation_log.jsonl"
API = "https://api.openai.com/v1/images"

SIZE = {"Landscape 3:2": "1536x1024", "Portrait 2:3": "1024x1536", "Square 1:1": "1024x1024"}

# Standard token prices per 1M tokens for the gpt-image-2.x family (developers.openai.com/api/docs/pricing).
PRICE = {"text_in": 5.0, "image_in": 8.0, "image_out": 30.0}


def ref_path(ref):
    return ROOT / ref.split(" (")[0]


def is_done(p):
    return (ROOT / p["file"]).exists()


def drafts_for(p):
    stem = Path(p["file"]).stem
    return sorted(DRAFTS.glob(f"{stem}__v*.png"))


def next_draft_path(p):
    stem = Path(p["file"]).stem
    used = [int(m.group(1)) for f in drafts_for(p) if (m := re.search(r"__v(\d+)\.png$", f.name))]
    return DRAFTS / f"{stem}__v{max(used, default=0) + 1}.png"


def estimate_cost(usage):
    if not usage:
        return None
    details = usage.get("input_tokens_details") or {}
    text_in = details.get("text_tokens", 0)
    image_in = details.get("image_tokens", 0)
    if not details:
        text_in = usage.get("input_tokens", 0)
    out = usage.get("output_tokens", 0)
    return round((text_in * PRICE["text_in"] + image_in * PRICE["image_in"] + out * PRICE["image_out"]) / 1e6, 4)


def generate(p, prompt, args, key):
    size = SIZE[bap.SHAPES[p["fmt"]]]
    refs = [ref_path(r) for r in p["refs"]]
    missing = [str(r.relative_to(ROOT)) for r in refs if not r.exists()]
    if missing:
        return {"error": f"reference not made yet: {', '.join(missing)}"}
    headers = {"Authorization": f"Bearer {key}"}
    fields = {"model": args.model, "prompt": prompt, "size": size, "quality": args.quality,
              "n": str(args.n), "output_format": "png"}
    if p["fmt"] == "F6" or p.get("transparent"):
        # Foreground layers sit in front of scenes, so ask for real transparency.
        fields["background"] = "transparent"
    for attempt in range(3):
        try:
            if refs:
                files = [("image[]", (r.name, r.open("rb"), "image/png")) for r in refs]
                resp = requests.post(f"{API}/edits", headers=headers, data=fields, files=files, timeout=600)
            else:
                body = dict(fields, n=args.n)
                resp = requests.post(f"{API}/generations", headers=headers, json=body, timeout=600)
        except requests.RequestException as e:
            err = str(e)
        else:
            if resp.ok:
                return resp.json()
            err = f"HTTP {resp.status_code}: {resp.text[:400]}"
            if resp.status_code not in (429, 500, 502, 503, 504):
                break
        time.sleep(10 * (attempt + 1))
    return {"error": err}


def select(args):
    if args.ids:
        wanted = {i.upper() for i in args.ids}
        chosen = [p for p in bap.P if p["id"] in wanted]
        unknown = wanted - {p["id"] for p in chosen}
        if unknown:
            raise SystemExit(f"Unknown IDs: {sorted(unknown)}")
        return chosen
    if args.mvp:
        return [p for p in bap.P if p["mvp"]]
    if args.optional:
        return [p for p in bap.P if not p["mvp"]]
    if args.all:
        return list(bap.P)
    raise SystemExit("Give picture IDs, or --mvp / --optional / --all")


def cmd_gen(args):
    B, F = bap.load_blocks()
    pics = select(args)
    if args.skip_done:
        pics = [p for p in pics if not is_done(p) and not drafts_for(p)]
    key = os.environ.get("OPENAI_API_KEY")
    if not key and not args.dry_run:
        raise SystemExit("OPENAI_API_KEY is not set")
    DRAFTS.mkdir(parents=True, exist_ok=True)
    total = 0.0
    for p in pics:
        prompt = bap.assemble(p, B, F)
        size = SIZE[bap.SHAPES[p["fmt"]]]
        refs = ", ".join(r.split(" (")[0] for r in p["refs"]) or "none"
        if args.dry_run:
            print(f"{p['id']:5} {size:9} refs: {refs}")
            continue
        print(f"{p['id']:5} generating ({size}, refs: {refs}) ...", flush=True)
        started = time.time()
        result = generate(p, prompt, args, key)
        if "error" in result:
            print(f"      ✗ {result['error']}")
            entry = {"id": p["id"], "error": result["error"]}
        else:
            saved = []
            for item in result.get("data", []):
                out = next_draft_path(p)
                out.write_bytes(base64.b64decode(item["b64_json"]))
                saved.append(str(out.relative_to(ROOT)))
            cost = estimate_cost(result.get("usage"))
            total += cost or 0
            print(f"      ✓ {', '.join(saved)}  ({time.time() - started:.0f}s, ~${cost})")
            entry = {"id": p["id"], "files": saved, "usage": result.get("usage"), "est_cost": cost}
        entry.update(model=args.model, quality=args.quality, at=time.strftime("%Y-%m-%dT%H:%M:%S"))
        with LOG.open("a") as f:
            f.write(json.dumps(entry) + "\n")
    if not args.dry_run:
        print(f"Estimated cost this run: ${total:.2f}")


def cmd_promote(args):
    from PIL import Image
    p = next((x for x in bap.P if x["id"] == args.id.upper()), None)
    if not p:
        raise SystemExit(f"Unknown ID {args.id}")
    src = Path(args.draft).resolve()
    dest = ROOT / p["file"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    print(f"{p['id']}: {src.name} → {dest.relative_to(ROOT)}")
    if p.get("expr"):
        im = Image.open(dest)
        w, h = im.size
        for i, value in enumerate(p["fmt_fill"]):
            name = value.split(" (")[0]
            x, y = (i % 2) * w // 2, (i // 2) * h // 2
            face = dest.with_name(f"{dest.stem}_{name}.png")
            im.crop((x, y, x + w // 2, y + h // 2)).save(face)
            print(f"      cropped {face.relative_to(ROOT)}")


def cmd_status(args):
    spent = 0.0
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            spent += json.loads(line).get("est_cost") or 0
    for label, group in (("MVP", [p for p in bap.P if p["mvp"]]), ("Optional", [p for p in bap.P if not p["mvp"]])):
        done = [p["id"] for p in group if is_done(p)]
        drafted = [p["id"] for p in group if not is_done(p) and drafts_for(p)]
        todo = [p["id"] for p in group if not is_done(p) and not drafts_for(p)]
        print(f"{label}: {len(done)}/{len(group)} final · drafts waiting: {' '.join(drafted) or '-'} · not started: {len(todo)}")
    print(f"Estimated API spend so far: ${spent:.2f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gen", help="generate drafts")
    g.add_argument("ids", nargs="*")
    g.add_argument("--mvp", action="store_true")
    g.add_argument("--optional", action="store_true")
    g.add_argument("--all", action="store_true")
    g.add_argument("--skip-done", action="store_true", help="skip pictures that are final or already have a draft")
    g.add_argument("--model", default="gpt-image-2.6-sunburst")
    g.add_argument("--quality", default="high", choices=["low", "medium", "high", "xhigh", "max", "auto"])
    g.add_argument("--n", type=int, default=1)
    g.add_argument("--dry-run", action="store_true")
    g.set_defaults(func=cmd_gen)
    pr = sub.add_parser("promote", help="copy a reviewed draft to its final path")
    pr.add_argument("id")
    pr.add_argument("draft")
    pr.set_defaults(func=cmd_promote)
    st = sub.add_parser("status", help="show progress and spend")
    st.set_defaults(func=cmd_status)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
