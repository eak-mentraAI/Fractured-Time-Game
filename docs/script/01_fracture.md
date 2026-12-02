# 01 · P0 — The Fracture

Rules: GAME_STATE.md §5, P0. If the tutorial was skipped, start at `P0_FALL`.

### P0_FALL
🖼 p02_vortex · prop card: d02_compass_cracked

NARRATION: Light. Wind. The sound of a thousand pages turning at once.
NARRATION: Then cold ground, wet leaves, and birdsong.

### P0_WAKE
🖼 p03_woods_riders · front: f04_brush · portrait: YOU

**Card:** Somewhere in Texas · Late September 1835

YOU (worried): Ow. Okay. I'm okay.
  [R] Oak trees. Morning light. No city sounds at all.
  [M] Nothing broken. Arms, legs, head. Good.
  [E] Well. That was not ten minutes of calm watching.
NARRATION: The Chrono-Compass lies in the grass. Its glass is cracked. Its glow flickers.
YOU (worried): No, no, no. Don't be broken.
LAB ✉: …an you hear… cell is cracked… stay hid…
NARRATION: The message breaks up. Then you hear hoofbeats.

### P0_RIDERS
🖼 p03_woods_riders

NARRATION: Three riders come through the trees. Farmers, by the look of them, with long rifles.
RIDER: You there! Girl! Where did you come from?
NARRATION: The compass is still glowing in your hand. You hide it behind your back.

**▶ CHOICE `P0_COVER`** "Where did you come from?"

- **A · "I'm traveling from Louisiana."**
  YOU (neutral): Louisiana, sir. I got separated from my family on the road.
  RIDER: Louisiana! Long walk. Well, you've picked a poor week for it.
- **B · "I… don't understand."**
  YOU (worried): I… I don't know. I don't understand what happened.
  RIDER: Hit your head, did you? Poor thing looks lost as a calf.
- **X · "Run!"**
  NARRATION: You bolt for the brush.
  RIDER: Hey! Come back! We mean no harm!
- **Y · "Tell the truth."**
  YOU (determined): I'm from the future. Almost two hundred years from now.
  NARRATION: The riders stare. One of them laughs. One of them doesn't.
  RIDER: …Girl's had too much sun.
  TOAST: 🌀 Time ripples. Someone will remember what you said.
  **First-time card:** *Time Ripples grow when people in the past learn about the future. Too many ripples, and home won't be the home you left.*

### P0_NEWS
*(skipped if X · Run)*
RIDER: We're riding to Gonzales. Soldiers are coming for the town's cannon.
RIDER: Follow this trail east and you'll reach town by noon. Stay off the river road.
NARRATION: They ride on. Then the compass sparks, bright as a lantern.

### P0_GLOW
🖼 p04_brush_hide · front: f04_brush

NARRATION: More riders on the trail. If they see that glow, there will be questions you can't answer.
**▶ QTE `P0_HIDE`**
**Prompt:** Hide! Follow the arrows to duck into the brush and cover the light.

- ✓ NARRATION: You fold both hands over the compass and hold your breath. The riders pass.
  YOU (neutral): Okay. Nobody saw. Nobody saw.
- ✗ NARRATION: Blue light spills through your fingers. A rider turns in his saddle and stares.
  RIDER 2: What in the world was that?
  NARRATION: He rides on, but he looks back twice.
  TOAST: 🌀 Someone saw the device.

### P0_LAB
🖼 p04_brush_hide · prop card: d02_compass_cracked

LAB ✉: Got you! Signal's weak. Are you hurt?
YOU (neutral): I'm fine. The compass isn't.
LAB ✉: The power cell cracked. We can't open a window home until you recharge it.
LAB ✉: And it's stuck. It keeps grabbing onto big moments in history. It will pull you forward.
YOU (worried): Pull me forward? To when?
LAB ✉: We don't know yet. Stay hidden. Remember Rule One. We're working on it.
YOU (determined): Then I'd better see where I am.
  [R] Gonzales. A cannon. I think I know this story.
  [M] A town means people. People means I can help someone.
  [E] A town means supplies. Supplies means I can fix this.

→ **C1_CARD**
