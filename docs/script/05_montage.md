# 05 · M — Spring 1836

Rules: GAME_STATE.md §5, M. Three short parts in date order. *Not in the demo (replaced by bridge cards).*

### M_CARD
**Chapter card:** SPRING 1836
**Sub-line:** Three things you need to see

---

## M1 · The Declaration (compass echo)

### M1_ECHO
🖼 n02_declaration_hall · blue "echo" tint over the picture · prop card: n03_declaration_paper

**Card:** MEANWHILE · March 2, 1836 · Washington-on-the-Brazos
**Small print:** *Four days before the Alamo fell. The compass is replaying a recording. You are not there.*

LAB ✉: The compass logged this while you were inside the walls. You should see it.
NARRATION: An unfinished wooden building. Cloth nailed over the window holes. It is freezing.
NARRATION: Fifty-nine men sign a paper that says Texas is no longer part of Mexico. It is a new country.
NARRATION: Two of the signers, José Antonio Navarro and José Francisco Ruiz, were born in Béxar. Texas was their home first.
NARRATION: The men inside the Alamo never found out. They were still fighting for a country that had just changed its name.
NARRATION: The same meeting wrote a constitution. It promised freedom, and it also protected slavery. Both things are true.
  [R] YOU (neutral): Fifty-nine names. I wonder whose names aren't on it.
  [M] YOU (neutral): Freedom for some. I'll remember that part too.
  [E] YOU (neutral): They signed it in a room with no windows, in a war they were losing. That takes nerve.
TOAST: 📜 Archive: The Declaration

---

## M2 · Goliad

### M2_GOLIAD
🖼 n04_goliad_chapel

**Date line:** Goliad · March 27, 1836 · Evening

NARRATION: The compass sets you down beside an old stone fort and its chapel. It is quiet. Too quiet.
NARRATION: About four hundred Texian soldiers surrendered near here after a battle on the open prairie.
NARRATION: They believed they would be sent home. This morning, on orders from General Santa Anna, most of them were killed.
NARRATION: Some Mexican officers argued against that order. A woman named Francita Alavez hid prisoners and saved their lives.
NARRATION: Texans would call her the Angel of Goliad. Cruelty and courage wore the same uniform that day.
YOU (worried): I'm not going any closer. I've seen enough to remember.
TOAST: 📜 Archive: Goliad

### M2_SURVIVOR *(Rowan only · 🦌)*
🖼 n04_goliad_chapel · front: f04_brush

NARRATION: Wait. In the reeds by the river: a breath. Someone is hiding.
**Prompt:** Listen to the hidden survivor? **A · Yes** — **B · No**

- **Yes**
  SURVIVOR: Don't shout. Please. I ran when the smoke was thick. I swam the river.
  SURVIVOR: A soldier saw me go. A boy my own age. He looked right at me. And he looked away.
  SURVIVOR: Tell someone I was here. Tell someone that boy let me live.
  YOU (neutral): I'll write it down. Every word.
  TOAST: 🦌 📜 Archive: A Voice from Goliad
- **No**
  NARRATION: You leave the reeds alone. Whoever it is deserves their hiding place.

---

## M3 · The Runaway Scrape

### M3_ROAD
🖼 n05_runaway_road · body: c14_refugee_family

**Date line:** East Texas · Early April 1836

NARRATION: Rain. Mud to the ankles. A whole country on the road at once, walking east.
NARRATION: When news of the Alamo and Goliad spread, families grabbed what they could carry and ran from the army.
NARRATION: Anglo settlers. Tejano families. Enslaved Black people, forced to run with the people who held them.
NARRATION: Some of them slipped away toward the Mexican army instead, because Mexico had outlawed slavery.
NARRATION: People called it the Runaway Scrape. Many got sick. Some never reached the other side.

[if courier_fate = safe] 🖼 portrait: JONAH
[if courier_fate = safe] JONAH (hopeful): Hey! HEY! It's me! I got the letter through! I've been riding messages for the army since.
[if courier_fate = safe] YOU (happy): Jonah! You made it!
[if courier_fate = safe] JONAH (neutral): They're camped east of here. I'll look for you there. Don't get stuck in this mud!

### M3_PROBLEM
🖼 n05_runaway_road

NARRATION: Ahead, the road meets a flooded brown river. And three problems at once.
NARRATION: A wagon is sunk to its axle in the mud.
[if shelter_available] NARRATION: You know that wagon. That's Tomás on the seat, and Josefa pulling at the wheel.
[if shelter_available] TOMÁS (scared): It's you! Help us! Mamá, it's our friend!
NARRATION: Beside the road, sick and hurt people lie under a dripping canvas.
[if courier_fate = injured] NARRATION: One of them wears a tan hat. Jonah. His leg is bound and he's gray in the face.
NARRATION: And at the river, everyone is fighting over one rope and one crossing.

**▶ CHOICE `C4_AID`** "Who do you help?"

- **A · Free the stuck wagon**
  YOU (determined): That wagon isn't moving without help. Let's go.
  → `PHYS_LEVER` → `C4_WAGON` → `C4_CROSSING`
- **A · Lift the wheel yourself** *(Morgan only · 🐴)*
  YOU (determined): Everybody off the wagon. I'll take the wheel. I've got it.
  [if shelter_available] JOSEFA (worried): It is too heavy for one girl!
  YOU (happy): Good thing I'm not just any girl.
  → `PHYS_LEVER` → `C4_WAGON` → `C4_CROSSING`
- **B · Help the wounded**
  YOU (determined): Who's looking after these people? … Then I am.
  NARRATION: Clean cloth. Salt water. A dry blanket moved under the canvas. Small things, done carefully.
  [if supplies ≥ 1] TOAST: 🎒 Field Kit −1
  TOAST: 👁 They trust you a little more.
  [if courier_fate = injured] JONAH (hopeful): I knew you'd turn up. You always turn up.
  [if courier_fate = injured] YOU (neutral): Hold still. This leg needs a clean wrap.
  [if courier_fate = injured] TOAST: Jonah will remember that.
  → `C4_CROSSING`
- **X · Find another crossing**
  NARRATION: You step behind a tree and wake the compass. Its map glows: a shallow ford, half a mile north.
  YOU (neutral): Everyone! This way! There's a better place to cross!
  NARRATION: They follow you. Nobody asks how you knew. Yet.
  NARRATION: At the ford the water is only knee deep. Every wagon and every family gets across.
  TOAST: 🌀 Time ripples. You led them with knowledge from the future.
  → `M3_WATER`
- **Y · Continue on**
  YOU (worried): I can't fix this. I have to get to the army camp.
  [if shelter_available] NARRATION: Tomás watches you walk past. He doesn't call out again.
  [if shelter_available] TOAST: Josefa will remember that.
  → `C4_CROSSING`

### M3_LEVER *(only after A)*
🖼 n06_stuck_wagon · ⚙️ lever cue

NARRATION: The wheel is buried deep. Four people heaving on it have moved it exactly nowhere.

**▶ SCIENCE `PHYS_LEVER`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: A fence pole, a flat rock, and one good idea. The axle creaks upward.
  [Morgan] NARRATION: With your weight on the long end of the pole, it rises like it weighs nothing.
  [Morgan] TOAST: 🐴 Extra time on the wagon.
- ✗ *(after second wrong answer)* NARRATION: A long pole over a rock would do it: a lever. For now, you'll have to do it the hard way.

### M3_WAGON_QTE
🖼 n06_stuck_wagon

**▶ QTE `C4_WAGON`**
**Prompt:** Heave! Tap **left, right, left, right** in rhythm to free the wheel.
- ✓ NARRATION: With a great sucking sound, the mud lets go. The wagon rolls.
  [if shelter_available] JOSEFA (grateful): Twice now. Twice you have come when we needed someone.
  [if shelter_available] TOAST: Josefa will remember that.
  [if not shelter_available] WAGON DRIVER: Bless you, girl. Here, take some of this. We'd have lost it all anyway.
  TOAST: 🎒 Field Kit +1 · 👁 They trust you a little more.
- ✗ NARRATION: The wheel drops back. A crate slides off and bursts open in the mud.
  TOAST: 🎒 Field Kit −1
  [not Morgan's option] NARRATION: You land on your side. On the compass.
  [not Morgan's option] TOAST: 🔋 The device is damaged.
  NARRATION: It takes six more people and most of an hour, but the wagon comes free in the end.

### M3_CROSSING_QTE
🖼 n07_river_crossing

NARRATION: The river is fast and brown and cold. One rope. One chance to keep your feet.
**▶ QTE `C4_CROSSING`**
**Prompt:** Hold the rope! Tap **left, right** in rhythm. Don't let go!
- ✓ NARRATION: Step. Pull. Step. Pull. Then gravel under your boots, and the far bank.
- ✗ NARRATION: The current takes your legs. You go under, come up coughing, and drag yourself out downstream.
  NARRATION: Your bag is lighter. The compass is full of river.
  TOAST: 🎒 Field Kit −1 · 🔋 The device is badly damaged.

### M3_WATER
🖼 n07_river_crossing · prop card: d14_water_filter · 🧪 flask cue

NARRATION: On the far bank, families fill their cups straight from the muddy river.
MOTHER: It's all there is. My little one's been sick since Tuesday.

**▶ SCIENCE `CHEM_WATER`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: Settle. Filter. Boil. By nightfall a dozen families are doing it your way.
  TOAST: 👁 They trust you a little more.
  [if shelter_available] JOSEFA (grateful): Tomás will drink this. Thank you.
  [if shelter_available] TOAST: Josefa will remember that.
  [Morgan] NARRATION: A grandmother presses a warm corn cake into your hands and won't take no.
  [Morgan] TOAST: 🐴 🎒 Field Kit +1
- ✗ *(after second wrong answer)* NARRATION: A child near you gets worse in the night. You use your own clean cloth and salt to help.
  NARRATION: Next time: let it settle, pour it through sand and charcoal, and boil it.
  TOAST: 🎒 Field Kit −1

### M3_END
🖼 n05_runaway_road

NARRATION: East, always east. Behind you, the army of Santa Anna. Ahead, somewhere, the army of Sam Houston.
  [R] YOU (neutral): I've been counting faces. I want to remember that they were people, not a line in a book.
  [M] YOU (neutral): Every one of them got a little farther today. That has to count for something.
  [E] YOU (neutral): Everyone's running. Sooner or later, somebody has to turn around.
TOAST: 📜 Archive: The Runaway Scrape

### M3_SKIP
NARRATION: The compass sparks, weaker than before. The rain stops. The road dries.
LAB ✉: Last jump. We think. You're low on power. Find a way to recharge and we can bring you home.

→ **S1_CARD**
