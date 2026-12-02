# 04 · C3 — The Alamo

Rules: GAME_STATE.md §5, C3. Order: `content note → entry → C3_LETTER → C3_COURIER → CHEM_WOUNDS → PHYS_SOUND → C3_ESCAPE → exit`.
History anchor: the siege of the Alamo, February 23 – March 6, 1836.
The emotional center of the game. The player **never sees the final assault**.

### CONTENT_NOTE_C3 *(content note; shown when content notes are on)*
**Card:** *This part of history includes war and loss. Nothing graphic is shown.*
**Buttons:** A · Continue — B · Skip the hardest part
*Skipping hides only the lines marked `[hard]` below. Choices, puzzles and records all stay.*

### C3_CARD
**Chapter card:** THE ALAMO
**Date line:** San Antonio de Béxar · February 23, 1836

### C3_ENTRY
🖼 a01_alamo_outside → a02_alamo_courtyard · portrait: YOU

NARRATION: A church bell rings, fast and wild. People run past you with bundles and children.
TOWNSPERSON: The army is here! Santa Anna's army! Weeks before anyone thought!
NARRATION: The crowd carries you through a gate in a long adobe wall. It shuts behind you.
YOU (worried): Wait. This is the Alamo. I'm *inside* the Alamo.
VEGA ✉: We know. You have about ten days. You must be out before March 6. Promise me.
YOU (determined): I promise.
NARRATION: Fewer than two hundred defenders for all these walls. Tejano men from Béxar stand on them too. Their families shelter in the church.
[full only] NARRATION: Across the river a red flag rises. It means the army will accept no surrender.

🖼 a02_alamo_courtyard · body: c01_jonah_body · portrait: JONAH
[if gonzales_choice = cannon] JONAH (hopeful): It's you! The cannon girl! You haven't changed a bit since October. Not even your boots.
[if gonzales_choice = cannon] TOAST: Jonah remembers you.
[if gonzales_choice ≠ cannon] JONAH (neutral): You're new. I'm Jonah Pryor. I ride messages out for the colonel. At night. Fast. Don't tell my mother.
[if suspicion ≥ 50] JONAH (scared): Folks talk about a strange girl who turns up wherever there's trouble. That wouldn't be you?
[if suspicion ≥ 50] TOAST: Jonah is wary of you.

### C3_LETTER
🖼 a02_alamo_courtyard · prop card: d09_letter · portrait: JONAH

NARRATION: That evening, Jonah sits against the wall with a pencil stub and a scrap of paper.
JONAH (neutral): "Dear Ma. The food is fine." … The food is not fine.
JONAH (sad): I tell her I'm brave. Somebody ought to check if that's true.

**▶ CHOICE `C3_LETTER`** "Jonah is writing a letter to his mother." (timeout → `C3_LETTER_nod`)

- **A · Listen while he reads it**
  NARRATION: He reads you all of it. It's short. It ends, "Save me some peach pie."
  JONAH (hopeful): Will you remember it? In case it doesn't get there?
  YOU (neutral): Every word.
  TOAST: Jonah will remember that.
- **B · Tell him you're busy**
  YOU (worried): Not now, Jonah. I have to find a way out of here.
  JONAH (sad): Sure. Everybody's busy.
  TOAST: Jonah will remember that.
- *(timeout · `C3_LETTER_nod`)* NARRATION: You nod. He folds the letter into his hat.

### C3_COURIER
🖼 a02_alamo_courtyard · front: f03_smoke

**Date line:** March 1, 1836 · Day eight

NARRATION: Eight days of cannon fire. Last night, thirty-two men from Gonzales slipped in to help. Nobody else has come.
[full only] JONAH (sad): I carried the colonel's letter to every town I could reach. Thirty-two came.
JONAH (scared): He wants one more rider tonight. He asked me. But if I leave, and everyone I know stays, what does that make me?
  [R] NARRATION: His hand is shaking on the bag strap. He hasn't noticed. You have.
  [M] NARRATION: He's sixteen. Somebody should have sent him home weeks ago.
  [E] NARRATION: He wants someone to give him a reason. You could give him a dozen.

**▶ CHOICE `C3_COURIER`** "Warn the courier?" (timeout → `C3_hesitate`)

- **A · Tell him to leave**
  YOU (determined): It makes you the one who got the letter out. Go, Jonah. Tonight.
  - [courier_trust ≥ 0] JONAH (neutral): Somebody has to carry their words. All right. I'll ride.
    TOAST: Jonah will remember that.
  - [courier_trust ≤ −1] JONAH (scared): On your say-so? I hardly know what you are. I won't go alone.
    YOU (neutral): Then we go together.
    NARRATION: He won't go alone. You'll have to get him out yourself.
- **A · Notice his fear** *(Rowan only · 🦌)*
  YOU (neutral): Your hand's shaking. Do you know what that tells me? You understand what matters.
  JONAH (sad): I'm so scared I can't think.
  YOU (neutral): Scared people ride fast. The letter needs you more than this wall does.
  JONAH (hopeful): Nobody's said it like that before. I'll ride.
  TOAST: 🦌 Jonah trusts you.
- **B 🌀 · Warn him what will happen here**
  YOU (worried): Jonah. This fort is going to fall. Soon. No more help is coming.
  JONAH (scared): How can you know that? … The way you said it. Like you'd already seen it. I'll go.
  TOAST: 🌀 Time ripples. Jonah will remember that.
- **X · Say nothing. Let him stay and fight.**
  NARRATION: You want to say a hundred things. Rule One says none of them.
  JONAH (neutral): Yeah. That's what I figured. I'll tell the colonel to send someone else.
- **Y · Offer to carry a message together**
  YOU (determined): Then don't ride alone. I'm leaving too. We'll take it out together.
  JONAH (hopeful): Together? Half the fear each.
  TOAST: Jonah will remember that.
- *(timeout · `C3_hesitate`)* NARRATION: You hesitate. Jonah reads it in your face. He decides to ride out with the dispatch anyway.

### CHEM_WOUNDS
🖼 a02_alamo_courtyard · prop card: d16_boiling_cloths · 🧪 flask cue

DOCTOR: You. Girl. Can you tear cloth? I've hurt men to bandage and nothing clean to do it with.

**▶ SCIENCE `CHEM_WOUNDS`** (text in GAME_STATE.md §5c)

- ✓ (A) DOCTOR: Boiling water first? My grandmother swore by it. Fetch the pot.
- 🌀 (B) DOCTOR: Tiny creatures getting into a cut and causing the rot? Who taught you such a notion?
  NARRATION: He boils the cloths anyway. He writes something down and looks at you strangely.
  TOAST: 🌀 Time ripples. That idea is about thirty years early.
- ✓ or 🌀, [Morgan first try, or B] and [Jonah has not agreed to ride alone]
  JONAH (hopeful): You know doctoring too? Is there anything you can't do?
  TOAST: Jonah will remember that.
- ✗ *(after second wrong answer)* DOCTOR: Powder in a cut? I've seen it done. Never seen it help. Hot water is what cleans.

### C3_RIDE *(only if `courier_plan = leave_alone`)*
🖼 a03_alamo_escape · body: c01_jonah_body

**Date line:** March 3, 1836 · Dusk

JONAH (neutral): If you get out, look for me with the army.
NARRATION: A side gate opens. One rider goes out low and fast. No shots follow him.
YOU (happy): Go, Jonah. Go.

### PHYS_SOUND
🖼 a03_alamo_escape · ⚙️ lever cue (u11_icon_physics)

**Date line:** March 3, 1836 · Night

VEGA ✉: Tonight. There's a gap in the north wall.
NARRATION: Out in the dark, cannons flash. A moment later, each one booms.
[if courier_plan = leave_together] JONAH (scared): How do we know when to run?
[if courier_plan = stay] NARRATION: Jonah is on the wall with the others. He lifts one hand. You lift yours back.

**▶ SCIENCE `PHYS_SOUND`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: Flash… one, two, three, four, five… boom. A mile off. The near guns are quiet. *Now.*
  [Ellis, first try] NARRATION: You time it so well that nobody on either side sees you go.
- ✗ *(after second wrong answer)* LAB ✉: Count from the flash to the boom next time. For now, take the long way.

### C3_ESCAPE
🖼 a03_alamo_escape · front: f05_wall_edge

**▶ QTE `C3_ESCAPE`** (3 stages; 2 if `PHYS_SOUND` ✓)
**Prompts:** ① Over the rubble! ② Across the ditch! ③ Into the tall grass!

- ✓ NARRATION: Stone. Mud. Grass. Then dark prairie and your own heartbeat.
  [leave_together] JONAH (hopeful): We're out. We're OUT. I've still got the letter!
- ✗ NARRATION: A cannonball hits the wall behind you. Stones rain down. The compass takes the worst of it.
  [leave_together] NARRATION: Jonah pushes you clear and lands hard. He's hurt, but he can ride. You help him onto the horse.

### C3_EXIT
🖼 a04_alamo_dawn

**Date line:** March 6, 1836 · Sunrise

NARRATION: The compass sparks once. Three days fall away. You are on a far hill at dawn.
NARRATION: Smoke rises where the Alamo stands. The guns have stopped. It is very quiet.
[if skipped] NARRATION: The siege is over. The Alamo has fallen.
[hard] NARRATION: The fort fell before sunrise. Almost every defender died. The women and children inside were spared.
[hard] NARRATION: So was Joe, who had been enslaved by the fort's commander. Susanna Dickinson and Joe carried the news east to Gonzales.
  [R] YOU (worried): I've always known how this ends. Knowing doesn't make it smaller.
  [M] YOU (worried): I couldn't carry them out. Not one.
  [E] YOU (worried): There was no clever way around this one.

[if courier_fate = safe] NARRATION: Somewhere east, a boy in a tan hat is riding hard with a letter over his heart.
[if courier_fate = injured] NARRATION: Somewhere east, a boy in a tan hat is riding, hurt, with a letter over his heart.
[if courier_fate = lost] NARRATION: Jonah Pryor stayed with his friends. He was sixteen. We remember him.
[if courier_fate = lost] 🕯 A page has been added to your journal.
📜 Archive: The Alamo

→ **M1_DECLARATION** (full) · **BRIDGE_CARDS** (demo, see 09)
