# 05 · M — Spring 1836

Rules: GAME_STATE.md §5, M. *Not in the demo (replaced by bridge cards).*
M3 order: `C4_AID → M3_ROAD → PHYS_LEVER (A only) → C4_WAGON (A only) → C4_CROSSING (unless C4_WAGON ✓ or X) → CHEM_WATER → exit`.

---

## M1 · The Declaration (compass echo)

### M1_DECLARATION
🖼 n02_declaration_hall · fx: blue "echo" tint · prop card: n03_declaration_paper

**Card:** MEANWHILE · March 2, 1836 · Washington-on-the-Brazos
**Small print:** *Four days before the Alamo fell. The compass is replaying a recording. You are not there.*

NARRATION: A freezing, unfinished room, with cloth nailed over the window holes. The delegates approve a paper: Texas is a new country.
NARRATION: Their new constitution also protected slavery. The men inside the Alamo never found out.
  [R] YOU (neutral): About sixty names. I wonder whose names aren't on it.
  [M] YOU (neutral): Freedom. I want to know who it was for.
  [E] YOU (neutral): A freezing room, cloth for windows, a war they were losing. That takes nerve.
📜 Archive: The Declaration · Slavery in Texas

---

## M2 · Goliad

### CONTENT_NOTE_M2 *(content note; shown when content notes are on)*
**Card:** *This part of history includes war and loss. Nothing graphic is shown.*
**Buttons:** A · Continue — B · Skip the hardest part
*Skipping hides only the lines marked `[hard]` below. Choices, puzzles and records all stay.*

### M2_GOLIAD
🖼 n04_goliad_chapel

**Date line:** Goliad · March 27, 1836 · Evening

NARRATION: An old stone fort and its chapel. It is quiet. Too quiet.
[hard] NARRATION: Hundreds of Texian prisoners were held here. This morning, on General Santa Anna's orders, most of them were killed.
[hard] NARRATION: Some Mexicans risked their lives to save prisoners. Francita Alavez hid some of them.
[hard] NARRATION: On the same day, some people were cruel and some were brave.
📜 Archive: Goliad

### M2_SURVIVOR *(Rowan only · 🦌)*
🖼 n04_goliad_chapel · front: f04_brush

NARRATION: Wait. In the reeds by the river: a breath. Someone is hiding.
**Prompt:** Listen to the hidden survivor? **A · Yes** — **B · No**

- **Yes**
  SURVIVOR: Don't shout. Please. I ran when the smoke was thick. I swam the river.
  SURVIVOR: A soldier saw me go. A boy my own age. He looked right at me. And he looked away.
  SURVIVOR: Tell someone that boy let me live.
  YOU (neutral): I'll write it down. Every word.
  🦌 📜 Archive: A Voice from Goliad
- **No**
  NARRATION: You leave the reeds alone. Whoever it is deserves their hiding place.

---

## M3 · The Runaway Scrape

### M3_ARRIVE
🖼 n05_runaway_road · body: c14_refugee_family

**Date line:** East Texas · March–April 1836

NARRATION: Rain. Mud to the ankles. A whole country on the road at once, walking east, away from the army.
[if courier_fate = safe] JONAH (hopeful): HEY! It's me! I got the letter through! I ride messages for the army now.
[if courier_fate = safe] JONAH (neutral): They're camped up on the Brazos. I'll look for you when they move. Don't get stuck!
NARRATION: Ahead, a flooded brown river. A wagon sunk to its axle. Sick and hurt people under a dripping canvas.
[if shelter_available] TOMÁS (scared): It's you! Help us! Mamá, it's our friend!
[if courier_fate = injured] NARRATION: One of the people under the canvas wears a tan hat. Jonah. He's hurt, and very tired.

### C4_AID
**▶ CHOICE `C4_AID`** "Who do you help?" (timeout → B)

- **A · Free the stuck wagon**
  YOU (determined): That wagon isn't moving without help. Let's go.
- **A · Lift the wheel yourself** *(Morgan only · 🐴)*
  YOU (determined): Everybody off the wagon. I'll take the wheel.
  [if shelter_available] JOSEFA (worried): It is too heavy for one girl!
  YOU (happy): Good thing I'm not just any girl.
- **B · Help the wounded**
  YOU (determined): Who's looking after these people? … Then I am.
    [R] Who's hurt worst? Tell me, and I'll start there.
  NARRATION: Clean cloth. Salt water. A dry blanket. Small things, done carefully.
  [if courier_fate = injured] JONAH (hopeful): I knew you'd turn up. You always turn up.
  [if courier_fate = injured] TOAST: Jonah will remember that.
- **X 🌀 · Find another crossing (use the device's map)** *(shown unless the Treviños shelter you)*
  NARRATION: Behind a tree, you wake the compass. Its map glows: a shallow ford, half a mile north.
  YOU (neutral): Everyone! This way! There's a better place to cross!
  NARRATION: They follow you. Nobody asks how you knew. Yet. Every family gets across.
  TOAST: 🌀 Time ripples. You led them with knowledge from the future.
- **X · Follow Tomás to a ford he knows** *(shown if the Treviños shelter you)*
  TOMÁS (brave): My uncle showed me a shallow place! I can take everyone!
  YOU (happy): Lead on. I'll bring up the back.
  NARRATION: Tomás walks at the front like a small general. Every family gets across.
- **Y · Continue on**
  YOU (worried): The compass is almost dead. If I stop, I might never get home.
  [if shelter_available] NARRATION: Tomás watches you walk past. He doesn't call out again.
  [if shelter_available] TOAST: Josefa will remember that.

### M3_ROAD
🖼 n05_runaway_road · body: c15_lucy_isaac

NARRATION: A woman and a boy walk the other way. West, against the whole crowd.
LUCY: I'm Lucy. This is my son, Isaac. Everybody's running from that army. We're walking toward it.
LUCY: Mexico's army says anyone who reaches them is free. So we're going to them.
ISAAC: We walk at night. Mama planned the whole way.

**▶ CHOICE `M3_ROAD`** (timeout → B)

- **A · Share food from your kit**
  LUCY: Thank you. We'll remember the girl who shared.
- **B · Wish them a safe journey**
  YOU (neutral): Safe road to you both.
  LUCY: And to you.
  NARRATION: Isaac waves until the rain hides him.

📜 *Read more in your Archive: Slavery in Texas*

### PHYS_LEVER *(only after A)*
🖼 n06_stuck_wagon · ⚙️ lever cue

NARRATION: Four people heaving on the wheel have moved it exactly nowhere.

**▶ SCIENCE `PHYS_LEVER`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: A fence pole, a flat rock, and one good idea. The axle creaks upward.
- ✗ *(after second wrong answer)* WAGON DRIVER: A long pole over a rock would do it. No time now. We do it the hard way.

### C4_WAGON *(only after A)*
🖼 n06_stuck_wagon

**▶ QTE `C4_WAGON`**
**Prompt:** Heave! Tap **left, right, left, right** to free the wheel.
- ✓ NARRATION: The mud lets go with a great sucking sound. The wagon rolls straight on across the shallows, and you ride with it.
  [if shelter_available] JOSEFA (grateful): Twice now. Twice you have come when we needed someone.
  [if shelter_available] TOAST: Josefa will remember that.
  [if not shelter_available] WAGON DRIVER: Bless you, girl. Take some of this. We'd have lost it all anyway.
  → **CHEM_WATER**
- ✗ NARRATION: The wheel drops back. A crate bursts open in the mud. It takes six more people and most of an hour.
  [not Morgan's option] NARRATION: You land on your side. On the compass.
  → **C4_CROSSING**

### C4_CROSSING *(skipped after a freed wagon or a ford)*
🖼 n07_river_crossing

NARRATION: The river is fast and brown. One rope stretches across it, and everyone is waiting their turn.
**▶ QTE `C4_CROSSING`**
**Prompt:** Hold the rope. Step when the current eases! Five steps.
- ✓ NARRATION: Step. Pull. Step. Then gravel under your boots. A family on the bank shares their bread with you.
- ✗ NARRATION: The current knocks your feet out. You hold the rope and pull yourself to the bank, dripping.
  NARRATION: Your bag is lighter. The compass is full of river.

### CHEM_WATER
🖼 n07_river_crossing · prop card: d14_water_filter · 🧪 flask cue

MOTHER: Muddy river water is all there is. My little one's been sick since Tuesday.

**▶ SCIENCE `CHEM_WATER`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: Settle. Filter. Boil. By nightfall a dozen families are doing it your way.
  [if shelter_available] JOSEFA (grateful): Tomás will drink this. Thank you.
  [if shelter_available] TOAST: Josefa will remember that.
  [Morgan, first try] NARRATION: A grandmother presses a warm corn cake into your hands and won't take no.
- ✗ *(after second wrong answer)* NARRATION: Families keep drinking the muddy water. You share your clean cloth and salt where you can.
  GRANDMOTHER: Let it settle. Sand and charcoal. Then boil. That is how my mother did it.

### M3_EXIT
🖼 n05_runaway_road

NARRATION: East, always east. Somewhere behind you, both armies. Nobody knows which way Houston will turn.
  [R] YOU (neutral): I've been counting faces. They're people. Not a line in a book.
  [M] YOU (neutral): Every one of them got a little farther today.
  [E] YOU (neutral): Everyone's running. Sooner or later, somebody turns around.
📜 Archive: The Runaway Scrape

NARRATION: The compass sparks, weaker than before. The rain stops. The road dries.
VEGA ✉: One more jump, we think. You're low on power. Recharge it, and we can bring you home.

→ **S1_CARD**
