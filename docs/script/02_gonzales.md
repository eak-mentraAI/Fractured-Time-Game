# 02 · C1 — Come and Take It

Rules: GAME_STATE.md §5, C1. History anchor: Gonzales, October 2, 1835.

### C1_CARD
**Chapter card:** COME AND TAKE IT
**Date line:** Gonzales, on the Guadalupe River · October 1, 1835

### C1_ARRIVE
🖼 g01_gonzales_town · portrait: YOU

NARRATION: A small town of log cabins. Everyone is outside, and everyone is talking at once.
NARRATION: In the middle of the road sits an ox cart. On the cart sits a very small brass cannon.
YOU (neutral): All this fuss over *that*?
  [R] Everyone keeps looking toward the river. They're scared, and trying not to show it.
  [M] There are little kids out here. If there's a fight, they're right in the middle.
  [E] That cannon couldn't knock over a fence. So this isn't really about the cannon.

[if cover_identity = truth] TOWNSWOMAN: That's her. The strange girl from the trail. Says she's from *tomorrow*.
[if cover_identity = fled] RIDER: You! You're the one who ran from us! … Well, you ran the right way, at least.
[if device_exposed] BOY: Did you hear? A girl in the woods has a watch that glows like a blue star!

### C1_STORY
🖼 g01_gonzales_town

OLD SETTLER: The government lent us that cannon four years back, to guard the town.
OLD SETTLER: Now a hundred soldiers are across the river, come to take it home.
TOWNSWOMAN: It isn't the cannon. It's being told what to do by an army.
NARRATION: Two women are sewing a white flag. A black star. A black cannon. Four words.
**Flag lettering (added in game):** COME AND TAKE IT
NARRATION: A skinny boy in a too-big gray coat stands guard with a rifle taller than he is.
OLD SETTLER: We need every pair of hands tonight. Even strange ones. What'll it be?

**▶ CHOICE `C1_HELP`** "How will you help?"

- **A · Help move the cannon**
  YOU (determined): Show me where to push.
  NARRATION: The settlers buried the cannon in a peach orchard to hide it. Tonight it comes back out.
  JONAH (hopeful): I'm Jonah. Jonah Pryor. I carry messages, mostly. Tonight I carry cannons.
- **B · Assist with supplies**
  YOU (neutral): I can carry. Food, water, whatever you need.
  TOWNSWOMAN: Bless you. Take these sacks to the men by the river. Quietly.
  NARRATION: She tucks a twist of salt and a clean cloth into your pocket for your trouble.
  TOAST: 🎒 Field Kit +1
- **X · Stay hidden and observe**
  YOU (neutral): I'll keep out of the way.
  NARRATION: You slip behind the cabins. Your job is to witness. So witness.
- **Y · Approach the Mexican soldiers**
  YOU (determined): Has anyone actually talked to them?
  OLD SETTLER: Talked? Girl, they've got lances.
  NARRATION: You walk down to the river anyway. → **C1_ORTIZ**

### C1_ORTIZ *(only after Y)*
🖼 g03_soldiers_river · body: c11_ortiz_body

NARRATION: Morning fog on the water. A young officer in a blue coat stands on the far bank.
ORTIZ: Buenos días, señorita. You are brave, or you are lost.
YOU (neutral): Maybe both. Why do you want the cannon?
ORTIZ: It was lent. When you lend a thing, you may ask for it back. That is all.
ORTIZ: My orders are to bring it home *without* a fight. I pray I can follow them.
YOU (worried): The people in town think you've come to hurt them.
ORTIZ: Half my men are farmers' sons. They think the same of the men with rifles.
ORTIZ: Tell them Teniente Ortiz would rather go home with no cannon than with a war.
NARRATION: Up the bank, a woman in a blue shawl waters her mules. She and her son watch you talk.
TOAST: 📜 Archive: The View Across the River

### C1_POWDER
🖼 g01_gonzales_town · prop card: d17_drying_powder · 🧪 flask cue

TOWNSWOMAN: Oh, no. Look at this. The powder keg tipped in the river crossing.
OLD SETTLER: Soaked through. It won't so much as fizzle.
YOU (neutral): Can I see?

**▶ SCIENCE `CHEM_POWDER`** (text in GAME_STATE.md §5c)

- ✓ OLD SETTLER: Huh. Sun and patience. The girl's got sense.
  TOAST: 👁 They trust you a little more.
  [if gonzales_choice = cannon] NARRATION: Dry powder means one trip, not three. The cannon crew can take their time.
- ✗ *(after second wrong answer)* TOWNSWOMAN: Mercy, child, get that away from the fire! … Here. We spread it in the sun. Far from any flame.
  TOAST: 👁 People are watching you.

### C1_NIGHT
🖼 A: g02_cannon_closeup · B/X/Y: g04_sneak_path · front: f01_grass

NARRATION: Night falls. Across the river, campfires. On this side, whispers.

**▶ QTE `C1_CANNON`** *(after A)*
**Prompt:** Push! Tap **left, right, left, right** in rhythm to roll the cannon.
- ✓ JONAH (hopeful): We did it! You push like an ox. That's a compliment.
  OLD SETTLER: You're one of us tonight, girl.
  TOAST: 👁 They trust you a little more.
- ✗ NARRATION: The wheel slips. You fall hard against the cart. Something in your pocket goes *crack*.
  YOU (worried): Please don't be the compass. … It's the compass.
  TOAST: 🔋 The device is damaged.

**▶ QTE `C1_SNEAK`** *(after B, X or Y)*
**Prompt:** Move while the lantern looks away. **Freeze** when it swings toward you.
*Lead-in line by choice:*
- B: NARRATION: Two sacks, one cornfield, and scouts with lanterns between you and the river.
- X: NARRATION: To see anything, you need to get closer. Without being seen yourself.
- Y: NARRATION: Now you have to get back into town. Anyone who sees you will think you're a spy.

- ✓ NARRATION: You reach the last cabin without a sound.
- ✗ SCOUT: Who's there? … Just that odd girl again. What's she doing out here?
  TOAST: 👁 People are watching you.

### C1_DAWN
🖼 g03_soldiers_river · front: f03_smoke

**Date line:** Before sunrise · October 2, 1835

NARRATION: Fog so thick you can't see the river. The settlers cross in the dark.
NARRATION: The white flag goes up. Someone touches a match to the little cannon.
NARRATION: One boom rolls across the water like thunder.
NARRATION: Shouting. A few shots in the fog. And then the soldiers turn and ride back toward Béxar.
[if gonzales_choice = approach] NARRATION: On the far bank, one officer looks back at the town for a long moment. Then he follows his men.
YOU (neutral): That's it? It's over?
OLD SETTLER: Over? Child, it's only just started.
NARRATION: He's right. You know he's right. This small morning is the first shot of the Texas Revolution.
  [R] YOU (worried): Nobody here knows what's coming. I do. And I can't say a word.
  [M] YOU (worried): These are the same people who'll be running for their lives by spring.
  [E] YOU (neutral): A hundred soldiers left without the cannon. I don't think either side wanted this.
TOAST: 📜 Archive: Come and Take It

### C1_SKIP
🖼 g01_gonzales_town → p02_vortex (short flash)

NARRATION: In your pocket, the compass sparks. The cabins blur. The leaves fall from the trees all at once.
LAB ✉: It's pulling you forward! Hold on to something!
YOU (worried): To WHAT?

→ **C2_CARD** (full) · **C3_CARD** (demo)
