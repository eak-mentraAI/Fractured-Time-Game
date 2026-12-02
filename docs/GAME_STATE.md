# Game State & Branching Rules

**Status:** design lock v1 (31 Oct 2026). This doc defines every variable the story engine tracks, every choice and QTE that changes them, and how the ending is picked. Where it differs from the variable table in spec §6, this doc wins. Everything else in spec v0.3 stays authoritative.

**Three sources of truth (keep them separate):**

| Document | Owns |
|---|---|
| Game Spec v0.3 ([`design/Texas_Fractured_Time_Game_Spec_v0.3.docx`](design/Texas_Fractured_Time_Game_Spec_v0.3.docx)) | Vision, architecture, art direction, overall experience |
| **This doc**: Game State & Branching Rules | Variables, conditions, effects, QTE rules, ending resolution. The gameplay rules contract. |
| Branching Story Graph | Visual picture of the playable narrative. **Generated from the same content data the engine runs**, never drawn by hand, so it can't drift. (The v0.3 PDF in `docs/design/` is the design-intent reference until then.) |

Audience: middle-school players. Rules are kept simple enough that a player can understand *why* they got their ending.

---

## 0. Decisions locked here

| Topic | Decision |
|---|---|
| Source of truth | Spec v0.3 is authoritative. `art/reference/ref_style_storyboard.png` is an art-style reference only. |
| Chapter flow | Spec v0.3: Title → Select → Tutorial → Fracture → Gonzales → Béxar → Alamo → Spring 1836 Montage (Declaration *as a dated flashback*, Goliad, Runaway Scrape) → San Jacinto (camp + Eighteen Minutes) → Ending. |
| Paradox rule | One visible meter, **Time Ripples** (`timeline_risk`). It measures **how much future knowledge or technology influences people and events in the past**, not how often you use the device. If it's 70 or more when you get home → Paradox. Plain rule for players: "you changed too much." See §4 for what counts. |
| Ending priority | Stranded > Paradox > Protector > Observer |
| Choice timer | 12 s by default (the longest the spec allows, picked for younger players). Can be stretched or turned off in Settings. |
| QTE failure | Never a game over. A failed QTE changes the story or the meters. |
| **Science team** *(user requirement, overrides spec v0.3)* | Rowan, Morgan and Ellis are a team of **student scientists** in a summer research program. The girl you pick is the one the fracture throws into 1835. The other two stay in the present as her lab teammates: they teach the tutorial and appear in the endings. |
| **Chemistry** *(critical requirement)* | Chemistry is a core mechanic, not decoration. Every chapter has a **chemistry puzzle** (§5b) solved with real science that existed in 1836. **Biology and physics moments** add variety, but chemistry stays the core. Each girl has a chemistry specialty, and the journal has a **Science Notebook** next to the history Archive. |
| Choice buttons | Four options map to face buttons A / B / X / Y (Cross / Circle / Square / Triangle on PlayStation). A character-only option *replaces* one slot. |

## 1. Cast & key names

| ID | Name | Who | Notes |
|---|---|---|---|
| `rowan` | Rowan | Playable, 13, the Observer (deer) | **Analytical chemist**: tests, indicators, identifying substances |
| `morgan` | Morgan | Playable, 14, the Protector (horse) | **Medical chemist**: clean water, antiseptics, remedies |
| `ellis` | Ellis | Playable, 13, the Strategist (fox) | **Reaction chemist / inventor**: reactions, electricity, building things |
| `courier` | Jonah Pryor | Fictional 16-year-old Alamo courier | Emotional centerpiece. Possible final companion. |
| `josefa` | Josefa Treviño | Fictional Tejana mother, Béxar | "The family" in `family_trust` |
| `tomas` | Tomás Treviño | Josefa's 11-year-old son | Possible final companion |
| `will` | Will Carter | Fictional 17-year-old Texian volunteer | Fallback final companion |
| `reed` | Captain Reed | Fictional Texian officer, San Jacinto camp | Asks the knowledge question |
| `ortiz` | Teniente Ortiz | Fictional Mexican army lieutenant, Gonzales | Mexican viewpoint at Gonzales |
| — | The Chrono-Compass | The damaged time device | What the spec calls "the device" |

Real historical figures (Houston, Santa Anna, Travis, delegates) are seen only at a distance or in archive notes. They are never playable conversation partners.

---

## 2. Variables

### 2a. Run state (saved per save slot)

| Variable | Type / range | Start | Player sees it as | What it does |
|---|---|---|---|---|
| `character_id` | `rowan \| morgan \| ellis` | set at select | Portrait | Unlocks character options; sets advantages; picks the epilogue |
| `run_mode` | `full \| demo` | set at new game | — | `demo` follows the short path and applies the demo snapshot (§5, Demo) |
| **Meters** | | | | |
| `suspicion` | int 0–100 | 10 | 👁 **Eyes on You** | At 70+, San Jacinto opens with an interrogation and the knowledge claim gets harder. At 50+, Jonah is wary of you. |
| `timeline_risk` | int 0–100 | 0 | 🌀 **Time Ripples** | At 70+ when you return home, you get the Paradox ending |
| `device_integrity` | int 0–100 | 80 | 🔋 **Device Power** | Under 40 makes extraction harder. At 0 the return window can't open (Stranded). |
| **Relationships** | | | | |
| `family_trust` | int −2..+2 | 0 | Trust in the Treviño family (journal) | ≥1 → shelter, their wagon in the Scrape, Josefa vouches for you, Tomás can be your companion |
| `courier_trust` | int −2..+2 | 0 | Trust in Jonah (journal) | Changes his dialogue; flavors the Protector epilogue |
| **Resources** | | | | |
| `supplies` | int 0–3 | 1 | 🎒 **Field Kit** icons | Salt, vinegar, charcoal, copper wire, clean cloth. Spend to help people, or to retry a failed device repair. |
| `recoveries_left` | int 0–1 | from character (Ellis 1, others 0) | "Second chance" badge | Retry one failed sneak, trick or escape QTE |
| **Story choices** | | | | |
| `cover_identity` | `unset \| louisiana \| confused \| fled \| truth` | `unset` | — | Gonzales dialogue; whether the San Jacinto knowledge claim is believed |
| `device_exposed` | bool | false | — | Someone saw the device glow. Dialogue callbacks. |
| `gonzales_choice` | `unset \| cannon \| supplies \| observe \| approach` | `unset` | — | Béxar and Alamo entry callbacks |
| `bexar_choice` | `unset \| escort \| warn \| misdirect \| supplies \| refuse` | `unset` | — | Journal and epilogue text |
| `shelter_available` | bool | false | Journal note | Set at the end of Béxar: `family_trust ≥ 1` |
| `courier_plan` | `unset \| leave_alone \| stay \| leave_together` | `unset` | — | What Jonah **agrees** to do. Set by the C3 choice. |
| `courier_fate` | `unknown \| safe \| injured \| lost` | `unknown` | Journal note / memorial | What **actually happens** to Jonah. Resolved only at C3 exit, after the escape QTE (rule in C3). safe or injured → he can be your companion. `lost` = stayed for the final assault (off-screen, memorial entry). |
| `montage_choice` | `unset \| wagon \| wounded \| crossing \| leave` | `unset` | — | Epilogue text |
| `knowledge_claim` | `unset \| credible \| doubted \| exposed` | `unset` | — | Captain Reed's attitude |
| `intel` | bool | false | Journal note | Makes extraction easier |
| **Finale** | | | | |
| `companion` | `none \| courier \| tomas \| will` | `none` | — | Who is beside you at San Jacinto (rule in §5, S2) |
| `final_choice` | `unset \| help \| leave \| hide \| give_device` | `unset` | — | Extraction difficulty and the ending |
| `companion_saved` | bool | false | — | Protector gate |
| `return_window` | bool | false | — | Opens at San Jacinto if `device_integrity > 0`. Closed by `give_device`. |
| `extraction_result` | `unset \| success \| fail` | `unset` | — | Stranded gate |
| `ending` | `unset \| observer \| protector \| stranded \| paradox` | `unset` | Ending card | Computed once (§7) |
| **Archive** | | | | |
| `historical_records` | set of record IDs | ∅ | Journal "Archive x / 9" | Archive entries, recap, Observer epilogue |
| `science_notes` | set of note IDs | ∅ | Journal "Science Notebook x / 9" | Unlocked by every chemistry puzzle, **right or wrong**, so you always learn the science |

Science note IDs (9): chemistry `acids_bases`, `fire_triangle`, `oxidation`, `sterilization`, `filtration`, `electrochemistry` · physics `simple_machines`, `speed_of_sound` · biology `animal_behavior`.

Record IDs (9): `gonzales`, `gonzales_mexican_view`, `bexar`, `alamo`, `declaration`, `goliad`, `goliad_testimony`, `runaway_scrape`, `san_jacinto`.

### 2b. Engine bookkeeping (saved, not gameplay)

`schemaVersion`, `contentVersion`, `currentNodeId`, `visitedNodes[]`, `choiceLog[] {choiceId, optionId, timedOut, atMs}`, `qteLog[] {qteId, result, usedRecovery}`, `timestamp`.

### 2c. Profile (shared across save slots)

`tutorialCompleted`, `settings {timerMultiplier, timersOff, holdToConfirm, autoSucceedQte, textSize, highContrast, reducedMotion, volumes{music,sfx,ambience}}`, `controllerMapping`, `seenDialogueIds` (for skip and fast-forward).

---

## 3. Character advantages (data, not code)

**Science specialties** (used in the science puzzles, §5b):

| Character | Specialty | In chemistry puzzles |
|---|---|---|
| Rowan | Analytical chemist | **"Run a test first"**: in any science puzzle she can cross out one wrong option before answering. Bonus on the biology puzzle (`BIO_BIRDS`). |
| Morgan | Medical chemist | Correct answers on **medicine, water and force** puzzles (`CHEM_WOUNDS`, `CHEM_WATER`, `PHYS_LEVER`) give a bonus effect |
| Ellis | Reaction chemist / inventor | Correct answers on **build and measure** puzzles (`CHEM_INK`, `CHEM_BATTERY`, `PHYS_SOUND`) give a bonus effect; her recovery can also retry a failed science puzzle |

**Action advantages:**

| Character | Advantage | Numbers | Character-only options |
|---|---|---|---|
| Rowan | Observation | Stealth/detection QTE windows ×1.25 | C3 "Notice his fear" (replaces **A**); Goliad "Listen to the hidden survivor" |
| Morgan | Resilience | Physical QTE windows ×1.25 | Scrape "Lift the wheel yourself" (A variant, no device damage on fail); San Jacinto "Shield them" (A variant) |
| Ellis | Ingenuity | `recoveries_left = 1` | Béxar "Send the patrol the wrong way" (replaces **B**); camp "Talk your way past the sentry" (replaces **B**) |

Every girl gets an early and a late moment where her ability visibly changes the story, not just a timing bonus:

| Character | Early payoff | Late payoff |
|---|---|---|
| Rowan | Recognizes Jonah's fear (C3) | Hears the Goliad survivor's testimony (Montage) |
| Morgan | Frees the wagon at the Runaway Scrape with less risk (Montage) | Shields her companion at San Jacinto (S2) |
| Ellis | Misdirects the patrol in Béxar (C2) | Talks past the sentry near San Jacinto (S1) |

The timing multipliers and the recovery are passive extras on top of these moments. Each payoff shows a small character emblem (deer / horseshoe / fox) so the player notices it.

QTE categories: **stealth** (P0_HIDE, C1_SNEAK, C2_STREETS, S_RECON), **physical** (C1_CANNON, C4_WAGON, C4_CROSSING, S_HELP), **trick** (C2_TRICK, S_TRICK), **escape** (C3_ESCAPE, S_EXTRACT). A recovery can be used on stealth, trick or escape QTEs.

## 4. Shared rules

- **Clamp:** after every effect, clamp each meter to its range.
- **What raises Time Ripples:** future knowledge or technology *influencing people or events*.
  - Counts: telling someone the future (truth +25, warn Jonah +20, reveal plans +25), someone seeing the device work (`exposeDevice` +15), leading others along a route you only know from the device (+10; smaller because nobody learns where it came from).
  - Doesn't count: using the device privately (checking it, repairing it, reading your own records), or helping people with ordinary skills and supplies.
  - The device screen shows this rule the first time the meter moves.
- **Science and Time Ripples:** chemistry that was **known in 1836** is safe to use. Explaining science that **hadn't been discovered yet** (germ theory, for example) raises Time Ripples like any other future knowledge. Every Science Notebook entry is labeled "Known in 1836" or "Not discovered until [year]", so players learn when ideas came from.
- **`exposeDevice` macro:** `timeline_risk +15`, `suspicion +10`, `device_exposed = true`.
- **Feedback:** every effect that changes a relationship or meter shows a short toast, e.g. "Jonah will remember that." or "🌀 Time ripples."
- **Determinism:** same state + same inputs = same result. No random rolls.
- **Accessibility:** `autoSucceedQte` treats every QTE as a success. `timersOff` removes choice timers, so the timeout edges never fire.

---

## 5. Beat-by-beat: what reads and writes what

Format: **Button · Option → effects → next**. "QTE ✓ / ✗" = success / fail.

### P0 — The Fracture (modern San Antonio → 1835)

Riders find you in the brush with the Chrono-Compass glowing.

**Choice `P0_COVER`** "Where did you come from?" (timeout → B)

| Btn | Option | Effects |
|---|---|---|
| A | "I'm traveling from Louisiana." | `cover_identity=louisiana`, suspicion +5 |
| B | "I… don't understand." | `cover_identity=confused`, suspicion +10 |
| X | "Run!" | `cover_identity=fled`, suspicion +15 |
| Y | "Tell the truth." | `cover_identity=truth`, suspicion +15, timeline_risk +25 |

**QTE `P0_HIDE`**: stealth, directional sequence, 4 inputs. ✓ nothing · ✗ `exposeDevice`.

### C1 — Come and Take It (Gonzales, Oct 2 1835)

**Entry:** if `cover_identity=truth`, townsfolk call you "the strange girl." If `fled`, one of the riders recognizes you. If `device_exposed`, there's a rumor about "a girl with a glowing watch" (all dialogue only).

**Choice `C1_HELP`** "How will you help?" (timeout → X)

| Btn | Option | Effects | QTE |
|---|---|---|---|
| A | Help move the cannon | `gonzales_choice=cannon` | C1_CANNON |
| B | Assist with supplies | `gonzales_choice=supplies`, supplies +1, suspicion −5 | C1_SNEAK |
| X | Stay hidden and observe | `gonzales_choice=observe`, suspicion −5 | C1_SNEAK |
| Y | Approach the Mexican soldiers | `gonzales_choice=approach`, suspicion +10, records += `gonzales_mexican_view` (talk with Teniente Ortiz) | C1_SNEAK |

- **QTE `C1_CANNON`**: physical, alternating rhythm, 10 s. ✓ suspicion −5 ("one of us") · ✗ device_integrity −10.
- **QTE `C1_SNEAK`**: stealth, move/freeze, 15 s. ✓ nothing · ✗ suspicion +10.

**Chemistry puzzle:** `CHEM_POWDER` (§5b), after the choice and before the QTE.

**Exit:** records += `gonzales`.

### C2 — Road to Béxar (Dec 1835)

**Entry callbacks:** `gonzales_choice=approach` → Josefa saw you speak respectfully with the soldiers, family_trust +1. `gonzales_choice=cannon` → Texian volunteers recognize you, suspicion −5.

**Choice `C2_FAMILY`** "What will you do?" (timeout → Y)

| Btn | Option | Effects | QTE |
|---|---|---|---|
| A | Escort the family | `bexar_choice=escort`, family_trust +2, suspicion +5 | C2_STREETS (✗ also family_trust −1) |
| B | Warn the soldiers | `bexar_choice=warn`, family_trust +1, suspicion +5 | C2_STREETS |
| B *(Ellis)* | Send the patrol the wrong way | `bexar_choice=misdirect`, family_trust +2 | C2_TRICK |
| X | Give supplies and leave *(needs supplies ≥1)* | `bexar_choice=supplies`, supplies −1, family_trust +1 | C2_STREETS |
| Y | Refuse | `bexar_choice=refuse`, family_trust −1 | C2_STREETS |

- **QTE `C2_STREETS`**: stealth, move/freeze, 15 s. ✓ nothing · ✗ suspicion +10, device_integrity −10.
- **QTE `C2_TRICK`**: trick, timed decision, 8 s. ✓ nothing · ✗ suspicion +15.

**Chemistry puzzle:** `CHEM_INK` (§5b), after the QTE.

**Exit:** `shelter_available = family_trust ≥ 1`; records += `bexar`.

### C3 — The Alamo (Feb 23 – Mar 6 1836)

You're inside when the siege begins and must get out before the final assault. You never see the assault itself.

**Entry callbacks:** `gonzales_choice=cannon` → Jonah was at Gonzales too, courier_trust +1. `suspicion ≥ 50` → he's heard rumors about you, courier_trust −1.

**Choice `C3_COURIER`** "Warn the courier?" (timeout → X)

The choice sets only what Jonah **agrees** to (`courier_plan`). His real fate is resolved at chapter exit.

| Btn | Option | Effects |
|---|---|---|
| A | Tell him to leave | `courier_plan=leave_alone`, courier_trust +1, suspicion +5 |
| A *(Rowan)* | Notice his fear | `courier_plan=leave_alone`, courier_trust +2 |
| B | Warn him of the outcome | `courier_plan=leave_alone`, courier_trust +2, suspicion +15, timeline_risk +20 |
| X | Say nothing | `courier_plan=stay` |
| Y | Offer to carry a message together | `courier_plan=leave_together`, courier_trust +1 |

`leave_alone`: Jonah rides out with a dispatch **before** your escape. A short scene shows him leaving, so his fate doesn't depend on your QTE.

**Chemistry puzzle:** `CHEM_WOUNDS` (§5b), during the siege, after the courier choice.

**QTE `C3_ESCAPE`**: escape, 3-stage directional sequence. ✓ nothing · ✗ device_integrity −20, suspicion +10.

**Exit: resolve `courier_fate`**

| `courier_plan` | QTE ✓ | QTE ✗ |
|---|---|---|
| `leave_alone` | `safe` | `safe` (he was already gone) |
| `leave_together` | `safe` | `injured` (he's hurt covering your escape) |
| `stay` | `lost` | `lost` |

Then: records += `alamo`. If `courier_fate=lost`, add a memorial entry to the journal.

### M — Spring 1836 Montage

**M1 Declaration, card only, shown as a dated flashback:** "Meanwhile — March 2, 1836, Washington-on-the-Brazos." It plays *after* the Alamo chapter, but the card clearly says it happened **four days before** the Alamo fell, while the siege was still going on. Nobody in the scene treats it as fresh news. records += `declaration`. Then come Goliad (Mar 27) and the Runaway Scrape, in date order.

**M2 Goliad (Mar 27), card only, PG-level aftermath:** records += `goliad`. **Rowan only:** "Listen to the hidden survivor" (Yes/No): Yes → records += `goliad_testimony`.

**M3 Runaway Scrape: Choice `C4_AID`** "Who do you help?" (timeout → Y). If `shelter_available`, the stuck wagon belongs to the Treviños.

| Btn | Option | Effects | QTE |
|---|---|---|---|
| A | Free the stuck wagon | `montage_choice=wagon` | C4_WAGON, then C4_CROSSING |
| A *(Morgan)* | Lift the wheel yourself | same as A, but ✗ causes no device damage | C4_WAGON, then C4_CROSSING |
| B | Help the wounded | `montage_choice=wounded`, supplies −1 (if any), suspicion −5. If `courier_fate=injured`: Jonah is among the wounded, courier_trust +1 | C4_CROSSING |
| X | Find another crossing (use the device's map) | `montage_choice=crossing`, timeline_risk +10. Everyone crosses safely. | none |
| Y | Continue on | `montage_choice=leave`; if `shelter_available`, family_trust −1 | C4_CROSSING |

**Jonah callback:** if `courier_fate=safe`, he's among the people on the road and greets you (dialogue only). If `injured`, he's among the wounded (see B).

- **QTE `C4_WAGON`**: physical, alternating rhythm, 10 s. ✓ supplies +1, suspicion −5, family_trust +1 if `shelter_available` · ✗ supplies −1, device_integrity −10.
- **QTE `C4_CROSSING`**: physical, alternating rhythm, 12 s. ✓ nothing · ✗ supplies −1, device_integrity −15.

**Chemistry puzzle:** `CHEM_WATER` (§5b), after the crossing.

**Exit:** records += `runaway_scrape`.

### S1 — Houston's Army (camp, mid-April 1836)

**Entry:** `suspicion ≥ 70` → **interrogation variant** (Captain Reed questions you before anything else). If `device_exposed`, Reed has heard about the glowing watch (dialogue only).

**Chemistry puzzle:** `CHEM_BATTERY` (§5b), building a battery to recharge the Chrono-Compass. It replaces the old supplies-only repair.

**Choice `C5_CLAIM`** "You seem to know a lot about their movements." (timeout → B)

| Btn | Option | Effects |
|---|---|---|
| A | Claim local knowledge | **Credible** if `family_trust ≥ 1` (Josefa vouches) **or** (`cover_identity=louisiana` and suspicion < 70): `knowledge_claim=credible`, suspicion −10, intel=true. Otherwise `doubted`, suspicion +10. |
| B | Admit it's a guess | `knowledge_claim=doubted`, suspicion +5 |
| B *(Ellis)* | Talk your way past the sentry | QTE S_TRICK: ✓ `credible`, intel=true · ✗ `doubted`, suspicion +15 |
| X | Ask about their plans | `knowledge_claim=doubted` |
| Y | Reveal what you know | `knowledge_claim=exposed`, suspicion +20, timeline_risk +25, intel=true |

**QTE `S_RECON`** (everyone): stealth, move/freeze, 15 s. ✓ intel=true · ✗ suspicion +10, device_integrity −10.

### S2 — Eighteen Minutes (San Jacinto, Apr 21 1836)

**Entry:**
- `companion` = `courier` if `courier_fate ∈ {safe, injured}`; else `tomas` if `family_trust ≥ 1`; else `will`.
- `return_window = device_integrity > 0`
- Battle card: records += `san_jacinto`

**Choice `C6_FINAL`** "What will you do?" (the window opens just as your companion is in danger) (timeout → B)

| Btn | Option | Effects |
|---|---|---|
| A | Help your companion | QTE S_HELP: ✓ companion_saved=true · ✗ companion_saved=false (others pull them to safety). Extraction +1 difficulty either way. |
| A *(Morgan)* | Shield them | same as A, wider window |
| B | Leave immediately | companion_saved=false. Extraction −1 difficulty. |
| X | Hide them and activate | companion_saved=true, `exposeDevice` |
| Y | Give them the device | companion_saved=true, return_window=false, `extraction_result=fail` (skip the QTE) |

**QTE `S_EXTRACT`** (if `return_window`): escape, multi-stage directional + timed press.
Difficulty = 2, +1 if `final_choice=help`, −1 if `leave`, −1 if `intel`, +1 if device_integrity < 40, clamped to 1–4. Stages = difficulty + 1.
✓ `extraction_result=success` · ✗ use a recovery if one is left (retry at −1 difficulty); otherwise `fail`.
If `return_window=false` → `extraction_result=fail`.

---

## 5b. Science puzzles (chemistry first)

**How a science puzzle works** (interaction kind `science_puzzle`, with a `discipline` of `chemistry`, `biology` or `physics`)
- A short illustrated problem with three answers on A / B / X. **No timer.** It's a thinking puzzle, not a reflex test.
- After answering, a **Science Notebook card** explains the real science in plain words. It's labeled **Known in 1836** or **Not discovered until [year]**.
- **Two tries:** a first wrong answer shows a friendly "here's why" line plus Hint 1, then lets the player try again. Only a **second** wrong answer takes the ✗ effect. Then the right answer is shown and explained, and the story continues.
- Either way the note **unlocks**, so the player always learns the science.
- The exact words players see are in **§5c**. The tables below are the designer view.
- **🧪 Science cue:** whenever a science puzzle is available, a glowing icon appears at the edge of the screen: a **flask** for chemistry (U-09), a **leaf under a hand lens** for biology (U-10), a **lever** for physics (U-11). Pressing INTERACT (or tapping the icon) opens the puzzle. The girls never carry visible gear, so the icon is how players learn "science can help here."
- Specialty bonuses are in §3.
- **Safety rule:** the game explains concepts and safe practice. It never gives step-by-step recipes for anything dangerous (gunpowder is only discussed through the fire triangle: fuel, air and heat; it's never mixed or made). Wrong answers that would be unsafe get a clear "never do this" note.

| ID | Where | Problem | Answers (✓ = correct) | ✓ effect | ✗ effect | Science note |
|---|---|---|---|---|---|---|
| `CHEM_INDICATOR` | Tutorial (present-day lab, taught by your two teammates) | Which jar holds the acid? | A: add red-cabbage juice and look for pink ✓ · B: taste it ✗ (never taste lab chemicals!) · X: smell it closely ✗ | Practice only | Practice only | `acids_bases`: plant dyes change color in acids and bases. *Known in 1836* (the pH scale came in 1909). |
| `CHEM_POWDER` | C1 Gonzales | The settlers' gunpowder got soaked crossing the river and won't light. | A: spread it thin on a cloth to dry in the sun, far from any flame ✓ · B: warm it beside the campfire ✗ (dangerous!) · X: pour more powder on top ✗ | suspicion −5; if `gonzales_choice=cannon`, C1_CANNON's window +1 s | suspicion +5 | `fire_triangle`: burning needs fuel, oxygen (here from an oxidizer) and heat. Water blocks the reaction. *Known in 1836.* |
| `CHEM_INK` | C2 Béxar | Get a secret warning to Josefa without the patrol reading it. | A: write with lemon juice; it turns brown when she warms the paper ✓ · B: write with plain water ✗ · X: write with ordinary ink ✗ | family_trust +1; **Ellis:** also suspicion −5 (she adds a decoy message) | suspicion +5 | `oxidation`: heat makes the dried juice oxidize and brown faster than the paper. *Known in 1836* (used for centuries). |
| `CHEM_WOUNDS` | C3 Alamo siege | The surgeon has wounded defenders and only dirty cloths. | A: boil the cloths and water and add a little salt ✓ · B: explain germs and bacteria to the surgeon ✓ but timeline_risk +10 · X: pack the wound with gunpowder ✗ (an old folk remedy) | suspicion −5; **Morgan:** courier_trust +1 (Jonah sees you help) | suspicion +5 | `sterilization`: boiling kills microbes. *Boiling: known in 1836. Germ theory: not accepted until the 1860s.* |
| `CHEM_WATER` | Montage, Runaway Scrape | Families are drinking muddy river water and children are getting sick. | A: let the mud settle, pour it through sand and charcoal, then boil it ✓ · B: just strain it through a cloth ✗ (removes mud, not germs) · X: add a pinch of gunpowder ✗ | suspicion −5; family_trust +1 if `shelter_available`; **Morgan:** supplies +1 (grateful families share food) | supplies −1 (someone gets sick and you use your kit) | `filtration`: sand traps particles, charcoal grabs dissolved chemicals, boiling kills microbes. *Known in 1836.* |
| `CHEM_BATTERY` | S1 Houston's camp | The Chrono-Compass is dying. You need electricity in 1836. | A: stack copper coins and iron washers with salt-water-soaked cloth between them ✓ (a voltaic pile) · B: rub it with wool ✗ (static is too weak) · X: leave it in the sun ✗ | device_integrity +25; **Ellis:** +35 instead | If supplies ≥1, you may retry once (supplies −1); otherwise no change | `electrochemistry`: two different metals in salt water react and push electrons through a wire. *Known in 1836* (Volta, 1800). |

**Biology and physics moments**

| ID | Where | Problem | Answers (✓ = correct) | ✓ effect | ✗ effect | Science note |
|---|---|---|---|---|---|---|
| `PHYS_SOUND` | C3 Alamo, before the escape | When is it safe to slip out? Cannon flash, then boom… | A: count the seconds between flash and boom (sound travels about 1 km every 3 seconds), and go while the far guns are busy ✓ · B: go the moment you see a flash ✗ · X: wait for total silence ✗ (it never comes) | C3_ESCAPE has one fewer stage; **Ellis:** also suspicion −5 | none | `speed_of_sound`: light arrives almost instantly, sound much later, so the gap tells you how far away the gun is. *Known in 1836.* |
| `PHYS_LEVER` | Montage, Runaway Scrape, if you chose **A** (free the wagon) | The wheel is too heavy to lift. | A: wedge a long pole under the axle over a rock and push down on the far end ✓ (lever and fulcrum) · B: push harder on the wheel itself ✗ · X: pull from the front with the oxen and everyone at once ✗ (sinks deeper) | C4_WAGON window +1 s; **Morgan:** +2 s instead | none | `simple_machines`: a long lever lets a small push lift a heavy load. *Known in 1836* (Archimedes!). |
| `BIO_BIRDS` | S1 recon, before S_RECON | Where are the hidden sentries? | A: watch where the birds stop singing and fly away ✓ · B: listen for snoring ✗ · X: walk straight in to check ✗ | S_RECON window +2 s; **Rowan:** also intel=true even if the QTE fails | none | `animal_behavior`: birds go quiet and flee when people are near, which gives hidden people away. *Known in 1836.* |

Ellis's recovery (§3) gives her a third try on any science puzzle.

### Demo — bridge and snapshot

In demo mode, after C3 the player sees three short bridge cards: "Béxar, Dec 1835" (shown *before* the Alamo by date, as a flashback), "Spring 1836" (Declaration flashback, Goliad, Runaway Scrape) and "Houston's Army". Then the engine applies this **snapshot** before entering S2. It overwrites only these values; everything the player actually earned (P0, C1, C3) is kept.

| Variable | Demo value | Why |
|---|---|---|
| `family_trust` | 0 | The player never met the Treviños |
| `shelter_available` | false | " |
| `bexar_choice` | `unset` | Epilogues fall back to companion-based lines |
| `montage_choice` | `unset` | " |
| `knowledge_claim` | `unset` | S2 doesn't read it; only `intel` matters |
| `intel` | false | No recon in demo |
| `supplies` | unchanged | |
| `device_integrity` | max(current, 40) | Keeps demo extraction fair |
| `historical_records` | += `bexar`, `declaration`, `goliad`, `runaway_scrape` | Bridge cards count as witnessed |

Result: the companion can only be `courier` (if Jonah left) or `will` (met for the first time in S2). **Never Tomás**, because the player never met him. No scene in the demo refers to Béxar, the Scrape or the camp, except through the bridge cards.

## 5c. Science moments: what the player sees (middle-school ready)

### Accessibility rules (every science moment)

| Rule | What it means |
|---|---|
| **Reading level: grades 5–6** | Sentences of 15 words or fewer. Question ≤ 25 words, each answer ≤ 15 words, notebook card ≤ 50 words. Everyday words, no jargon. |
| **One science word per moment** | Shown in **bold** with a plain definition. All 9 words collect in a **Glossary** page in the Science Notebook. |
| **Figure it out, don't memorize** | The right answer can be worked out from the picture on screen plus the hints. No trivia that has to be known in advance. |
| **Picture first** | Each puzzle opens on a picture of the problem (chemistry props D-11 to D-17, or the scene). Each answer has a small icon as well as words. |
| **Hints from the lab** | A **Hint** button shows "Message from the lab" from the two teammates back in the present. There are 2 hints per puzzle. Hints are free: no penalty, no score. |
| **Two tries** | First wrong answer: a kind "here's why" line, then Hint 1, then try again. Second wrong answer: the story continues on the ✗ path and the right answer is explained. (Ellis gets a third try.) |
| **Read to me** | 🔊 button on every question, answer, hint and card (built-in iPad speech, works offline). Captions always on. |
| **Safety first** | Unsafe answers always get a red **⚠️ Never do this** line. The game never gives recipes for anything dangerous. |
| **Try it with an adult** | Safe experiments get a small box with an at-home version kids can do with a grown-up. |
| **No time pressure** | Science moments are never timed, whatever the timer setting. |

### The nine science moments

Each block has the exact player text. ✓ = correct, ✗ = wrong (with the "here's why" line), 🌀 = correct but raises Time Ripples.

---

#### 🧪 CHEM_INDICATOR · Acid or Base? *(tutorial, in the lab)*
**Question:** One of these jars holds an acid. How can you find it safely?
- **A ✓** Add a few drops of purple cabbage juice. Look for pink.
- **B ✗** Taste each one. → ⚠️ **Never taste lab chemicals!**
- **X ✗** Sniff each jar up close. → ⚠️ **Never sniff chemicals up close.**

**Hint 1:** Some plant juices change color when they touch an acid.
**Hint 2:** Purple cabbage juice turns pink in acids.

**Notebook card:** **Indicator**: something that changes color to show acids and bases. Cabbage juice turns pink in acids, like vinegar. It turns green in bases, like baking soda water. ✔ *Known in 1836*

**Try it with an adult:** Boil chopped purple cabbage and save the juice. Add it to vinegar, then to baking soda water. Watch the colors!

---

#### 🧪 CHEM_POWDER · Wet Powder *(Gonzales)*
**Question:** The gunpowder got soaked crossing the river. Now it won't burn. What should the settlers do?
- **A ✓** Spread it out thin to dry in the sun, far from any fire.
- **B ✗** Dry it next to the campfire. → ⚠️ **Never! Powder near fire can explode.**
- **X ✗** Pour dry powder on top. → The wet powder underneath still won't burn.

**Hint 1:** Fire needs three things. Water is blocking one of them.
**Hint 2:** What dries things safely, without a flame?

**Notebook card:** **Fire triangle**: fire needs fuel, air and heat. Take one away and the fire stops. Water cools things down and blocks the air, so wet powder can't burn. ✔ *Known in 1836*

---

#### 🧪 CHEM_INK · Secret Message *(Béxar)*
**Question:** You need to warn Josefa. Soldiers read every note. How do you hide your message?
- **A ✓** Write it in lemon juice. Josefa can warm the paper to read it.
- **B ✗** Write it in plain water. → Water dries and leaves nothing to read.
- **X ✗** Write it in ink, but very small. → The soldiers can still read it.

**Hint 1:** Some juices are invisible when dry, but change when they get hot.
**Hint 2:** Think of a sour fruit.

**Notebook card:** **Chemical change**: when a substance turns into something new. Dry lemon juice is invisible. Heat changes it and turns it brown before the paper browns. That's invisible ink! ✔ *Known in 1836*

**Try it with an adult:** Write with lemon juice and a cotton swab. Let it dry. An adult warms the paper with a hair dryer or a warm iron.

---

#### 🧪 CHEM_WOUNDS · Clean Bandages *(the Alamo)*
**Question:** The doctor has hurt men to help, but only dirty cloths. What do you suggest?
- **A ✓** Boil the cloths and the water first.
- **B 🌀** Explain germs and bacteria to the doctor. → True, but nobody in 1836 knew about germs yet. *Time ripples…*
- **X ✗** Pack the cut with gunpowder. → That was an old folk remedy. It doesn't help.

**Hint 1:** What does very hot water do to dirty things?
**Hint 2:** You can help without sharing ideas from the future.

**Notebook card:** **Germs**: tiny living things, too small to see, that can make cuts infected. Boiling kills them. In 1836 people knew boiling made things cleaner. Scientists didn't prove germs cause infections until the 1860s. ✔ *Boiling: known in 1836* · ✖ *Germs: not discovered until the 1860s*

---

#### 🧪 CHEM_WATER · Muddy Water *(Runaway Scrape)*
**Question:** Families are drinking muddy river water, and kids are getting sick. How can you make it safe?
- **A ✓** Let the mud settle. Pour it through sand and charcoal. Then boil it.
- **B ✗** Strain it through a cloth. → That removes mud, but not the germs.
- **X ✗** Add a pinch of gunpowder. → ⚠️ **Never! That makes it worse.**

**Hint 1:** Mud and germs are two different problems. You need to fix both.
**Hint 2:** One step traps the dirt. Another step kills the germs.

**Notebook card:** **Filter**: something that lets water through but traps dirt. Sand and gravel trap mud. Charcoal grabs smells and some chemicals. Boiling kills germs. ✔ *Known in 1836*

**Try it with an adult:** Layer gravel, sand and charcoal in a cut plastic bottle. Pour muddy water through and see it come out clearer. ⚠️ Don't drink it!

---

#### 🧪 CHEM_BATTERY · Make Electricity *(Houston's camp)*
**Question:** The Chrono-Compass is running out of power. How can you make electricity in 1836?
- **A ✓** Stack copper coins and iron washers, with salty wet cloth between them.
- **B ✗** Rub it with a wool blanket. → That only makes a tiny spark of static.
- **X ✗** Leave it out in the sun. → It doesn't have solar panels!

**Hint 1:** Two different metals plus salt water can make electricity.
**Hint 2:** Look at the coins and washers in your field kit.

**Notebook card:** **Battery**: something that turns chemical energy into electricity. Two different metals in salt water react and push electricity through a wire. Alessandro Volta built the first battery this way in 1800. ✔ *Known in 1836*

**Try it with an adult:** Push a copper coin and a zinc nail into each of 3 lemons. Link the lemons in a chain with wires to light a small LED. (One lemon isn't quite enough!)

---

#### ⚙️ PHYS_SOUND · Flash, Then Boom *(the Alamo)*
**Question:** You see a cannon flash, then hear the boom later. When is it safe to sneak out?
- **A ✓** Count the seconds from flash to boom. Go when the guns are far away.
- **B ✗** Run the moment you see a flash. → The flash doesn't tell you how close it is.
- **X ✗** Wait for total silence. → During a siege, silence never comes.

**Hint 1:** Light travels much faster than sound.
**Hint 2:** More seconds between flash and boom means farther away.

**Notebook card:** **Speed of sound**: sound travels about 1 mile every 5 seconds. Light reaches you almost instantly. Count the seconds and divide by 5 to get the miles. It works for thunder too! ✔ *Known in 1836*

**Try it with an adult:** In the next thunderstorm, safely indoors, count from lightning to thunder. Divide by 5.

---

#### ⚙️ PHYS_LEVER · Stuck Wagon *(Runaway Scrape)*
**Question:** The wagon wheel is stuck deep in mud. It's too heavy to lift. What do you do?
- **A ✓** Push a long pole under the axle, over a rock, and press down.
- **B ✗** Push harder on the wheel. → It's still too heavy.
- **X ✗** Have everyone pull from the front. → The wheel just sinks deeper.

**Hint 1:** A long pole and a rock can make you stronger.
**Hint 2:** Think of a seesaw.

**Notebook card:** **Lever**: a bar that turns on a point called a **fulcrum**. A long lever lets a small push lift something heavy. A seesaw is a lever! ✔ *Known in 1836, and in ancient Greece*

**Try it with an adult:** Put a ruler over a pencil and stack books on one end. Push the other end. Move the pencil and try again.

---

#### 🌿 BIO_BIRDS · Hidden Sentries *(near San Jacinto)*
**Question:** Guards are hiding in the trees. How can you find them without being seen?
- **A ✓** Watch where the birds stop singing and fly away.
- **B ✗** Listen for snoring. → Guards on duty stay awake.
- **X ✗** Walk in and look. → They would see you first!

**Hint 1:** Animals notice people before we do.
**Hint 2:** Listen to the birds.

**Notebook card:** **Animal behavior**: how animals act. Birds go quiet and fly away when people come near. Scientists and trackers use clues like this to find animals, and people! ✔ *Known in 1836*

**Try it with an adult:** Sit still outside for five minutes and listen. Then walk around. Do the birds change?

---

**Teacher check:** before release, a science teacher should confirm each card's accuracy and wording, and map each moment to the class's standards (for example, Texas middle-school TEKS on physical vs. chemical changes, mixtures, energy and waves).

## 6. Read / write matrix (the at-a-glance view)

W = written, R = read (condition or callback), — = untouched

| Variable | P0 | C1 | C2 | C3 | Montage | S1 Camp | S2 Final | Ending |
|---|---|---|---|---|---|---|---|---|
| `run_mode` | — | — | — | — | — | — | R W | — |
| `character_id` | R | R | R | R | R | R | R | R |
| `suspicion` | W | W | W | R W | W | R W | W | — |
| `timeline_risk` | W | — | — | W | W | W | W | **R** |
| `device_integrity` | — | W | W | W | W | R W | R | — |
| `family_trust` | — | — | R W | — | R W | R | R | — |
| `courier_trust` | — | — | — | W | W | — | — | R |
| `supplies` | — | W | R W | — | R W | R W | — | — |
| `recoveries_left` | R W | R W | R W | R W | — | R W | R W | — |
| `cover_identity` | W | R | — | — | — | R | — | — |
| `device_exposed` | W | R | — | — | — | R | W | R |
| `gonzales_choice` | — | W | R | R | — | — | — | — |
| `bexar_choice` | — | — | W | — | — | — | — | R |
| `shelter_available` | — | — | W | — | R | — | — | — |
| `courier_plan` | — | — | — | W R | — | — | — | — |
| `courier_fate` | — | — | — | W | R | — | R | R |
| `montage_choice` | — | — | — | — | W | — | — | R |
| `knowledge_claim` | — | — | — | — | — | W | — | R |
| `intel` | — | — | — | — | — | W | R | — |
| `companion` | — | — | — | — | — | — | W | R |
| `final_choice` | — | — | — | — | — | — | W | R |
| `companion_saved` | — | — | — | — | — | — | W | **R** |
| `return_window` | — | — | — | — | — | — | W R | R |
| `extraction_result` | — | — | — | — | — | — | W | **R** |
| `historical_records` | — | W | W | W | W | — | W | R |
| `science_notes` | W (tutorial) | W | W | W | W | W | — | R |

Delayed callbacks (spec: "every decision has a traceable consequence"):

| Decision | Paid off in |
|---|---|
| P0 cover story | Gonzales dialogue; San Jacinto credibility |
| Gonzales role | Béxar entry; Jonah at the Alamo |
| Béxar family | Scrape wagon; Josefa vouches; Tomás as companion |
| Alamo courier | Seen on the Scrape road or among the wounded; companion; memorial |
| Scrape aid | Supplies for the repair; family trust |
| Knowledge claim | Intel → easier extraction; Time Ripples |
| Final choice | Ending family |

---

## 7. Endings

Checked in this order (first match wins):

1. **Stranded**: `extraction_result ≠ success`
2. **Paradox**: `timeline_risk ≥ 70`
3. **Protector**: `companion_saved = true`
4. **Observer**: otherwise

Recap screen explains it in kid language, e.g. Paradox: "You told people about the future too many times. Time noticed."

**Team reunion** (the two teammates you didn't pick): Observer and Protector end with the team back together in the lab. In Stranded, the teammates are still working on the window, a hopeful ending. In Paradox, they're there but something about them is subtly different.

**Character epilogue** (one line or card per character × ending = 12):
- Rowan: what she noticed (uses `goliad_testimony`, `courier_trust`)
- Morgan: whom she protected (uses `companion`, `bexar_choice`, `montage_choice`)
- Ellis: what she outsmarted (uses `bexar_choice=misdirect`, S_TRICK result, recovery used)

## 8. Balance check (current numbers)

| Meter | How high / low it can go | Notes |
|---|---|---|
| Time Ripples | max 110 → clamped 100 | Paradox takes about 3 "future" actions (e.g. truth 25 + warn 20 + reveal 25 = 70). It can't happen by accident. |
| Eyes on You | 0 – 100 | 70+ needs several risky choices plus failed sneaks |
| Device Power | 80 → 0 only if almost every QTE fails and you skip the repair | So Stranded-by-damage is rare; Stranded mostly comes from a failed extraction or Give Device |
| Endings per character | All 4 reachable for all 3 | Must be confirmed by automated graph tests |

Decisions per run: 7 main + Rowan's Goliad prompt = 8 (spec target 8–12), plus 5 chemistry puzzles (6 with the tutorial) and 2–3 biology/physics moments. QTEs per run: 6–8. Optional: add 1–2 small-talk choices per chapter that only change trust by ±1.

**8–12 min demo path:** `run_mode=demo`. Skip the tutorial → P0 → C1 → C3 → *bridge cards* → `CHEM_BATTERY` → S2. The demo still shows 3 chemistry puzzles (powder, wounds, battery) and 1 physics moment (sound). See the Demo snapshot below.

## 9. What the player sees (HUD & journal)

- **During play:** no meters on screen. The 🧪 flask icon appears when chemistry can be used (§5b), and toasts show after effects ("🌀 Time ripples", "Josefa will remember that.").
- **DEVICE button → Chrono-Compass screen:**
  - 👁 Eyes on You: Unnoticed (0–39) · Watched (40–69) · Suspected (70+)
  - 🌀 Time Ripples: Calm (0–39) · Rippling (40–69) · Breaking (70+)
  - 🔋 Device Power: %
  - 🎒 Supplies: 0–3 icons
- **Journal (field notes):** People page (Josefa & Tomás, Jonah: Distrusts / Wary / Neutral / Friendly / Trusts), Archive x / 9 with **Fact** / **Dramatized** labels, memorial entry if needed.
- **End recap:** ending card, character epilogue, your key choices, archive count.

## 10. Initial state (copy into `src/core/state.ts` later)

```ts
export const initialRunState = (characterId: CharacterId, runMode: RunMode = 'full'): RunState => ({
  character_id: characterId,
  run_mode: runMode,
  suspicion: 10,
  timeline_risk: 0,
  device_integrity: 80,
  family_trust: 0,
  courier_trust: 0,
  supplies: 1,
  recoveries_left: CHARACTERS[characterId].extraRecoveries, // ellis: 1, others: 0
  cover_identity: 'unset',
  device_exposed: false,
  gonzales_choice: 'unset',
  bexar_choice: 'unset',
  shelter_available: false,
  courier_plan: 'unset',
  courier_fate: 'unknown',
  montage_choice: 'unset',
  knowledge_claim: 'unset',
  intel: false,
  companion: 'none',
  final_choice: 'unset',
  companion_saved: false,
  return_window: false,
  extraction_result: 'unset',
  ending: 'unset',
  historical_records: [],
  science_notes: [],
});
```

## 11. Automated narrative validation (must pass before content is "done")

Run on every build against the real content data. **Reachability is proved by playing legal sequences of choices and QTE results**, never by setting variables by hand.

1. Every choice, timeout and QTE result points at a node that exists.
2. Every character (Rowan, Morgan, Ellis) can reach all four endings.
3. Every ending can be explained from `choiceLog` and `qteLog` (the recap generator produces a reason for each).
4. No scene references a character or event the player hasn't met, in both full and demo mode (e.g. no Tomás in demo, no Jonah dialogue when `courier_fate=lost`).
5. No branch produces an impossible state (meters in range, `courier_fate` consistent with `courier_plan`, `companion_saved` only if a companion exists, `ending` set exactly once).
6. Every QTE failure leads to a node that lets the story continue.
7. The full path and the demo path both complete for every character, within the time budget.
8. The story graph (`.dot` / `.svg`) is generated from the same data and attached to the build.
9. Every full run hits at least 5 chemistry puzzles plus at least 1 biology and 1 physics moment (the demo: at least 3 chemistry and 1 physics), and every puzzle has a Science Notebook note with a "Known in 1836?" label.
10. **Readability check** on all science text (§5c limits): word counts per question, answer and card, sentences of 15 words or fewer, and a Flesch-Kincaid grade of 6 or lower. Every unsafe wrong answer carries a ⚠️ line.
