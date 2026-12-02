# 06 · S1 — Houston's Army

Rules: GAME_STATE.md §5, S1. History anchor: the Texian camp at Buffalo Bayou, April 19–20, 1836.
*Demo: only `S1_BATTERY` plays, straight after the bridge cards.*

### S1_CARD
**Chapter card:** HOUSTON'S ARMY
**Date line:** Camp on Buffalo Bayou · April 20, 1836

### S1_ARRIVE
🖼 j01_army_camp · portrait: YOU

NARRATION: Live oaks hung with moss. Wet tents. About nine hundred tired, muddy, angry men.
NARRATION: They have been walking backward across Texas for six weeks. Tonight they have stopped.
NARRATION: Far across the camp, a very tall man in a worn coat studies a map. People go quiet when he passes.
NARRATION: Less than a mile away, across an open prairie, is the camp of General Santa Anna.

### S1_INTERROGATION *(only if `suspicion ≥ 70`)*
🖼 j01_army_camp · body: c09_reed_body · portrait: REED

REED (suspicious): You. Stop right there.
REED (suspicious): Gonzales. Béxar. The Alamo. The river road. Everywhere this war goes, one odd girl turns up.
REED (stern): I'm Captain Reed. I've had three separate men describe you to me. So. Who are you spying for?
YOU (worried): Nobody! I'm just trying to get home.
REED (doubtful): Home. And where is home, exactly?
YOU (neutral): …A long way from here.
REED (stern): That's the first true thing you've said. You'll stay where I can see you.

### S1_WILL
🖼 j01_army_camp · body: c07_will_body · portrait: WILL

NARRATION: A skinny sentry in a too-big gray coat blocks the path. His rifle is taller than he is.
WILL (nervous): Halt! Who goes— oh. You're a girl.
WILL (neutral): I'm Will Carter. I'm seventeen. I'm supposed to say "halt" to everybody.
YOU (neutral): You said it very well.
WILL (relieved): Did I? I was at Gonzales when this all started. Seems like a hundred years ago.
[if device_exposed] WILL (nervous): Captain's been asking about a girl with a glowing watch. I told him that's a campfire story. It is, isn't it?

[if courier_fate ∈ {safe, injured}] 🖼 portrait: JONAH
[if courier_fate = safe] JONAH (hopeful): Told you I'd find you! I'm riding dispatches for the general's staff now.
[if courier_fate = injured] JONAH (neutral): Don't look at the leg. It works well enough on a horse. I'm still riding dispatches.

### S1_BATTERY
🖼 j01_army_camp · prop card: d12_voltaic_pile · 🧪 flask cue

NARRATION: You find a quiet spot behind a supply wagon and take out the compass. The glow is almost gone.
LAB ✉: Power's nearly flat. We can't lock on to you like this. You need to build a battery.
YOU (worried): In 1836? Out of what?
LAB ✉: Out of whatever's in your pockets. Volta did it in 1800. It's allowed.

**▶ SCIENCE `CHEM_BATTERY`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: Copper, wet cloth, iron. Copper, wet cloth, iron. You touch the wire to the compass.
  NARRATION: The glow shivers. Then it steadies, blue and bright.
  TOAST: 🔋 Device Power restored!
  [Ellis] NARRATION: You add two extra layers and a cleaner wire. Of course you do. You built the original.
  [Ellis] TOAST: 🦊 🔋 Extra power!
- ✗ *(after second wrong answer, Field Kit ≥ 1)*
  NARRATION: Nothing. But you still have salt and cloth in your kit.
  **Prompt:** Use 1 Field Kit to try again? **A · Yes** — **B · No**
  *(Yes: Field Kit −1, one more try. If correct, the ✓ lines play.)*
- ✗ *(no kit, or the retry also fails)*
  NARRATION: The compass stays dim. Two different metals and salt water would have done it.
  LAB ✉: It's okay. We'll work with what you've got.

LAB ✉ [if device_integrity > 0]: We have you! A Return Window will open tomorrow, late afternoon, in the oak grove by the bayou.
LAB ✉ [if device_integrity > 0]: Bad news. That grove is right between the two armies.
LAB ✉ [if device_integrity = 0]: We can't see you at all. We're not giving up. Don't you give up either.

### S1_REED
🖼 j01_army_camp · body: c09_reed_body · portrait: REED

NARRATION: You're studying the prairie when a shadow falls over you.
[if not interrogated] REED (stern): Captain Reed. You're the girl young Carter let into my camp.
YOU (neutral): Their camp has a marsh behind it and water on two sides. If they had to run, there's nowhere to go.
REED (suspicious): You seem to know a lot about their movements.

**▶ CHOICE `C5_CLAIM`** "You seem to know a lot about their movements."

- **A · Claim local knowledge**
  YOU (neutral): I've been traveling these roads for weeks. I keep my eyes open.
  - *Credible, Josefa vouches* (`family_trust ≥ 1`)
    🖼 portrait: JOSEFA
    JOSEFA (stern): Captain. My husband rides with Seguín. I know this girl. She got my son out of Béxar.
    JOSEFA (grateful): If she says she has seen something, she has seen it.
    REED (impressed): Señora Treviño's word is good in this camp. All right, girl. Tell the scouts what you saw.
    TOAST: 👁 They trust you. 🗺 You learned the scouts' safe paths.
  - *Credible, cover story holds* (`cover_identity = louisiana` and `suspicion < 70`)
    REED (doubtful): Louisiana, wasn't it? You came in on the east road, then. You'd have passed right by the bayou.
    REED (impressed): Fair enough. Sharp eyes. Tell the scouts what you saw.
    TOAST: 👁 They trust you. 🗺 You learned the scouts' safe paths.
  - *Doubted* (otherwise)
    REED (doubtful): Weeks on the road. And nobody in this camp can say where you came from.
    REED (stern): I don't believe you. Stay out from underfoot.
    TOAST: 👁 People are watching you.
- **B · Admit it's a guess**
  YOU (worried): I'm only guessing, sir. I looked at the water and guessed.
  REED (doubtful): A guess. Hm. It's not a bad one. Keep it to yourself.
  TOAST: 👁 People are watching you.
- **B · Talk your way past the sentry** *(Ellis only · 🦊)*
  REED (stern): Carter! Watch this one until I decide what to do with her.
  NARRATION: Reed stalks off. That leaves you, Will, and about thirty seconds to change his mind.
  → **QTE `S_TRICK`**
- **X · Ask about their plans**
  YOU (neutral): What's the general going to do, Captain? Fight, or keep walking?
  REED (stern): That's a question for generals, not for strays. And it's an odd one for a girl to ask.
- **Y · Reveal what you know**
  YOU (determined): Tomorrow afternoon, their camp will be resting. The bridge behind them will be gone. It will be over in eighteen minutes.
  REED (suspicious): …Eighteen minutes. You say that like you're reading it off a page.
  REED (stern): I don't know what you are. But I'm writing down every word.
  TOAST: 🌀 Time ripples. 👁 Everyone is watching you. 🗺 You know the safe paths.

**▶ QTE `S_TRICK`** *(Ellis only)*
**Prompt:** Pick your moment, and talk fast!
- ✓ YOU (neutral): Will. The scouts need someone small to check the tall grass. The captain said so. Didn't you hear?
  WILL (nervous): He did? … He did. Right. Go on, then. Scouts are by the big oak.
  NARRATION: The scouts are happy to have you. They show you every safe path on their map.
  TOAST: 🦊 👁 They trust you. 🗺 You learned the scouts' safe paths.
- ✗ WILL (nervous): The captain said nothing like that. I'd remember. I *think* I'd remember.
  WILL (brave): No. You're staying right here.
  TOAST: 👁 People are watching you.

### S1_BIRDS
🖼 j02_recon_grass · front: f01_grass · 🌿 leaf cue

**Date line:** April 21, 1836 · Morning

NARRATION: To reach the oak grove you have to cross the prairie between two armies. You need to know the way first.
NARRATION: Somewhere in those trees, sentries are hiding. You can't see a single one.

**▶ SCIENCE `BIO_BIRDS`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: There. The mockingbirds in that oak just went silent. And there. A whole flock lifting off the brush.
  NARRATION: Two hiding places. Now you know where *not* to walk.
  [Rowan] NARRATION: You sketch every bird, every gap, every sentry. Even if you're spotted, you'll have your map.
  [Rowan] TOAST: 🦌 🗺 You know the safe paths.
- ✗ *(after second wrong answer)* NARRATION: Birds would have told you. They go quiet and fly when people are near. You'll have to feel your way.

### S1_RECON_QTE
🖼 j02_recon_grass · front: f01_grass

**▶ QTE `S_RECON`**
**Prompt:** Crawl while the sentry looks away. **Freeze** when he turns.
- ✓ NARRATION: You reach the edge of the oak grove, mark it in your mind, and crawl all the way back.
  TOAST: 🗺 You know the safe paths.
- ✗ SENTRY: ¿Quién vive? Who's there?
  NARRATION: You scramble back through the grass. The compass bounces along the ground behind you on its chain.
  TOAST: 👁 People are watching you. 🔋 The device is damaged.

### S1_END
🖼 j01_army_camp

NARRATION: Noon. The camp is strangely calm. Men clean rifles and don't talk.
NARRATION: The Tejano soldiers of Captain Seguín tuck playing cards into their hatbands, so nobody mistakes them for the enemy.
YOU (neutral): It's today. In a few hours, everything changes. And I'm the only one here who knows.

→ **S2_CARD**
