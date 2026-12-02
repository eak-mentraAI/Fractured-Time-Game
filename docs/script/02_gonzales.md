# 02 · C1 — Come and Take It

Rules: GAME_STATE.md §5, C1. Order: `entry → C1_HELP → CHEM_POWDER → C1_CANNON or C1_SNEAK (none for B) → exit`.
History anchor: Gonzales, October 2, 1835.

### C1_CARD
**Chapter card:** COME AND TAKE IT
**Date line:** Gonzales, on the Guadalupe River · October 1, 1835

### C1_ENTRY
🖼 g01_gonzales_town · portrait: YOU

NARRATION: A small town of log cabins. In the road sits an ox cart. On the cart sits a very small brass cannon.
YOU (neutral): All this fuss over *that*?
  [R] Why does everyone keep looking at the river?
  [M] There are little kids out here. Right in the middle.
  [E] That cannon couldn't knock over a fence. So this isn't about the cannon.

[if confused] WILL (relieved): Here we are. Gonzales. Stay near me. I'm guarding. I've never guarded anything.
[if not confused] WILL (nervous): Will Carter. I'm s'posed to be guarding. I've never guarded anything.
[if cover_identity = truth] TOWNSWOMAN: That's her. The strange girl. Says she's from *tomorrow*.
[if cover_identity = fled] RIDER: You! The one who ran from us! Well, you ran the right way.
[if device_exposed] BOY: A girl in the woods has a watch that glows like a blue star!

OLD SETTLER: The government lent us that cannon four years back. Now a hundred soldiers are across the river to take it home.
[full only] TOWNSWOMAN: It isn't the cannon. It's being told what to do by an army.
[full only] NARRATION: Two women are sewing a white flag: a black star, a black cannon, four words.
**Flag lettering (added in game):** COME AND TAKE IT
OLD SETTLER: We need every pair of hands tonight. Even strange ones.

### C1_HELP
**▶ CHOICE `C1_HELP`** "How will you help?" (timeout → X)

- **A · Help move the cannon**
  YOU (determined): Show me where to push.
    [M] Move over. I've got this end.
  NARRATION: The settlers hid the cannon in a peach orchard. Tonight it comes back out.
  JONAH (hopeful): I'm Jonah Pryor. I carry messages, mostly. Tonight I carry cannons.
- **B · Carry supplies for the town**
  YOU (neutral): I can carry. Food, water, whatever you need.
  TOWNSWOMAN: Bless you. These go to the men by the river.
  NARRATION: You work all evening in plain sight. Nobody looks twice at a girl with a sack.
  NARRATION: She tucks salt and a clean cloth into your pocket for your trouble.
- **X · Stay hidden and observe**
  YOU (neutral): I'll keep out of the way.
    [R] I see more from the edges anyway.
  NARRATION: Your job is to witness. So witness.
- **Y · Approach the Mexican soldiers**
  YOU (determined): Has anyone actually talked to them?
    [E] Everybody's guessing what they want. I'd rather ask.
  → **C1_ORTIZ**

### C1_ORTIZ *(only after Y)*
🖼 g03_soldiers_river · body: c11_ortiz_body

NARRATION: Morning fog on the water. A young officer in a blue coat stands on the far bank.
ORTIZ: Buenos días, señorita. Good morning. You are brave, or you are lost.
YOU (neutral): Maybe both. Why are you here?
ORTIZ: Mexico's government sent us for the cannon. These are Mexico's laws and Mexico's land.
ORTIZ: My orders are to bring it home *without* a fight. I pray I can follow them.
ORTIZ: Half my men are farmers' sons. They fear the men with rifles, too.
ORTIZ: Go back by the cornfield path. Nobody watches it. I would not see you hurt for asking a question.
TOAST: Teniente Ortiz will remember you.

### CHEM_POWDER
🖼 g01_gonzales_town · prop card: d17_drying_powder · 🧪 flask cue

OLD SETTLER: The powder got damp at the river. No dry powder, no boom. No boom, and they just ride in and take it.
NARRATION: A man carries the damp sack toward the cook fire.
YOU (worried): Wait. Can I see that first?

**▶ SCIENCE `CHEM_POWDER`** (text in GAME_STATE.md §5c)

- ✓ OLD SETTLER: Sun and patience. Huh. The girl's got sense.
- ✗ *(after second wrong answer)* TOWNSWOMAN: Mercy! Not near my fire, and more powder won't mend it. Spread it thin in the sun, child. Far from any flame.

### C1_CANNON *(after A)*
🖼 g02_cannon_closeup

**▶ QTE `C1_CANNON`**
**Prompt:** Push! Tap **left, right, left, right** to roll the cannon.
- ✓ JONAH (hopeful): We did it! You push like an ox. That's a compliment.
  TOAST: The volunteers trust you a little more.
- ✗ NARRATION: The wheel slips. You fall against the cart. Something in your pocket goes *crack*.
  YOU (worried): Please don't be the compass. … It's the compass.

### C1_SNEAK *(after X or Y)*
🖼 g04_sneak_path · front: f01_grass

- X: NARRATION: To see anything, you need to get closer. Without being seen yourself.
- Y: NARRATION: The cornfield path, just as he said. But a scout's lantern still swings across it.

**▶ QTE `C1_SNEAK`**
**Prompt:** Move while the lantern looks away. **Freeze** when it swings toward you.
- ✓ NARRATION: You reach the last cabin without a sound.
- ✗ SCOUT: Who's there? … That odd girl again. What's she doing out here?

### C1_EXIT
🖼 g03_soldiers_river · front: f03_smoke

**Date line:** Before sunrise · October 2, 1835

NARRATION: Fog so thick you can't see the river. The white flag goes up.
NARRATION: One small boom rolls over the water. Shouting. A few shots. Then the soldiers turn back toward Béxar.
[if gonzales_choice = approach] NARRATION: On the far bank, one officer looks back at the town. Then he follows his men.
YOU (neutral): That's it? It's over?
OLD SETTLER: Over? Child, it's only just started.
  [R] YOU (worried): Nobody here knows what's coming. I do. And I can't say a word.
  [M] YOU (worried): By spring, these same families will be running.
  [E] YOU (neutral): A hundred soldiers left without the cannon. I don't think either side wanted this.
📜 Archive: Come and Take It [+ The View Across the River, if you met Ortiz]

NARRATION: In your pocket, the compass sparks. The leaves fall from the trees all at once.
VEGA ✉: It's pulling you forward. Hold on. We're with you.
YOU (worried): Hold on to WHAT?

→ **C2_CARD** (full) · **CONTENT_NOTE_C3** (demo)
