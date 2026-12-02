# Script Red-Team Review: Plan to Bring `docs/script/` up to Rules v2

**Date:** 1 Dec 2026 · **Scope:** `docs/script/` README + 00–09 · **Status:** recommendations only. Nothing in the script has been changed yet.

Four reviewers read the script against `docs/GAME_STATE.md` (design lock v2):
- fun and engagement
- age fit
- consistency with the rules
- history and copy accuracy

A judge then removed duplicates and decided what to keep. This file is the judge's ruling and the revision plan. Rules marked **RC-n** need the user's approval before `GAME_STATE.md` changes. CLAUDE.md requires fixing the losing document in the same change.

---

## 1. Verdict

1. **Rule breaks come first.** The script was written for rules v1. Five things break locked v2 rules:
   - The Stranded ending reads as permanent exile.
   - Dr. Vega is absent.
   - Lucy & Isaac (`M3_ROAD`) are missing.
   - `C3_LETTER` and the content notes are missing.
   - The required §5e / §7 / memorial wording isn't used.
2. **Length.** About 4,300 words per playthrough (≈ 35–40 min). The target is **≈ 2,600 words per path, including ≈ 450 words of new v2 beats** (≈ 24–28 min). Cut narration and lectures; facts move to the Archive.
3. **Four factual errors:**
   - Runaway Scrape geography
   - who carried the Alamo news east
   - the doctor's germ line
   - "Texas had won its independence"

   Several contested points also get hedged.
4. **Ten rules changes are proposed (§3).** The demo can't fit 8–12 min with every locked beat.
5. **Protect these strengths:**
   - Jonah's arc
   - Ortiz
   - Josefa
   - the R/M/E asides at the Alamo dawn
   - the "Why are you sorry?" / "To WHAT?" hooks
   - the battery scene's tone
   - "Never lost a letter."

## 2. Conflicts resolved

| Conflict | Ruling |
|---|---|
| Cut ~1,500 words vs add required v2 beats | Both. v2 beats are mandatory and written lean (Lucy ≈ 80 words, letter ≈ 70, Dr. Vega one line per beat, mostly replacing a teammate line). The net cut is ≈ 1,700 path words, from openings, the Montage lecture, Archive-duplicating narration, hand-written meter toasts, the long Stranded ending, and repeated reunion lines. |
| Teammate voice variants vs scope | Variants only at P0_LAB and the reunion, tagged `[lab=R/M/E]`. Elsewhere lab lines stay neutral and Dr. Vega is the steady adult voice. |
| Ellis's tricks vs "don't celebrate lying" | Ellis keeps her locked tricks. She only tricks a hostile patrol hunting a family, and says she doesn't like doing it. "Best liar" is cut. S_TRICK with Will becomes honest persuasion, with no fake orders. |
| "Remember the Alamo" lettered banner | Dropped. The shout goes in narration, then the §5e `san_jacinto` sentences word for word. |
| "Rule One" as a reason to refuse at Béxar | Rejected. Ordinary help doesn't raise Time Ripples (§4). Use honest self-protection instead. "Rule One" stays only at C3 X (warning Jonah *is* future knowledge). |
| Ortiz payoff via a real-person (Castañeda) line | Rejected. Pay it off through Josefa: Ortiz's men talk about you. |
| Relabel Ellis's C5 "sentry" option | Keep the locked label. Make Will the sentry: Reed orders him to watch you. |
| Memorial paraphrase | Use the locked line: *"Jonah stayed. He was 16. We remember him."* Optional addition: "Jonah is made up. The real defenders were people with families, fears and hopes." |
| Stranded "Worth it." | Replace with "They'll find another way to reach me. I know they will." C6 Y "goes dark for good" becomes "shrinks to a tiny, slow blink" (matches §7). |
| Fire danger for companions | One danger for everyone: loose horses and a tipped supply wagon. No fire, no gunfire. |
| In-scene "never a flame" note | Use hearth stones instead of a candle. The §5c "Try it with an adult" box covers safety. |
| Powder "soaked" vs "damp" | Scene follows §5c until RC-2 is approved. |
| Montage facts (Navarro/Ruiz, 1829) | Move to the Archive. M1 keeps one line, "Their new constitution also protected slavery.", to set up Lucy. |

**Extra issues the judge found:**
- J-02: Josefa's vouch line → "She helped my family in Béxar."
- J-05: Stranded "dark for good" contradicts §7.
- J-06: The Paradox Morgan epilogue assumes she told the truth.
- J-07: In P0, Will (B) joins *after* P0_HIDE.

## 3. Rules changes to approve (RC)

| # | Change | Why | Rec. |
|---|---|---|---|
| RC-1 | §5e `bexar` → "Tejanos fought on both sides. Juan Seguín rode out of the Alamo carrying a call for help, and his Tejano company later fought at San Jacinto. Other Tejanos sided with Mexico." | Seguín himself rode out as a courier (~Feb 25). | Yes |
| RC-2 | §5c CHEM_POWDER "soaked in the river" → "got damp in the river crossing". Same change in the `gonzales` Dramatized line. | Soaked black powder is usually ruined; damp powder can be sun-dried. | Yes |
| RC-3 | §5 C4_CROSSING → "timed press ('step when the current eases'), holding the rope, 5 presses" | Locked art N-07 shows a rope, not stones. | Yes |
| RC-4 | §4 toast rule → relationship changes, any Ripples change, band crossings, **Field Kit changes**, and the **named §5 toasts**. Archive and Notebook unlocks show a small journal stamp. | The current rule forbids toasts §5 itself requires. | Yes |
| RC-5 | §4 content-note buttons: **Continue / Skip the hardest part**. Skip hides only the aftermath narration (C3_DAWN fall lines, the M2 Goliad text). Choices, puzzles, records and Rowan's survivor offer all stay. | Skipping a whole chapter would drop decisions and puzzles. | Yes |
| RC-6 *(optional)* | Clearer labels: C5 A "Say you've been watching the roads"; C1 B "Carry supplies for the town"; C2 B "Warn the Texians a family is inside" | Grade 5–6 wording, button width. | Low priority |
| RC-7 | History Glossary: add "Ford: a shallow place where people can walk across a river." | Used in a locked label. | Yes |
| RC-8 | Demo: allow `[full only]` tags on non-essential C1/C3 narration and accept ~13 min | Locked demo beats don't fit in 8–12 min. | Yes |
| RC-9 | §0b "can only lock onto once she recharges" → "their lock is stronger once she recharges the device" | The window always opens at S2 entry. | Yes |
| RC-10 | §7 "1836 science" list = first-try correct answers that aren't 🌀, excluding the tutorial puzzle | 🌀 answers are future science; the tutorial is practice. | Yes |

## 4. Revision plan

**Order:** README → 09 → 08 → 07 → 04 → 05 → 00 → 01 → 02 → 03 → 06. Then check word counts against §5.

**Rules for every file:**
- Remove hand-written meter toasts (👁 🔋 🎒 🗺). The engine builds them from 09's template.
- Keep relationship toasts and the §5-named toasts.
- Use exact §5 labels, with 🌀 on ripple options.
- Standard English for every character, no dialect spellings. Spanish gets its English in the same line.
- New lines are 15 words or fewer.

### README.md
- Replace the "written against v1" warning with "v2 pass: [date]".
- Add the speaker `DR. VEGA ✉:` (voice and text only) and the tag `[lab=R|M|E]`.
- Writing rules:
  - #8: no more than ~8 boxes (~150 words) between interactive beats.
  - #9: meter toasts are generated by the engine.
  - #10: standard English; inline Spanish gloss.
- **Heading map:** every §5 node ID becomes a heading. Rename:

  | Old heading(s) | New heading |
  |---|---|
  | P0_FALL / WAKE / RIDERS + launch | `P0_INTRO` |
  | riders choice | `P0_COVER` |
  | P0_GLOW | `P0_HIDE` |
  | C1_STORY | `C1_HELP` |
  | C1_POWDER | `CHEM_POWDER` |
  | C1_NIGHT | `C1_CANNON` / `C1_SNEAK` |
  | C2_HOME | `C2_FAMILY` |
  | C2_STREETS_QTE | `C2_STREETS` |
  | C2_INK | `CHEM_INK` |
  | C3_SIEGE | `C3_COURIER` |
  | C3_WOUNDS | `CHEM_WOUNDS` |
  | C3_SOUND | `PHYS_SOUND` |
  | C3_ESCAPE_QTE | `C3_ESCAPE` |
  | M1_ECHO | `M1_DECLARATION` |
  | old M3_ROAD | **`M3_ARRIVE`** (fixes an ID collision) |
  | M3_PROBLEM | `C4_AID` |
  | M3_LEVER | `PHYS_LEVER` |
  | M3_WAGON_QTE | `C4_WAGON` |
  | M3_CROSSING_QTE | `C4_CROSSING` |
  | M3_WATER | `CHEM_WATER` |
  | S1_BATTERY | `CHEM_BATTERY` |
  | S1_REED | `C5_CLAIM` |
  | S1_BIRDS | `BIO_BIRDS` |
  | S1_RECON_QTE | `S_RECON` |
  | S2_BATTLE | `BATTLE_CARD` |
  | S2_WINDOW | `C6_FINAL` |
  | S2_HELP_QTE | `S_HELP` |
  | S2_EXTRACT_QTE | `S_EXTRACT` |

  New headings: `TUT_CONTROLS`, `TUT_FIELD_RULE`, `CONTENT_NOTE_C3`, `CONTENT_NOTE_M2`, `C3_LETTER`, `M3_ROAD`, `S1_COMPANION`, `S2_RESOLVE_ENDING`, `DEMO_COLD_OPEN`, `BRIDGE_CARDS`, `DEMO_SNAPSHOT`.

### 00 Title / Select / Tutorial (target 100 + 190 words)
- **TITLE:** add Timers: Normal / Relaxed (off), Classroom mode, and Endings x / 12.
- **SELECT:** one-sentence "About" lines.
- **TUT_INTRO:**
  - `DR. VEGA ✉: Evening, team. I'm running tonight's launch. Your job is to watch and learn.`
  - Souvenir ritual: `T1: Ten minutes in 1835. Bring us back a souvenir.` / `YOU: Rule One. Only memories.`
- **TUT_CONTROLS:** merges MOVE + CHOICE + QTE.
  - Practice-choice timeout: `T1: If the timer runs out, you hesitate. So pick!`
  - Tip card: "The bar is your time. If it runs out, you hesitate."
- **CHEM_INDICATOR:** add the prop card `d13_indicator_jars`. Say "red cabbage", not "purple".
- **TUT_FIELD_RULE:**
  - `T1: Field Rule Number One. "Only use science people already knew in 1836."`
  - The §0b card, word for word.
  - Compass screen: `T2: This shows your power, your supplies, and your Time Ripples.` / `T2: Ripples grow when the past learns about the future. Keep them low.`
- **Move the launch to 01** (so skip-tutorial and demo runs see it).

### 01 Fracture (target 170)
- **P0_INTRO:**
  - `DR. VEGA ✉: Opening the window. Three… two…`
  - "The compass glows blue. Then too blue."
  - `DR. VEGA ✉: The cell is overloading. Shut it down! That's my mistake, not yours!`
  - "The glass cracks. The world tears like paper."
- **P0_COVER:**
  - A: "I'm traveling. I got separated from my people." / `RIDER: You picked a poor week for it.`
  - Y 🌀: keep the line, but no toast.
- **B (confused), after P0_HIDE:** `WILL (nervous): I'm headed to Gonzales anyway. I'll walk you. I'm Will Carter.`
- **P0_HIDE:** skipped on truth.
- **P0_LAB:**
  - First contact, one of:
    - `[lab=R] Describe what you see. Everything.`
    - `[lab=M] Are you hurt? Answer that first.`
    - `[lab=E] Cell's cracked. I can fix it from here. Mostly.`
  - `DR. VEGA ✉: This is Dr. Vega. This is not your fault. We are bringing you home.`

### 02 Gonzales (target 280)
- **C1_ARRIVE:** two narration lines + YOU + R/M/E.
- **C1_HELP:**
  - Will by name: `[cover ≠ confused] WILL (nervous): Will Carter. I'm supposed to be guarding. I've never guarded anything.` / `[confused] WILL: Stay close. Folks here are jumpy.`
- **C1_ORTIZ:**
  - `ORTIZ: Buenos días, señorita. Good morning. You are brave, or you are lost.`
  - Required line, word for word: *"Mexico's government sent us for the cannon. These are Mexico's laws and Mexico's land."*
  - `ORTIZ: Go back by the reeds. My men do not watch that path.`
  - Toast: "Teniente Ortiz will remember you."
  - **Delete** the "woman in a blue shawl" line (Josefa isn't at the river in v2).
- **CHEM_POWDER:**
  - `TOWNSWOMAN: The powder keg got damp in the river crossing.`
  - `OLD SETTLER: No dry powder, no boom. No boom, and they ride in and take it.`
  - "A man carries the keg toward the cook fire." / `YOU: Wait!`
  - ✓ `OLD SETTLER: Huh. Sun and patience. The girl's got sense.`
  - ✗ (works for either wrong answer): `TOWNSWOMAN: My father did it this way. Spread it thin in the sun, far from any flame.`
- **Routing:** A → C1_CANNON; X / Y → C1_SNEAK; **B → no QTE**.
  - CANNON ✓ toast: "The volunteers trust you a little more."
  - Y sneak lead-in: "You take the reed path Ortiz showed you."
- **C1_SKIP:** `DR. VEGA ✉: It's pulling you forward. Hold on. We're tracking you.` Keep "To WHAT?"

### 03 Béxar (target 280)
- **Open:** `TOMÁS: Psst. You're not a soldier. Are you lost?` + "Cold. Smoke over flat stone roofs. The fight goes house by house." Cut "plazas" and "camped since autumn".
- **Approach callback:** `JOSEFA: Teniente Ortiz's men talk about a girl who spoke kindly to them. You?` / `JOSEFA: Sit. You are welcome here.`
- **A variants:**
  - `[R] I'll go first and watch every corner.`
  - `[M] Hold my hand, Tomás. Nobody gets left.`
  - `[E] Six streets, one patrol. I've got a plan.`
- **Y:** `YOU: I'm sorry. If soldiers catch me, I may never get home. I can't risk it.`
- **C2_STREETS:**
  - Directional prompt: "Follow the arrows through the dark streets!"
  - ✗: `SOLDIER: ¡Alto! Stop! … Only children. Go home, quickly, before my sergeant sees.`
- **C2_TRICK ✓:** `TOMÁS: You fooled a whole patrol!` / `YOU: I don't like tricking people. Tonight it kept you safe.`
- **CHEM_INK:**
  - Lead-in: `TOMÁS: I'll carry a note! But the soldiers at the corner read everything.`
  - ✓ "That night Josefa warms the paper on the hearth stones. Brown words appear: *North road is open.*" / "She opens her door and hides you in her house."
  - ✗: `NARRATION: The soldier reads your note out loud and keeps it.` / `TOMÁS: Next time, lemon juice. Warm it, and the words show.`
- **C2_END:** "The Mexican general asks for terms. Within days his army marches south." Cut "It isn't. It's barely begun."
- **C2_SKIP:** `DR. VEGA ✉: Next stop is a hard one. I'm sorry.` / `YOU: Why are you sorry?`

### 04 Alamo (target 440)
- **CONTENT_NOTE_C3:** *"This part of history includes war and loss. Nothing graphic is shown."* Buttons: Continue / Skip the hardest part.
- **Arrive:**
  - "Santa Anna's army!" (drop "whole")
  - `DR. VEGA ✉: You have about ten days. Be out before March 6. Promise me.`
- **Courtyard:** add "Tejano men from Béxar stand on these walls too. Their families shelter in the church."
- **C3_LETTER** (prop `d09_letter`):
  - "Jonah is writing a letter to his mother." / `JONAH: "Dear Ma. The food is fine." … The food is not fine.`
  - **A · Listen while he reads it:**
    - `JONAH: "I tell everyone I'm brave. I'm still finding out if that's true."`
    - `JONAH: Will you remember it? In case it doesn't get there?`
    - `YOU: Every word.`
  - **B · Tell him you're busy:** `JONAH: Right. Everybody's busy.`
  - **Timeout:** "You nod. Jonah folds the letter into his bag."
- **C3_COURIER:**
  - Labels word for word: B 🌀 "Warn him what will happen here"; X "Say nothing. Let him stay and fight."
  - Low-trust A: `JONAH: I won't go alone. Not unless you come too.` (→ `leave_together`)
  - X line: "You want to say a hundred things. Rule One says none of them."
  - Timeout text, word for word: *"You hesitate. Jonah reads it in your face. He decides to ride out with the dispatch anyway."*
- **CHEM_WOUNDS:**
  - "SURGEON" → "DOCTOR".
  - 🌀 answer: `DOCTOR: Tiny living things get into a wound and make it sick? … Who taught you such a notion?` + "🌀 Time ripples. That idea is about thirty years early."
  - Morgan's Jonah line only if `courier_plan ≠ leave_alone`.
- **Jonah's farewell:** "look for me with the army".
- **Escape ✗ (together):** "Jonah pushes you clear and lands hard. He's hurt, but he can ride." No injury detail.
- **C3_DAWN:**
  - "The fort fell before sunrise. Almost every defender died."
  - "Santa Anna spared the women and children. He sent Susanna Dickinson and Joe, who had been enslaved by Travis, east to Gonzales with the news."
  - Memorial: *"Jonah stayed. He was 16. We remember him."*

### 05 Montage (target 440; Rowan +50)
- **M1_DECLARATION** (card):
  - "MEANWHILE · March 2, 1836 · Washington-on-the-Brazos · Four days before the Alamo fell, while the siege went on."
  - "In a cold, unfinished building, delegates voted that Texas was no longer part of Mexico. Their new constitution also protected slavery. The men inside the Alamo never found out."
  - Asides:
    - `[R] I wonder whose names aren't on it.`
    - `[M] Freedom for some. I'll remember that part too.`
    - `[E] A freezing room, cloth for windows, a war they were losing. That takes nerve.`
  - Records: `declaration` + `slavery_in_texas`.
- **CONTENT_NOTE_M2**, then **M2_GOLIAD:**
  - "Goliad is very quiet."
  - "Hundreds of Texian soldiers had surrendered after battles nearby. Many had just come from the United States."
  - "They thought they would be sent home. On Santa Anna's orders, most were killed."
  - "Some Mexicans risked their lives to save prisoners. Francita Alavez hid some of them."
  - Cut "Cruelty and courage…".
- **M3_ARRIVE:**
  - Date: "March–April 1836".
  - "Rain. Mud to the ankles. Families walk east, away from Santa Anna's army." / "People called it the Runaway Scrape."
  - Cut lines 72–75.
  - Jonah (safe): `JONAH: The army's camped up on the Brazos, at Groce's. I'll find you when it moves.`
- **C4_AID:**
  - X when `shelter_available`: `TOMÁS: Papá showed me a ford, a shallow place to cross. Follow me!`
  - Y: `YOU: The compass is almost dead. If I stop, I might never get home.`
- **M3_ROAD** (art `c15_lucy_isaac`):
  - "A woman and a boy walk the other way, west, against the crowd."
  - `LUCY: Everyone is running east, away from that army. We're walking west, toward it.`
  - `LUCY: Their army has promised freedom. We're going to take it. I'm Lucy. This is my son, Isaac.`
  - `ISAAC: We walk at night. Mama planned the whole way.`
  - **A · Share food from your kit:** `LUCY: We'll remember the girl who shared.`
  - **B · Wish them a safe journey** (also the timeout): `YOU: Safe journey.` / "Isaac waves goodbye until the rain hides him."
  - Then: "📜 Read more: Slavery in Texas".
- **C4_WAGON ✓:** "The wagon rolls straight across the shallows." Skip C4_CROSSING.
- **C4_CROSSING (rope):**
  - Prompt: "Hold the rope. Step when the current eases!"
  - ✗ "The current knocks your feet out. You hold the rope and pull yourself to the bank."
- **CHEM_WATER ✗:** "Families keep drinking the muddy water. You share your clean cloth and salt where you can."
- **M3_END:** "East, always east. Somewhere behind you, both armies. Nobody knows where Houston will turn."
- **M3_SKIP:** `DR. VEGA ✉: Last jump, we think. Your power is low. Recharge it, and I can lock on.`

### 06 Camp (target 270)
- **Arrive:** two lines + "Long before either army came, this land was home to many nations." (`native_nations`)
- **Will:**
  - `WILL: Halt! Who goes— oh. It's you! From Gonzales!`
  - `[confused] WILL: You found your way. I wondered about you.`
  - Delete the stranger intro and the "you're a girl" joke.
- **CHEM_BATTERY ✗:**
  - With kit: "You use the salt and cloth from your kit. The compass gets a little power."
  - Without kit: "The compass stays dim. Two different metals and salt water would have done it."
  - No retry. Delete the device-0 line.
  - Then: `DR. VEGA ✉: We have you. A window opens tomorrow afternoon, in the oak grove.`
- **C5_CLAIM:**
  - Josefa vouches: "She helped my family in Béxar."
  - Traveler: `REED: Traveling, you said? Then you came in on the east road, past the bayou. Fair enough.`
  - Ellis setup: `REED: Carter! You're on sentry here. Watch this one.`
  - S_TRICK ✓: `YOU: Will, walk me to the scouts. You can watch me the whole way. That's what he said.` / `WILL: …That is what he said. Come on.`
  - S_TRICK ✗: `WILL: He said watch you here. Sorry. You're staying.`
- **S_RECON** (only if intel is false) ✗: `SENTRY: ¿Quién vive? Who's there? … Rabbits. Always rabbits.`
- **S1_COMPANION** (when offered):
  - "That evening, two friends find you by the fire."
  - `JONAH: Walk with me tomorrow? I have a message for the far end of the line.`
  - `TOMÁS: No, with me! I'm taking water to Papá's company.`
  - "Who stays close to you?"

### 07 San Jacinto (target 240)
- **Companions:**
  - Tomás: `TOMÁS: Papá is with Seguín's men. My uncle is over there, with the other army.`
  - Demo Will: `WILL: Stay by me. I'm guarding the supply carts.`
- **BATTLE_CARD:**
  - "Two small cannons fire. Nine hundred men shout, 'Remember the Alamo! Remember Goliad!'"
  - The §5e text, word for word.
  - "Santa Anna was captured the next day. Texas had won the war. Mexico would refuse to accept that for years."
  - Delete the lettered banner.
- **C6_FINAL:**
  - `DR. VEGA ✉: Window open! We can hold it ninety seconds. Run!`
  - Delete every no-window line.
  - Danger for every companion: "Loose horses and a runaway supply wagon crash through the edge of camp. The wagon tips. [companion] is pinned against it as the horses thunder past."
  - Exact labels with [hints]:

    | Option | Label |
    |---|---|
    | A | Help your companion [Risky] |
    | A (Morgan) | Shield them [Risky] |
    | B | Leave right now [Safe for you] |
    | X 🌀 | Hide them and activate [Costs power. Someone may see.] |
    | Y | Use the compass's last power to save them [You can't go home this way] |

  - A variants:
    - `[R] I saw it tip before anyone. Hold still!`
    - `[M] I've got you. Let's go.`
    - `[E] New plan: you, out from under that, right now.`
  - **Y:**
    - "You press the compass into [companion]'s hands. Blue light folds around them like a shell."
    - "The horses swerve past. The light shrinks to a tiny, slow blink."
    - "In the grove, the window flickers shut."
    - `YOU: They'll find another way to reach me. I know they will.`
- **S_HELP:** prompt "Lift! The horses are coming!"
- **S_EXTRACT:**
  - Lab boost: `DR. VEGA ✉: Boosting the signal! One more try!`
  - Ellis recovery: "Okay. New idea."
  - Delete S2_NO_WINDOW. Add the `S2_RESOLVE_ENDING` heading.

### 08 Endings (target 190 each incl. recap)
- **Observer:**
  - `DR. VEGA ✉ (voice): Got her. She's home. Somebody call her family.`
  - "Seven months" (not six)
  - `YOU: I brought you a souvenir. Only memories.`
  - Rowan's quote: "that boy let me live"
  - Ellis: "She got through a whole war without leaving a mark. It still hurt to watch."
- **Protector:**
  - "Someone is still holding your hand. Then it's T1's." + `DR. VEGA ✉: You scared us. Welcome home.`
  - Morgan's bruise line only if `final_choice = help`.
- **Stranded:**
  - Title: "THE WINDOW WILL OPEN AGAIN" / "The window closed. The rescue didn't stop."
  - Main text word for word: *"The window flickers shut. But the compass still blinks. Dr. Vega and your team are locking on. To be continued…"*
  - Shelter: `[family_trust ≥ 1] Josefa makes room by her fire. "Until your people come."`
  - `DR. VEGA ✉: We found your signal. It's faint, but it's you. Your family knows we're coming. Hold on.`
  - C6 Y recap word for word: *"You chose to help instead of escape. Your team is coming for you."*
  - Cut "A NEW OLD LIFE", "all the time in the world", "Attempt two hundred and twelve", and the device-0 cause.
- **Paradox:**
  - "The hum of the Institute." `DR. VEGA ✉: Welcome back to the Institute. … Why are you looking at me like that?`
  - Morgan: "Morgan tried to help by telling the future. Some things weren't hers to tell."
  - Rowan: "Tonight it feels hard."
  - Ellis: "This time she said too much, to too many people."
  - Recap word for word: *"You changed too much. Time noticed."* + a list of every ripple source.
- **All recaps:** *"You helped with science people already knew in 1836:"* + first-try ✓ puzzles.
- **Key choices** add: the letter, Lucy, Rowan's survivor, the S1 companion. Cover = traveler.
- Archive **x / 11**.
- Buttons: **Replay from San Jacinto · New run**.

### 09 Journal & UI
- **Archive /11.** Delete "Before you read". Use §5e text word for word for `bexar` (or RC-1), `slavery_in_texas`, `goliad`, `native_nations` and `san_jacinto`.
  - `gonzales`: Santa Anna's government "was replacing Mexico's 1824 constitution with rule from the capital. People in other states, like Zacatecas, rebelled too."
  - `declaration`: "about 59 men signed"; Zavala "interim vice president".
  - `alamo`: Travis shared command with Bowie until Bowie fell ill; Tejano defenders including Gregorio Esparza; "Susanna Dickinson and Joe carried the news to Gonzales. Joe escaped slavery in 1837."
  - `goliad`: "General José de Urrea later wrote that he had asked for mercy."
  - Rowan-only slot: "Only Rowan can find this."
- **People:**
  - Locked memorial + "Jonah is made up…"
  - `[letter = A]` "You remember his letter, every word."
  - Lucy & Isaac: "A mother and son walking west toward freedom, on their own plan."
- **Notebook:** ⭐ for first try; Science and History Glossaries (+ "Ford", RC-7).
- **Compass:**
  - Delete the 0% line.
  - Warnings word for word: at 40 *"Your compass is shaking. Time is starting to notice."*; at 60 *"Careful! One more big change could break time."*
- **Toast template** (RC-4):
  - relationship
  - 🌀 Time ripples
  - 👁 at 40 / 70
  - 🔋 under 40
  - Field Kit ±1
  - named §5 toasts
  - journal stamps
- **System text:**
  - "💡 Message from the lab team"
  - "Use your second chance?"
  - the content-note card
  - "San Jacinto" save slot
  - Settings: Timers Normal / Relaxed (off), Classroom mode, Content notes, Timer speed, Hold to confirm, Auto-succeed action scenes, Text size, High contrast, Reduced motion, volumes
- **DEMO_COLD_OPEN** (~80 words):
  - `DR. VEGA ✉: Evening, team. A ten-minute test trip. I'm running the launch.`
  - `T1: Field Rule Number One. Only use science people already knew in 1836.`
  - The §0b card.
  - `T2: Bring us back a souvenir.` / `YOU: Only memories.`
  - → P0_INTRO.
- **BRIDGE_CARDS:**
  - Card 2 adds "Some enslaved people escaped toward the Mexican army, hoping for freedom." (awards `slavery_in_texas`)
  - Card 3: "five weeks of retreat".

## 5. Word budget

Assumes **150 words per minute** (read-aloud speed, grade 5–6). Non-reading time on a full path is about 11 minutes:
- decisions ≈ 2 min
- science ≈ 7 min
- QTEs ≈ 1.5 min
- cards ≈ 0.5 min

| Chapter | Now | Target | Cap |
|---|---|---|---|
| Title + Select | 150 | 100 | 120 |
| Tutorial | 260 | 190 | 210 |
| P0 Fracture | 260 | 170 | 190 |
| C1 Gonzales | 450 | 280 | 310 |
| C2 Béxar | 480 | 280 | 310 |
| C3 Alamo | 640 | 440 | 480 |
| Montage | 750 | 440 | 480 |
| S1 Camp | 530 | 270 | 300 |
| S2 San Jacinto | 380 | 240 | 270 |
| Ending + recap | 400 | 190 | 230 |
| **Total** | **≈ 4,300** | **≈ 2,600** | **2,900** |

- **Full run:** ≈ 17 min reading + 11 min other ≈ **28 min** (≈ 24 min for fast readers).
- **Demo:** ≈ 1,200 words ≈ **13 min** with `[full only]` tags (RC-8).
- **After the pass:** count path words on 3 endings and time one read-aloud with a middle schooler.
