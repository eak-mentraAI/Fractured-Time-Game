# Story Script — first draft

**Status:** first draft by Claude, 1 Dec 2026. **Not reviewed.** Edit anything. This is the words-and-pictures layer on top of the rules in [`../GAME_STATE.md`](../GAME_STATE.md). If the script and the rules ever disagree, the rules win and the script gets fixed.

Later, the engineering agent turns these files into the game's content data. Until then, this folder is the only place the story text lives.

## Files (play order)

| File | Covers | Rules section |
|---|---|---|
| [00_title_select_tutorial.md](00_title_select_tutorial.md) | Title, character select, confirm, lab tutorial | §3, `CHEM_INDICATOR` |
| [01_fracture.md](01_fracture.md) | P0 The Fracture | §5 P0 |
| [02_gonzales.md](02_gonzales.md) | C1 Come and Take It | §5 C1 |
| [03_bexar.md](03_bexar.md) | C2 Road to Béxar | §5 C2 |
| [04_alamo.md](04_alamo.md) | C3 The Alamo | §5 C3 |
| [05_montage.md](05_montage.md) | Declaration, Goliad, Runaway Scrape | §5 M |
| [06_camp.md](06_camp.md) | S1 Houston's Army | §5 S1 |
| [07_san_jacinto.md](07_san_jacinto.md) | S2 Eighteen Minutes | §5 S2 |
| [08_endings.md](08_endings.md) | 4 endings, team reunion, 12 epilogues, recap | §7 |
| [09_journal_and_ui.md](09_journal_and_ui.md) | Archive, People page, toasts, compass screen, demo bridge cards | §9, Demo |

## How to read a scene

```
### C1_ARRIVE · Gonzales, the town        ← node ID · plain title
🖼 g01_gonzales_town · front: f01_grass    ← background picture · layer in front
NARRATION: Text in the story box.          ← no speaker
JONAH (hopeful): What he says.             ← speaker (which face to show)
YOU (worried): What your girl says.        ← the girl the player picked
  [R] Rowan says this instead.             ← only when playing Rowan
  [M] Morgan says this instead.
  [E] Ellis says this instead.
[if suspicion ≥ 50] JONAH: …               ← only shown when the rule is true
LAB ✉: A message on the compass.           ← text from the two teammates back home
TOAST: Josefa will remember that.          ← small pop-up after an effect
```

- **`▶ CHOICE`**, **`▶ QTE`** and **`▶ SCIENCE`** blocks point at the matching ID in GAME_STATE.md. Button labels, effects and puzzle text are locked there. This script only adds what people **say** before and after.
- `✓` = success line, `✗` = fail line.
- Picture names are files in `art/` without `.png`.
- Faces you can use: the girls have *neutral, happy, worried, determined*. Jonah: *neutral, hopeful, scared, sad*. Josefa: *neutral, grateful, worried, stern*. Tomás: *neutral, happy, scared, brave*. Will: *neutral, nervous, relieved, brave*. Reed: *stern, doubtful, suspicious, impressed*. Ortiz has no face sheet (body picture only).

## Writing rules

1. **Short lines.** One or two sentences, about 20 words at most, so it fits the dialogue box.
2. **Grade 5–6 words.** If a hard history word is needed, the next line explains it.
3. **PG.** Danger is shown with smoke, distance, sound and faces. No injuries described. Nobody dies on screen.
4. **History stays fixed.** The player can change what happens to made-up people (Jonah, the Treviños, Will). She can't change a battle.
5. **Every side is human.** Texian, Tejano and Mexican characters all get reasons, fears and kindness.
6. **Real people stay far away.** Houston, Travis, Santa Anna, Seguín and others are named or seen at a distance. They never talk with the player.
7. **Each girl sounds like herself.** Rowan notices and asks. Morgan steps in and reassures. Ellis jokes and plans.

## The two teammates

The girl you pick goes to 1835. The other two stay in the lab and send `LAB ✉` messages. In the tutorial and endings they appear on screen as **T1** and **T2**:

| You picked | T1 | T2 |
|---|---|---|
| Rowan | Morgan | Ellis |
| Morgan | Rowan | Ellis |
| Ellis | Rowan | Morgan |

T1 and T2 lines are written so either girl can say them.

## Things I made up that need a yes or no

These aren't in the spec or the rules. They make the story hang together. Say the word and any of them changes.

| # | Invention | Why |
|---|---|---|
| 1 | **Time skips.** The cracked compass is "stuck" to big moments. Whenever it sparks, it drags you forward weeks or months to the next one. | Explains how one girl sees October 1835 through April 1836 in half an hour, and why people say "you haven't changed a bit." |
| 2 | **The Declaration is a compass "echo".** The compass replays a recording of March 2. You aren't there. | Matches the "dated flashback" rule: nobody treats it as fresh news. |
| 3 | **Josefa's family is split.** Her husband Mateo rides with Captain Seguín's Tejano company (Texian side). Her brother serves in the Mexican army. | Shows Tejanos were on both sides, and gives Tomás a reason to be near San Jacinto. |
| 4 | **"Warn the soldiers" (Béxar, button B)** means warning the Texian fighters that a family is inside the house they're about to break into. | The rules don't say which soldiers or what the warning is. |
| 5 | **Will Carter is the young sentry** at Houston's camp, and is glimpsed at Gonzales. | He needs to be met before he can be the fallback companion. |
| 6 | **The danger at San Jacinto** is a tipped supply cart pinning your companion's coat while the grass catches fire. | A PG danger that works for Jonah, Tomás or Will. |
| 7 | **Your Alamo escape is the night of March 3.** The compass then skips you to a far hill at dawn on March 6. | You must never see the final assault, and the guns really did go quiet on the night of March 5, which would break the sound puzzle. |
| 8 | **If Device Power is 0** at San Jacinto, the compass is dark and no window opens, whatever you choose. | The rules say this leads to Stranded but don't describe the scene. |
| 9 | **"Give them the device" works through an emergency field.** The compass can spend all its power in one burst that protects whoever is holding it. | The rules say giving the device away saves your companion and closes the window, but not how. |

## Still to do after review

- A history teacher checks every date, place and viewpoint.
- A science teacher checks the lead-in lines around each puzzle (the puzzle text itself is in GAME_STATE.md §5c).
- Read-aloud test with a real middle schooler: anything that sounds stiff gets rewritten.
- Run the readability check (GAME_STATE.md §11, check 10) once the text is in content data.
