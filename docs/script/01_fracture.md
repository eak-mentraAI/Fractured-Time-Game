# 01 · P0 — The Fracture

Rules: GAME_STATE.md §5, P0. Order: `P0_INTRO → P0_COVER → P0_HIDE (skipped if truth)`.

### P0_INTRO
*The launch plays here so that skipped-tutorial and demo runs see it too.*
🖼 p01_research_site → p02_vortex

VEGA: Power cell steady. Opening the window in three… two…
NARRATION: The compass glows blue. Then it glows *too* blue.
VEGA: The cell is overloading. That's my mistake, not yours. Shutting down—
NARRATION: The glass cracks. The world tears like paper.

🖼 p03_woods_riders · front: f04_brush · prop card: d02_compass_cracked

**Card:** Somewhere in Texas · Late September 1835

NARRATION: Cold ground. Wet leaves. Birdsong.
YOU (worried): Ow. Okay. I'm okay.
  [R] Oak trees. Morning light. Hoofprints in the mud. Fresh ones.
  [M] Arms, legs, head. Nothing broken. Good.
  [E] Well. That was not ten calm minutes.
NARRATION: The Chrono-Compass lies in the grass, cracked and flickering.
LAB ✉: …can you hear… cell is cracked… stay hid…
NARRATION: Hoofbeats. Three riders, and a skinny boy on foot.
RIDER: You there! Girl! Where did you come from?

### P0_COVER
**▶ CHOICE `P0_COVER`** "Where did you come from?" (timeout → B)

- **A · "I'm traveling. I got separated from my people."**
  YOU (neutral): I'm traveling, sir. I got separated from my people on the road.
  RIDER: You picked a poor week for it. Follow this trail east to Gonzales.
- **B · "I… don't understand."**
  YOU (worried): I… I don't understand what happened.
  WILL (nervous): She's lost, Pa. I'll walk her in. Let me water the horses first.
  NARRATION: The riders go ahead. The boy leads two horses down to the creek.
- **X · "Run!"**
  NARRATION: You bolt for the thick brush. You know exactly where you're going to hide.
  RIDER: Hey! Come back! We mean no harm!
- **Y 🌀 · "Tell the truth."**
  YOU (determined): I'm from the future. Almost two hundred years from now.
  NARRATION: The riders stare. One laughs. One doesn't.
  RIDER: Girl's had too much sun. Harmless. Leave her be.
  NARRATION: They don't search you. They ride on, shaking their heads.
  TOAST: 🌀 Time ripples. Someone will remember what you said.

### P0_HIDE *(skipped if you told the truth)*
🖼 p04_brush_hide · front: f04_brush

NARRATION: The compass sparks, bright as a lantern. More riders are coming.
**▶ QTE `P0_HIDE`**
**Prompt:** Hide the light! Follow the arrows.

- ✓ NARRATION: You fold both hands over the compass and hold your breath. Nobody sees.
- ✗ NARRATION: Blue light spills through your fingers. A rider turns in his saddle and stares.
  RIDER 2: What in the world was that?
  TOAST: 🌀 Someone saw the device.

### P0_LAB
🖼 p04_brush_hide · prop card: d02_compass_cracked

VEGA ✉: This is Dr. Vega. This is not your fault. We are bringing you home.
LAB ✉: The power cell cracked. We can't open a window until you recharge it.
  [lab=M] Are you hurt? Answer that first.
  [lab=E] On the bright side, I've always wanted to fix something from two hundred years away.
  [lab=R] Tell us what you see. Everything.
LAB ✉: And the compass is stuck on big moments in history. It will pull you forward.
YOU (worried): Forward to when?
VEGA ✉: We don't know yet. Stay hidden. Remember Rule One.
YOU (determined): Then I'd better see where I am.
  [R] Gonzales. A cannon. I think I know this story.
  [M] A town means people. People I can help.
  [E] A town means supplies. Supplies mean I can fix this.

[if confused] WILL (nervous): Ready? I'm headed to Gonzales anyway. I'm Will. Will Carter. It's not far.

→ **C1_CARD**
