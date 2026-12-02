# 07 · S2 — Eighteen Minutes

Rules: GAME_STATE.md §5, S2. History anchor: the Battle of San Jacinto, April 21, 1836.
The battle is seen from the treeline, through smoke and distance. No fighting is shown up close.

### S2_CARD
**Chapter card:** EIGHTEEN MINUTES
**Date line:** San Jacinto · April 21, 1836 · Late afternoon

### S2_COMPANION
🖼 j03_battlefield (before the smoke) · body + portrait of the companion

*One of three, by the `companion` rule:*

**Jonah** (`courier_fate` = safe or injured)
JONAH (neutral): I've a dispatch for the far end of the line, and I'm not riding past that prairie alone.
[if injured] JONAH (neutral): Leg's still stiff. Don't let me fall off anything.
JONAH (hopeful): Walk with me as far as the oaks? You're good luck. Strange luck, but good.

**Tomás** (else, `family_trust ≥ 1`)
TOMÁS (brave): Mamá sent me with water for Papá's company. Look, I have a card in my hat, like Seguín's men!
YOU (worried): Tomás, you should not be this close.
TOMÁS (happy): Then walk with me, and I'll be safe. You always know where to go.

**Will** (otherwise)
[full game] WILL (nervous): Captain says I'm to guard the supply carts by the oaks. And to keep an eye on you. Both at once.
[demo] WILL (nervous): Halt! Oh. You're a girl. I'm Will Carter. I'm seventeen. I'm guarding these supply carts.
WILL (brave): Stay by me. If it starts, I'll… well. I'll think of something.

### S2_BATTLE
🖼 j03_battlefield · front: f03_smoke

NARRATION: Half past four. The Mexican camp is resting. Nobody there expects an attack this late in the day.
NARRATION: The Texian line walks out across the prairie, quiet, hidden by a rise in the ground and the tall grass.
NARRATION: Then two small cannons fire, and nine hundred voices shout at once.
**Lettered on screen:** "REMEMBER THE ALAMO! REMEMBER GOLIAD!"
NARRATION: Smoke swallows everything. It is over in about eighteen minutes.
NARRATION: But the anger did not stop when the battle did. Many soldiers who tried to surrender were not spared.
NARRATION: Historians don't look away from that part. Neither should a witness.
NARRATION: General Santa Anna was captured the next day. Texas had won its independence from Mexico.
TOAST: 📜 Archive: San Jacinto

### S2_WINDOW
🖼 j04_return_window · body: companion

[if return_window] NARRATION: In the oak grove, the air begins to turn. A ring of blue-white light opens like an eye.
[if return_window] LAB ✉: WINDOW IS OPEN! We can hold it for ninety seconds! RUN!
[if not return_window] NARRATION: You reach the oak grove. The compass is dark and cold. No light opens in the trees.
[if not return_window] YOU (worried): Come on. Please. … Nothing.

NARRATION: Behind you, a crash. A runaway supply cart has tipped over at the edge of the trees.
NARRATION: [companion] is on the ground beside it, coat pinned under the cart. The dry grass around it is starting to burn.
COMPANION LINE:
- JONAH (scared): I'm stuck! Go on, go! Don't you dare miss it on my account!
- TOMÁS (scared): I can't get loose! I can't—! Help!
- WILL (nervous): I'm all right! I'm— no. No, I'm stuck. I'm really stuck.

**▶ CHOICE `C6_FINAL`** "What will you do?"

- **A · Help your companion**
  YOU (determined): I'm not leaving you under a cart. Hold on!
  → **QTE `S_HELP`**, then `S_EXTRACT` (harder: you've used up time)
- **A · Shield them** *(Morgan only · 🐴)*
  YOU (determined): Get behind me. I'll hold the cart. You pull!
  NARRATION: You plant your boots and take the whole weight of it on your shoulder.
  → **QTE `S_HELP`** (wider window), then `S_EXTRACT`
- **B · Leave immediately**
  YOU (worried): I'm sorry. I'm so sorry. I can't miss it.
  NARRATION: You run for the light. Behind you, soldiers are already sprinting toward the cart.
  → `S_EXTRACT` (easier: you have the most time)
- **X · Hide them and activate**
  NARRATION: You tear the coat free and drag [companion] into the grove with you, out of the smoke.
  YOU (determined): Stay down. Don't be scared of the light.
  [if return_window] NARRATION: You raise the compass. It blazes. [companion] sees everything.
  [if not return_window] NARRATION: You raise the compass. It gives one last weak, blue flicker. [companion] sees it.
  COMPANION: What… what *are* you?
  YOU (neutral): A friend. From a long way off. Remember me kindly.
  TOAST: 🌀 Time ripples. They saw the device.
  → `S_EXTRACT`
- **Y · Give them the device**
  LAB ✉: The emergency field! One burst! It protects whoever's holding it! But it uses EVERYTHING!
  NARRATION: You press the compass into [companion]'s hands. Blue light folds around them like a shell.
  NARRATION: The fire passes over. The cart lifts and rolls away. And the compass goes dark for good.
  NARRATION: In the grove, the window flickers once, and closes.
  YOU (neutral): Worth it.
  → **ending** (no extraction)

### S2_HELP_QTE
🖼 j03_battlefield · front: f03_smoke

**▶ QTE `S_HELP`**
**Prompt:** Lift! Tap **left, right, left, right** in rhythm. The fire is coming!
- ✓ NARRATION: The cart tips. The coat tears free. [companion] scrambles out and you both run.
  - JONAH (hopeful): You came back. Nobody comes back. You came back!
  - TOMÁS (happy): I knew it! I told Mamá you always come!
  - WILL (relieved): I owe you my life. I've never owed anybody that before.
- ✗ NARRATION: You can't shift it. Then other hands are there: two soldiers, heaving. They pull [companion] clear.
  NARRATION: Safe. But not because of you, and there's no time left to say goodbye.

### S2_EXTRACT_QTE
🖼 j04_return_window → p02_vortex

*(skipped if the window never opened, or after Y)*

LAB ✉: Sixty seconds! Follow our signal!
**▶ QTE `S_EXTRACT`** (2 to 5 stages, by the difficulty rule)
**Prompts:** ① Through the smoke! ② Over the fallen oak! ③ Hold the compass steady… ④ Match the pulse! ⑤ JUMP!
*[if intel]* NARRATION: You know this ground. Every safe step of it.
*[if device_integrity < 40]* NARRATION: The compass sputters in your hand. The window shudders with it.

- ✓ NARRATION: Light. Wind. The sound of a thousand pages turning at once.
  → **ending**
- ✗ *(recovery left)* NARRATION: You stumble. The window starts to close—
  YOU (determined): Okay. New idea.
  TOAST: 🦊 Second chance!
  *(retry, one step easier)*
- ✗ *(no recovery)* NARRATION: Your fingers touch the edge of the light. And then it isn't there.
  NARRATION: Just an oak grove, and smoke, and evening coming on.
  LAB ✉: …lost the lock… keep trying… we will not stop tr…
  → **ending**

### S2_NO_WINDOW *(only if the window never opened)*
*Plays after the choice resolves (A, B or X). Y already has its own lines.*
NARRATION: You stand in the grove a long time. No light comes.
NARRATION: The compass sits in your palm like any old piece of brass.
→ **ending**
