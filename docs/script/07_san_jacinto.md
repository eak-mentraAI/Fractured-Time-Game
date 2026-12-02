# 07 · S2 — Eighteen Minutes

Rules: GAME_STATE.md §5, S2. Order: `entry → BATTLE_CARD → C6_FINAL → S_HELP (A only) → S_EXTRACT (unless Y) → S2_RESOLVE_ENDING`.
History anchor: the Battle of San Jacinto, April 21, 1836.
The battle is seen from the treeline, through smoke and distance. No fighting is shown up close.

### S2_CARD
**Chapter card:** EIGHTEEN MINUTES
**Date line:** San Jacinto · April 21, 1836 · Late afternoon

### S2_ENTRY
🖼 j03_battlefield · body + portrait of the companion

*Your companion is the one you chose at camp. If you weren't asked: Jonah if he got out of the Alamo; else Tomás if the Treviños trust you; else Will. The game autosaves here ("San Jacinto").*

**Jonah**
JONAH (neutral): I have a message for the far end of the line. I'm not walking past that prairie alone.
[if injured] JONAH (neutral): Leg's still stiff. Don't let me fall off anything.

**Tomás**
TOMÁS (brave): I have water for Papá's company. He's with Seguín's men. My uncle is over there, with the other army.
YOU (worried): Stay by the wagons with me, Tomás. Not one step closer.

**Will**
WILL (nervous): Captain says I'm to guard the supply carts by the oaks. And keep an eye on you. Both at once.
WILL (brave): Stay by me. If it starts, I'll think of something.

### BATTLE_CARD
🖼 j03_battlefield · front: f03_smoke

NARRATION: The Mexican camp is resting. The Texian line crosses the prairie, hidden by tall grass.
NARRATION: Two small cannons fire. Nine hundred voices shout, "Remember the Alamo! Remember Goliad!"
NARRATION: Smoke swallows everything. The battle lasts about eighteen minutes.
NARRATION: Afterward, Texian soldiers killed many Mexican soldiers who were trying to surrender or escape. Anger made the killing worse.
NARRATION: A witness should remember that part too.
NARRATION: Santa Anna was captured the next day. Texas had won the war. Mexico would refuse to accept that for years.
📜 Archive: San Jacinto

### C6_FINAL
🖼 j04_return_window · body: companion

NARRATION: In the oak grove, the air begins to turn. A ring of blue-white light opens like an eye.
VEGA ✉: The window is open! We can hold it for ninety seconds. Come home!

NARRATION: Loose horses and a runaway supply wagon crash through the edge of camp. The wagon tips.
NARRATION: [companion] is pinned against it as the horses thunder past.
- JONAH (scared): I'm stuck! Go! Don't you dare miss it on my account!
- TOMÁS (scared): I can't get out! Help!
- WILL (nervous): I'm all right! I'm— no. I'm stuck. I'm really stuck.

**▶ CHOICE `C6_FINAL`** "What will you do?" (timeout → A)

- **A · Help your companion** *[Risky]*
  [R] YOU (determined): I saw it tip before anyone. Hold still!
  [M] YOU (determined): I've got you. Let's go.
  [E] YOU (determined): New plan: you, out of there, right now.
  → **S_HELP**
- **A · Shield them** *[Risky]* *(Morgan only · 🐴)*
  YOU (determined): Get behind me. I'll hold it. You move!
  NARRATION: You plant your boots and take the whole weight on your shoulder.
  → **S_HELP**
- **B · Leave right now** *[Safe for you]*
  YOU (worried): I'm sorry. I'm so sorry. I can't miss it.
  NARRATION: You run for the light. Behind you, soldiers are already sprinting to help.
- **X 🌀 · Hide them and activate** *[Costs power. Someone may see.]*
  NARRATION: You pull [companion] free and into the grove, out of the way.
  YOU (determined): Stay down. Don't be scared of the light.
  NARRATION: You raise the compass. It blazes, and dims. [companion] sees everything.
  COMPANION: What… what *are* you?
  YOU (neutral): A friend. From a long way off. Remember me kindly.
  TOAST: 🌀 Time ripples. They saw the device.
- **Y · Use the compass's last power to save them** *[You can't go home this way]*
  VEGA ✉: The safety pulse! It will protect whoever holds it. But it takes everything the cell has.
  NARRATION: You press the compass into [companion]'s hands. Blue light folds around them like a shell.
  NARRATION: The horses swerve past. The light shrinks to a tiny, slow blink.
  NARRATION: In the grove, the window flickers shut.
  YOU (determined): They'll find another way to reach me. I know they will.
  → **S2_RESOLVE_ENDING** (no escape scene)

### S_HELP *(after A)*
🖼 j03_battlefield · front: f03_smoke

**▶ QTE `S_HELP`**
**Prompt:** Lift! The horses are coming! Tap **left, right, left, right**!
- ✓ NARRATION: [companion] scrambles free, and you both run.
  - JONAH (hopeful): You came back. Nobody comes back. You came back!
  - TOMÁS (happy): I knew it! I told Mamá you always come!
  - WILL (relieved): I owe you my life. I've never owed anybody that before.
- ✗ NARRATION: You can't shift it. Then other hands are there: two soldiers, heaving. They pull [companion] clear.
  NARRATION: Safe. But not because of you, and there's no time left to say goodbye.

### S_EXTRACT
🖼 j04_return_window → p02_vortex

VEGA ✉: Sixty seconds! Follow our signal!
**▶ QTE `S_EXTRACT`** (2 to 5 stages, by the difficulty rule)
**Prompts:** ① Through the smoke! ② Over the fallen oak! ③ Around the marsh! ④ Hold the compass steady… ⑤ JUMP!
[if intel] NARRATION: You know this ground. Every safe step of it.
[if device_integrity < 40] NARRATION: The compass sputters in your hand. The window shudders with it.

- ✓ NARRATION: Light. Wind. The sound of a thousand pages turning at once.
- ✗ *(lab boost: Device Power 40 or more, once)* NARRATION: You stumble. The window starts to close—
  VEGA ✉: Not yet it doesn't. Boosting the signal. Go again, straight at the light!
  *(retry at the easiest level)*
- ✗ *(second chance: Ellis, once)* 
  YOU (determined): Okay. New idea.
  *(retry, one step easier)*
- ✗ *(nothing left)* NARRATION: Your fingers touch the edge of the light. Then it isn't there.
  NARRATION: The window flickers shut. But the compass still blinks.

### S2_RESOLVE_ENDING
*No text. The game works out the ending here (GAME_STATE.md §7), then plays it from 08_endings.md.*
