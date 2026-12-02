# Technical Specification

**Texas: Fractured Time** · v1.0 · 1 Dec 2026 · written for the engineering agent

This says **what to build and how it must behave**. [ARCHITECTURE.md](ARCHITECTURE.md) says how the code is organised. [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) says what order to build it in.

## 1. Sources of truth

When two documents disagree, the higher one wins. Fix the lower one in the same change.

| # | Document | Owns |
|---|---|---|
| 1 | User decisions recorded in [`TODO.md`](../../TODO.md) §0 | Overrides everything |
| 2 | [`docs/GAME_STATE.md`](../GAME_STATE.md) | Variables, effects, QTE outcomes, puzzles and their exact text, endings, validation checks |
| 3 | [`docs/script/`](../script/README.md) | Every line of dialogue and on-screen text, and which picture goes with which beat |
| 4 | This spec + ARCHITECTURE.md | Technology, behaviour, numbers the rules leave open |
| 5 | Game Spec v0.3 (`docs/design/`) | Vision and art direction. Its audience line ("teen/adult, PG-13") is overridden: the audience is **middle school, PG** |
| 6 | [`ART_GUIDE.md`](../../ART_GUIDE.md) | How art looks. `art/reference/` is locked. Never edit or regenerate it. |

## 2. Product summary

| | |
|---|---|
| What | A 20–30 minute illustrated choice-and-QTE adventure with 9 science puzzles, 3 playable characters, 4 endings. An 8–12 minute demo mode. |
| Where | Installed PWA on iPad Safari, landscape, **fully offline after install**. Also runs in desktop Chrome, Safari and Firefox. |
| Input | Bluetooth Xbox or PlayStation controller, touch, keyboard. All three can finish the game. |
| Backend | None. Static files over HTTPS. No analytics, no remote fonts, no network calls at runtime. |
| Language | English only. Every line still has a stable ID. |

**Target devices.** iPad with iPadOS 17 or later (any model from 2019 on) in Safari and as a home-screen app. The exact classroom iPad is still an open decision (TODO §0); M0 proves the controller and offline install on real hardware.

## 3. Stack

Install the latest stable release of each at setup and pin exact versions in the lockfile.

| Concern | Choice | Notes |
|---|---|---|
| Language | TypeScript, `strict` plus `noUncheckedIndexedAccess` | |
| Build | Vite | `base: './'` so it works from any sub-path |
| Rendering | **Phaser 3** (final 3.x line). Do not use Phaser 4. | Stage, camera, QTE visuals only |
| UI overlay | **Preact** + plain CSS | Dialogue, choices, puzzles, journal, menus, toasts |
| Schemas | zod | Content and save files are validated |
| Saves | IndexedDB through `idb` | |
| PWA | `vite-plugin-pwa` (Workbox, `injectManifest`) | |
| Unit tests | Vitest | |
| E2E | Playwright, WebKit and Chromium projects | |
| Lint/format | ESLint (typescript-eslint, import boundaries rule), Prettier | |
| Asset build | Node script with `sharp` | PNG → WebP |
| Fonts | `@fontsource/atkinson-hyperlegible` (all reading text) and `@fontsource/caveat-brush` (titles, chapter cards) | Both SIL OFL. Bundled locally. |
| Graph | Graphviz compiled to WASM (`@hpcc-js/wasm`) | No system install needed |
| Node | 22 or later | |

## 4. Screen and layout

- **Logical stage: 1536 × 1024 (3:2).** This is the native size of every scene painting. Phaser scale mode FIT, centred.
- Outside the stage, fill with the paper texture (`u01_paper`). On a 4:3 iPad that is a band above and below.
- The DOM overlay covers the **whole viewport**, respects `env(safe-area-inset-*)`, and sizes itself in `rem` from a root font size derived from viewport height.
- Portrait orientation shows a full-screen "Turn your iPad sideways" card. iOS ignores the manifest orientation lock, so this is required.
- Minimum touch target 56 × 56 CSS px. Body text never below 20 CSS px at "Normal" size.
- Scene paintings have ragged paper edges painted in. Do not crop them off.

## 5. Game flow

```
Title → Select → Confirm → Tutorial* → P0 → C1 → C2 → C3 → Montage → S1 → S2 → Ending → Recap
Demo:  Title → Select → Confirm →        P0 → C1 →      C3 → Bridge cards → S1_BATTERY → S2 → Ending → Recap
```
\* Tutorial is skippable once `profile.tutorialCompleted` is true. Demo mode always skips it.

New Journey asks **Full story** or **Short demo (about 10 minutes)** before character select.

The node order inside each chapter is the order of the headings in the matching script file. Chapter cards, date lines and `TOAST:` lines in the script are content, not decoration.

## 6. Rules engine behaviour

Everything in GAME_STATE.md is binding. These points fill the gaps it leaves.

1. **Science puzzles are gates.** A `science` node shows the cue icon and waits. The player opens it with INTERACT or a tap. It cannot be skipped.
2. **Puzzle tries.** Two tries. After a first wrong answer: show its "here's why" line, reveal Hint 1, remove nothing, try again. After a second wrong answer: apply the ✗ effect, show the right answer and the notebook card. Ellis with `recoveries_left ≥ 1` is asked "Use your second chance?" before the ✗ effect; yes spends it and gives one more try.
3. **Rowan's "Run a test first".** A button on every puzzle, usable once per puzzle, free. It greys out one wrong answer.
4. **Hints.** Two per puzzle, free, never logged as a penalty.
5. **Ripple answer.** `CHEM_WOUNDS` option B counts as correct, applies the ✓ effects, and adds `timeline_risk +10`.
6. **`CHEM_BATTERY` fail.** If `supplies ≥ 1`, offer one retry for `supplies −1`. The retry is a single try.
7. **Pending QTE bonuses.** Puzzle rewards such as "C1_CANNON window +1 s" or "C3_ESCAPE one fewer stage" are stored in `pendingQteMods` (saved with the run) and consumed when that QTE starts.
8. **Recovery.** After a failed stealth, trick or escape QTE with `recoveries_left ≥ 1`, ask "Use your second chance?". Yes: `recoveries_left −1`, replay the QTE. `S_EXTRACT` retries one difficulty step easier.
9. **Character-only options** replace the slot named in GAME_STATE.md §3 and show the girl's emblem.
10. **Locked options** (for example "Give supplies" with an empty kit) are shown greyed with a reason and cannot be picked. A timeout never lands on a locked option; GAME_STATE.md timeouts already avoid them.
11. **Timeouts** pick the option named in GAME_STATE.md and log `timedOut: true`. With `timersOff`, there is no timer and no timeout.
12. **Clamping** happens after every effect. A toast still shows when a clamped change had no visible result only if the value actually changed.
13. **Toasts are generated from the state change**, using the table in `docs/script/09_journal_and_ui.md`. A node may add a custom toast. Script `TOAST:` lines show the intended result and are a test oracle, not separate data.
14. **`courier_fate`, `shelter_available`, `companion`, `return_window`, `ending`** are computed by dedicated `resolve` nodes at the points GAME_STATE.md names. `ending` is set exactly once.
15. **No window.** If `device_integrity = 0` at S2 entry, `C6_FINAL` still plays, `S_EXTRACT` is skipped, and `extraction_result = fail`.
16. **Interrogation variant** at `suspicion ≥ 70` is extra dialogue only.
17. **Demo.** After C3, show the three bridge cards, apply the demo snapshot, then play `S1_BATTERY`, then S2.
18. **Determinism.** The core has no clock and no randomness. QTE results and puzzle answers are inputs.

## 7. Input

Semantic actions: `NAV_UP NAV_DOWN NAV_LEFT NAV_RIGHT CONFIRM EVADE INTERACT DEVICE PAUSE`. Nothing outside `systems/input` knows about buttons or keys.

| Action | Gamepad (standard mapping) | Keyboard | Touch |
|---|---|---|---|
| NAV_* | D-pad 12–15, left stick (deadzone 0.35) | Arrows, WASD | Swipe or on-screen pad during QTEs |
| CONFIRM / choice A | 0 | Enter, Space, `1` | Tap |
| EVADE / choice B | 1 | Esc, `2` | Tap |
| INTERACT / choice X | 2 | `E`, `3` | Tap the cue icon |
| DEVICE / choice Y | 3 | `Q`, `4` | Compass button |
| PAUSE | 9 | `P` | Pause button |

- Poll gamepads once per frame. Presses are edge-triggered. Timestamps come from `performance.now()`.
- Safari exposes a gamepad only after a button press: show "Press any button to connect your controller".
- Glyphs: Xbox letters by default; PlayStation shapes when `gamepad.id` matches DualShock or DualSense; key caps for keyboard; none for touch.
- Remapping screen for the gamepad, saved in the profile. Disconnect pauses the game.
- A controller is never required. Touch and keyboard must complete every screen and every QTE.

## 8. QTEs

Five patterns. Outcomes and categories are in GAME_STATE.md §3 and §5. The numbers below are **starting values**, stored in content data and tuned in playtesting.

| Pattern | How it plays | Success | Fail |
|---|---|---|---|
| `sequence` | Arrows light up one at a time | All inputs correct, each inside its window | A wrong input or an expired window. One mistake is forgiven per stage. |
| `rhythm` | Tap left, right, left, right to fill a bar | Reach the press target before time runs out | Time runs out |
| `stealth` | Hold forward to move; a lantern or sentry cycles away → warning → watching | Reach the far side within the time limit | Seen moving twice (after a 250 ms grace), or time runs out |
| `timed_press` | A marker sweeps a bar; press CONFIRM in the green zone | Press inside the zone | Press outside, or time runs out |
| `staged` | Several `sequence` stages, optionally ending in a `timed_press` | Every stage passes | Any stage fails |

| QTE | Pattern | Starting values |
|---|---|---|
| `P0_HIDE` | sequence | 4 inputs, 2000 ms each |
| `C1_CANNON` | rhythm | 10 s, 30 presses |
| `C1_SNEAK`, `C2_STREETS`, `S_RECON` | stealth | 15 s limit; cycle: away 2200 ms, warning 600 ms, watching 1400 ms |
| `C2_TRICK`, `S_TRICK` | timed_press | 8 s limit, sweep 1600 ms, green zone 22% |
| `C3_ESCAPE` | staged | 3 stages × 4 inputs, 1800 ms each |
| `C4_WAGON` | rhythm | 10 s, 30 presses |
| `C4_CROSSING` | rhythm | 12 s, 34 presses |
| `S_HELP` | rhythm | 8 s, 26 presses |
| `S_EXTRACT` | staged | (difficulty + 1) stages × 4 inputs, 1600 ms each; last stage is a timed_press, zone 20% |

**Modifiers**, applied in this order:
1. Pending puzzle bonus (`+1 s`, `+2 s`, one fewer stage) changes the time limit or stage count.
2. Character multiplier ×1.25: Rowan on stealth (warning and grace windows), Morgan on physical (time limit). Morgan's "Shield them" multiplies `S_HELP` by a further ×1.25.
3. `settings.timerMultiplier` (1, 1.5 or 2) scales every window and limit.
4. `settings.holdToConfirm` turns `rhythm` into "hold the button to fill the bar" over the same duration.
5. `settings.autoSucceedQte` skips the interaction and reports success after a short animation.

Every QTE shows large glyphs, a time bar, and a one-line prompt from the script. A 3-2-1 lead-in precedes the first input. QTE timing uses elapsed real time, never frame counts. If the page is hidden, the QTE pauses and restarts from its beginning on return.

## 9. Presentation

- **Stage.** One background painting with a slow authored pan or zoom (max 6% travel), an optional foreground layer moving at 1.3× for parallax, optional full-body cut-outs, and optional effects (smoke drift, blue vortex pulse, lantern flicker). No skeletal animation.
- **Transitions.** Ink-wipe between scenes in a chapter, page-turn between chapters, blue flash for a time skip. `reducedMotion` replaces all three with a 200 ms cross-fade and stops camera movement.
- **Paper cards.** Portraits, props and icons keep their cream paper background and are shown as slightly rotated cards with a soft shadow. They are never cut out.
- **Full bodies.** The 15 body and group pictures appear on stage only as cut-outs produced by the asset pipeline (§12). If a cut-out is missing, the scene falls back to the portrait card.
- **Dialogue box.** Speaker name, portrait card with the named expression, text revealed at about 40 characters per second, CONFIRM to complete then advance. `LAB ✉` lines use a distinct compass-screen style. Narration has no portrait.
- **Fast-forward.** Holding EVADE skips lines whose IDs are in `profile.seenDialogueIds`.
- **Choices.** Up to four cards in A/B/X/Y positions with glyphs, a shared timer bar, and the emblem on character-only options.
- **Science puzzle.** Picture first, question, three answer cards on A/B/X each with a small icon, Hint button, Read-to-me button on every block, then the notebook card with the "Known in 1836" stamp and the optional "Try it with an adult" box. No timer, whatever the settings.
- **HUD.** No meters during play. Cue icon when a puzzle is available. Toasts stack at the top, 3 s each, at most two visible.
- **Compass screen, Field Notes** (People, Archive, Science Notebook with Glossary), **Pause, Settings, Recap** as laid out in `docs/script/09_journal_and_ui.md` and `08_endings.md`.
- **Icons drawn in code (SVG):** button glyphs, meter icons, answer icons, emblem badges, timer bar. Painted art is only for what `art/` already contains.

## 10. Audio

Build the audio service and its event hooks (`ui.confirm`, `toast`, `qte.tick`, `qte.success`, `qte.fail`, `skip`, `chapter.card`, `ambience.<location>`, `music.<cue>`), three volume categories, and Safari unlock on first gesture. **Ship with no sound files.** A missing sound is a silent no-op, not an error. Sound assets arrive in M3.

**Read to me** uses `speechSynthesis` with an English voice at rate 0.9. If no voice is available, hide the button.

## 11. Saves

- Three run slots plus one shared profile (settings, controller mapping, `tutorialCompleted`, `seenDialogueIds`).
- A save holds `schemaVersion`, `contentVersion`, `currentNodeId`, the run state, `pendingQteMods`, `visitedNodes`, `choiceLog`, `qteLog`, `scienceLog`, `timestamp`.
- **Autosave** at every node boundary, at chapter exits and on `visibilitychange → hidden`. Never mid-QTE or mid-puzzle; a reload resumes at the start of the current node.
- **Atomic write with last-good backup:** write the new record, verify it parses, then demote the previous one to `backup`. On load, a record that fails validation falls back to its backup.
- **Export / import** a slot as a JSON file from Settings.
- **Migrations** keyed by `schemaVersion`. A save whose `contentVersion` no longer contains its `currentNodeId` restarts at the beginning of its chapter.
- Call `navigator.storage.persist()` after the first save.

## 12. Assets

Source art in `art/` is never modified by the build.

| Kind | Source | Output |
|---|---|---|
| Scenes | `art/scenes/*.png` | WebP, 1536 px wide, quality 82 |
| Foreground | `art/foreground/*.png` | WebP with alpha, 1536 px wide |
| Portraits | `art/characters/*_expressions_<name>.png` | WebP, 512 px |
| Select panels, epilogues | `art/characters/*_select.png`, `*_epilogue.png` | WebP, native size |
| Props, icons, UI | `art/props`, `art/ui` | WebP, 768 px (icons 256 px) |
| Body cut-outs | `art/cutouts/*.png` (made by `tools/cut_bodies.py`, reviewed, committed) | WebP with alpha, 1200 px tall |

- `tools/cut_bodies.py` removes the flat cream background from the 12 single-figure bodies (`*_body.png`) by edge flood-fill with a tolerance and a 2 px feather, and writes to `art/cutouts/`. The 3 group pictures already have alpha and are copied. **A person reviews each cut-out before it is committed.**
- `npm run assets` writes to `public/assets/` (git-ignored) and generates `src/content/generated/assets.ts`: a typed union of asset IDs plus size and kind. Content refers to art by ID, for example `g01_gonzales_town`, so a wrong name is a compile error.
- The 2×2 expression sheets, `art/reference/` and `art/drafts/` are not shipped.

**Budgets**

| Budget | Limit |
|---|---|
| Total precached download | 45 MB |
| JS + CSS, gzipped | 900 KB |
| Textures in GPU memory at once | 4 full-screen paintings plus the current cast, about 60 MB |
| Cold start to title on the target iPad | 4 s |
| Frame pacing during QTEs | No frame over 50 ms |

Load textures per chapter and release the previous chapter's when the next has loaded.

## 13. Offline and updates

- Precache every file in the build manifest. Show **"✔ Ready to play offline"** only after confirming each precached URL is actually in the cache; until then show download progress.
- No runtime request leaves the origin. An ESLint rule and a Playwright test both enforce this.
- Updates: a new service worker waits. It activates on the next cold start, never during a run.
- Audio unlocks on the first user gesture.
- Hosting is any static HTTPS host. Default: GitHub Pages from the existing repository, deployed by a GitHub Actions workflow. This is an open decision for the user; the build must not depend on the host.

## 14. Accessibility

| Setting | Behaviour |
|---|---|
| Choice timer | Normal (12 s) · Longer (×1.5, ×2) · Off |
| Hold to confirm | Replaces rapid tapping |
| Auto-succeed action scenes | Every QTE succeeds |
| Text size | Normal · Large · Extra large (1×, 1.25×, 1.5×) |
| High contrast | Solid dark text boxes, 7:1 text contrast, thicker focus rings |
| Reduced motion | Cross-fades only, no camera movement, no parallax. Defaults from `prefers-reduced-motion`. |
| Volumes | Music, sound effects, background sound |
| Read to me | On science text always; on all dialogue when enabled |

All text is real DOM text. Every interactive element is reachable by controller focus, keyboard focus and touch. Colour is never the only signal: correct and wrong answers also get an icon and a word.

## 15. Validation and tests

`npm run validate` runs on every build and fails it on any error. It implements **all 10 checks in GAME_STATE.md §11** plus:

11. Every asset ID, speaker, expression and node ID in content exists.
12. Every line of dialogue in content is at most 28 words.
13. Every record and science note in GAME_STATE.md §2a can be unlocked, and every one has journal text.
14. The demo path never enters a C2 or Montage node.

Reachability is proved by a **breadth-first walk of legal inputs** (every choice option including timeouts, every QTE result, every puzzle result, recovery yes/no, both modes, all three characters), de-duplicated on node ID plus run state. Setting variables by hand in these tests is not allowed.

Other required tests:

- Unit tests for the reducer, conditions, effects, clamping, ending resolver, epilogue selection and each QTE pattern with a fake clock.
- A scripted Playwright run per character on WebKit using the keyboard, with auto-succeed on.
- Offline E2E: load, wait for "Ready", go offline, reload, play to the first save, reload, resume.
- A test that fails if anything under `src/core` or `src/content` imports Phaser, Preact or touches `window` or `document`.

## 16. Acceptance

The game is done when spec v0.3 §19's ten gates pass, plus:

1. `npm run validate`, unit tests and E2E are green.
2. Every full run meets at least 5 chemistry puzzles, 1 biology and 1 physics; the demo at least 3 chemistry and 1 physics.
3. Budgets in §12 hold on the target iPad.
4. The generated story graph is attached to the build.
5. A complete run is possible with controller only, touch only and keyboard only.

## 17. Out of scope

Voice acting, localisation, cloud saves, accounts, analytics, multiplayer, a level editor, free-roam movement, simulated battles, and the "mission samples" idea marked as not adopted in GAME_STATE.md §0b.
