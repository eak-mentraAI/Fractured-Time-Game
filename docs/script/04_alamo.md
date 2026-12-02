# 04 · C3 — The Alamo

Rules: GAME_STATE.md §5, C3. History anchor: the siege of the Alamo, February 23 – March 6, 1836.
This is the emotional center of the game. The player **never sees the final assault**.

### C3_CARD
**Chapter card:** THE ALAMO
**Date line:** San Antonio de Béxar · February 23, 1836

### C3_ARRIVE
🖼 a01_alamo_outside · portrait: YOU

NARRATION: Winter. Months have passed for everyone but you.
NARRATION: A church bell is ringing, fast and wild. People run past you with bundles and children.
TOWNSPERSON: The army is here! Santa Anna's whole army! Weeks before anyone thought!
NARRATION: The crowd carries you through a gate in a long adobe wall. The gate shuts behind you.
YOU (worried): Wait. This is the Alamo. I'm *inside* the Alamo.
LAB ✉: We know. You have about ten days. You must be out before March 6. Promise us.
YOU (determined): I promise.

### C3_COURTYARD
🖼 a02_alamo_courtyard

NARRATION: An old mission with a roofless church. Fewer than two hundred defenders for all these walls.
NARRATION: Across the river, a red flag rises over the town church. It means the army will accept no surrender.
NARRATION: A tall young officer answers with a single cannon shot. Then he sits down to write letters asking for help.

### C3_JONAH
🖼 a02_alamo_courtyard · body: c01_jonah_body · portrait: JONAH

[if gonzales_choice = cannon]
JONAH (hopeful): It's you! The cannon girl! You haven't changed a bit since October. Not even your boots.
YOU (happy): Jonah Pryor. Still carrying messages?
JONAH (neutral): Still carrying messages.
TOAST: Jonah remembers you.

[else]
NARRATION: A boy of about sixteen sits against the wall, holding a leather bag of letters like it might run away.
JONAH (neutral): You're new. I'm Jonah. Jonah Pryor. I ride messages out for the colonel.
YOU (neutral): Out? Through *that*?
JONAH (neutral): At night. Fast. Don't tell my mother.

[if suspicion ≥ 50] JONAH (scared): Say. Folks talk about a strange girl who turns up wherever there's trouble. That wouldn't be you?
[if suspicion ≥ 50] TOAST: Jonah is wary of you.

### C3_SIEGE
🖼 a02_alamo_courtyard · front: f03_smoke

**Date line:** March 1, 1836 · Day eight

NARRATION: Eight days of cannon fire. The walls shake. Nobody sleeps much.
NARRATION: Last night thirty-two men from Gonzales slipped in through the dark to help. Nobody else has come.
JONAH (sad): Thirty-two. I carried the colonel's letter to every town I could reach. And thirty-two came.
JONAH (neutral): He wants one more rider tonight. One more letter. He asked me.
JONAH (scared): But if I ride out now, with everyone I know staying, what does that make me?
  [R] NARRATION: His hand is shaking on the bag strap. He hasn't noticed. You have.
  [M] NARRATION: He's sixteen. Somebody should have sent him home weeks ago.
  [E] NARRATION: He wants someone to give him a reason. Any reason. You could give him a dozen.

**▶ CHOICE `C3_COURIER`** "Warn the courier?"

- **A · Tell him to leave**
  YOU (determined): It makes you the one who got the letter out. Go, Jonah. Tonight.
  JONAH (neutral): You sound awful sure.
  YOU (neutral): Somebody has to carry their words. That's you.
  TOAST: Jonah will remember that.
- **A · Notice his fear** *(Rowan only · 🦌)*
  YOU (neutral): Your hand's shaking. That's not a coward's hand. That's someone who knows what matters.
  JONAH (sad): …I'm so scared I can't think.
  YOU (neutral): Good. Scared people ride fast. The letter needs you more than this wall does.
  JONAH (hopeful): Nobody's said it like that before. All right. I'll ride.
  TOAST: 🦌 Jonah trusts you.
- **B · Warn him of the outcome**
  YOU (worried): Jonah. Listen. This fort is going to fall. Soon. No more help is coming.
  JONAH (scared): How can you know that? *Nobody* can know that.
  YOU (worried): I just do. Please. Take the letter and go.
  JONAH (scared): …The way you said it. Like you'd already seen it. All right. I'll go.
  TOAST: 🌀 Time ripples. 👁 People are watching you.
- **X · Say nothing**
  NARRATION: Rule One. Witness. Don't change things. You say nothing.
  JONAH (neutral): Yeah. That's what I figured. I'll tell the colonel to send someone else.
  NARRATION: He straightens his hat and tries to look taller.
- **Y · Offer to carry a message together**
  YOU (determined): Then don't ride alone. I'm leaving too. We'll take the letter out together.
  JONAH (hopeful): Together? You'd do that?
  YOU (neutral): Two sets of eyes. Half the fear each.
  TOAST: Jonah will remember that.

### C3_WOUNDS
🖼 a02_alamo_courtyard · prop card: d16_boiling_cloths · 🧪 flask cue

NARRATION: In a side room, the fort's surgeon is running out of everything.
SURGEON: You. Girl. Can you tear cloth? I've men to bandage and nothing clean to do it with.

**▶ SCIENCE `CHEM_WOUNDS`** (text in GAME_STATE.md §5c)

- ✓ (A) SURGEON: Boil them first? Hm. My grandmother swore by it. Fetch the pot.
  TOAST: 👁 They trust you a little more.
  [Morgan] JONAH (hopeful): You know doctoring too? Is there anything you can't do?
  [Morgan] TOAST: 🐴 Jonah trusts you.
- 🌀 (B) SURGEON: Tiny living things? Too small to see? … Who taught you such a notion?
  NARRATION: He boils the cloths anyway. But he writes something in his notebook, and looks at you strangely.
  TOAST: 🌀 Time ripples. That idea is thirty years early.
  *(the ✓ effects also apply)*
- ✗ *(after second wrong answer)* SURGEON: Gunpowder in a wound? I've seen that done. I've never seen it help.
  NARRATION: Boiling the cloths is what works. Very hot water makes dirty things clean.
  TOAST: 👁 People are watching you.

### C3_JONAH_RIDES *(only if `courier_plan = leave_alone`)*
🖼 a03_alamo_escape · body: c01_jonah_body

**Date line:** March 3, 1836 · Dusk

NARRATION: Jonah checks his saddle twice. The letter is inside his shirt, over his heart.
JONAH (neutral): If you get out of here, look for me on the road east.
YOU (neutral): I will.
JONAH (hopeful): And… thank you. For giving me a reason.
NARRATION: A side gate opens. One rider goes out into the dark, low and fast. No shots follow him.
YOU (happy): Go, Jonah. Go.

### C3_SOUND
🖼 a03_alamo_escape · ⚙️ lever cue

**Date line:** March 3, 1836 · Night

LAB ✉: Tonight. It has to be tonight. There's a gap in the north wall.
NARRATION: Out in the dark, cannons flash. A moment later, each one booms.
[if courier_plan = leave_together] JONAH (scared): How do we know when to run?
[if courier_plan = stay] NARRATION: Jonah is on the wall with the others. He lifts one hand to you. You lift yours back.

**▶ SCIENCE `PHYS_SOUND`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: Flash… one, two, three, four, five… boom. A mile off. The near guns are quiet. *Now.*
  NARRATION: Knowing the pattern, you can skip the riskiest stretch of open ground.
  [Ellis] NARRATION: You time it so well that nobody on either side sees you go.
  [Ellis] TOAST: 🦊 👁 Nobody suspects a thing.
- ✗ *(after second wrong answer)* NARRATION: The trick is to count from the flash to the boom. More seconds means farther away.
  NARRATION: You'll have to go the long way.

### C3_ESCAPE_QTE
🖼 a03_alamo_escape · front: f05_wall_edge

**▶ QTE `C3_ESCAPE`** (3 stages; 2 if `PHYS_SOUND` ✓)
**Prompts:** ① Over the rubble! ② Across the ditch! ③ Into the tall grass!

- ✓ NARRATION: Stone. Mud. Grass. Then nothing but dark prairie and your own heartbeat.
  [leave_together] JONAH (hopeful): We're out. We're OUT. I've still got the letter!
- ✗ NARRATION: A cannonball hits the wall behind you. Stones rain down. You fall, and the compass takes the worst of it.
  TOAST: 🔋 The device is badly damaged. 👁 Someone saw you run.
  [leave_together] NARRATION: Jonah shoves you clear and goes down hard on the rocks. His leg won't hold him.
  [leave_together] JONAH (scared): Go on. I can ride. I just can't walk. Help me to the horse.
  [leave_together] NARRATION: You get him into the saddle. He takes the letter, and the pain, and rides.

### C3_DAWN
🖼 a04_alamo_dawn

**Date line:** March 6, 1836 · Sunrise

NARRATION: The compass sparks, just once. Three days fall away. You are on a hill, far off, at dawn.
NARRATION: Smoke rises where the Alamo stands. The guns have stopped. It is very, very quiet.
NARRATION: The fort fell before sunrise. Almost every defender died. The women and children inside were spared.
NARRATION: So was a man named Joe, who had been enslaved by the fort's commander. They carried the news east.
  [R] YOU (worried): I knew. I've always known how this ends. Knowing doesn't make it smaller.
  [M] YOU (worried): I couldn't carry them all out. I couldn't carry any of them out.
  [E] YOU (worried): There was no clever way around this one. There just wasn't.

[if courier_fate = safe] NARRATION: Somewhere east of here, a boy in a tan hat is riding hard with a letter over his heart.
[if courier_fate = injured] NARRATION: Somewhere east of here, a boy in a tan hat is riding hard, hurt, with a letter over his heart.
[if courier_fate = lost] NARRATION: Jonah Pryor stayed. He was sixteen. He wanted so badly to be brave, and he was.
[if courier_fate = lost] TOAST: 🕯 A page has been added to your journal.

TOAST: 📜 Archive: The Alamo

→ **M_CARD** (full) · **DEMO_BRIDGE** (demo, see 09_journal_and_ui.md)
