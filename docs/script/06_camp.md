# 06 · S1 — Houston's Army

Rules: GAME_STATE.md §5, S1. Order: `entry → CHEM_BATTERY → C5_CLAIM → BIO_BIRDS → S_RECON (only if intel is still false) → S1_COMPANION (only if offered) → S2`.
History anchor: the Texian camp at Buffalo Bayou, April 20, 1836.
*Demo: only `CHEM_BATTERY` plays, straight after the bridge cards.*

### S1_CARD
**Chapter card:** HOUSTON'S ARMY
**Date line:** Camp on Buffalo Bayou · April 20, 1836

### S1_ENTRY
🖼 j01_army_camp · body: c07_will_body · portrait: WILL

WILL (nervous): Halt! Who goes— oh! It's you! It's me, Will!
[if confused] WILL (relieved): You found your way. I wondered about you.
WILL (relieved): I'm a sentry now. I say "halt" to everybody.
NARRATION: Wet tents and nine hundred tired men. Across the prairie: Santa Anna's camp.
NARRATION: This land was home to many nations long before either army came.
📜 Archive: Native Nations of Texas
[if device_exposed] WILL (nervous): Captain's asking about a girl with a glowing watch. I said that's a campfire story. It is, isn't it?

### S1_INTERROGATION *(only if `suspicion ≥ 70`)*
🖼 j01_army_camp · body: c09_reed_body · portrait: REED

REED (suspicious): You. Stop right there. Everywhere this war goes, one odd girl turns up.
REED (stern): I'm Captain Reed. Three men have described you to me. Who are you spying for?
YOU (worried): Nobody! I'm just trying to get home.
REED (doubtful): And where is home?
YOU (neutral): A long way from here.
REED (stern): That's the first true thing you've said. You'll stay where I can see you.

### CHEM_BATTERY
🖼 j01_army_camp · prop card: d12_voltaic_pile · 🧪 flask cue

NARRATION: In a quiet spot, you take out the compass. Its glow is almost gone.
LAB ✉: Power's nearly flat. You need to build a battery.
YOU (worried): In 1836? Out of what?
LAB ✉: Out of whatever's around. Volta did it in 1800. It's allowed.

**▶ SCIENCE `CHEM_BATTERY`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: Copper, wet cloth, iron. Again and again. The glow steadies, blue and bright.
  [Ellis] NARRATION: You add two extra layers and a cleaner wire. Of course you do.
- ✗ *(after second wrong answer, Field Kit ≥ 1)* NARRATION: Nothing. But the copper wire and salt in your kit give it a small charge. Two different metals would have done more.
- ✗ *(after second wrong answer, empty kit)* NARRATION: The compass stays dim. Two different metals in salt water would have done it.
VEGA ✉: We have you. A window opens tomorrow afternoon, in the oak grove.
VEGA ✉: The hard part: it's between two armies.

### C5_CLAIM
🖼 j01_army_camp · body: c09_reed_body · portrait: REED

[if not interrogated] REED (stern): Captain Reed. You're the girl Carter let in.
YOU (neutral): Their camp has a marsh behind it. If they had to run, there's nowhere to go.

**▶ CHOICE `C5_CLAIM`** "You seem to know a lot about their movements." (timeout → `C5_guess`)

- **A · Say you've been watching the roads**
  YOU (neutral): I've been on these roads for weeks. I keep my eyes open.
  - *Credible, Josefa vouches* (`family_trust ≥ 1`)
    JOSEFA (stern): Captain. She helped my family in Béxar. I choose to speak for her.
    REED (impressed): Señora Treviño's word is good here. Tell the scouts what you saw.
  - *Credible, cover story holds* (`cover_identity = traveler` and `suspicion < 70`)
    REED (doubtful): A traveler. You'd have come in by the bayou road, then.
    REED (impressed): Sharp eyes. Tell the scouts what you saw.
  - *Doubted* (otherwise)
    REED (doubtful): Weeks on the road, and nobody here can say where you came from.
    REED (stern): I don't believe you. Stay out from underfoot.
- **B · Admit it's a guess**
  YOU (worried): I'm only guessing, sir. I looked at the water and guessed.
  REED (doubtful): It's not a bad guess. Keep it to yourself.
- **B · Talk your way past the sentry** *(Ellis only · 🦊)*
  REED (stern): Carter! Watch this one until I decide what to do with her.
  → **S_TRICK**
- **X · Ask about their plans**
  YOU (neutral): What will the general do, Captain? Fight, or keep walking?
    [R] Captain, what do *you* think happens tomorrow?
  REED (stern): That's a question for generals. And an odd one for a girl to ask.
- **Y 🌀 · Reveal what you know**
  YOU (determined): Tomorrow afternoon their camp will be resting. The bridge behind them will be gone. It will be over in eighteen minutes.
  REED (suspicious): Eighteen minutes. You say that like you're reading it off a page.
  REED (stern): I don't know what you are. But I'm writing down every word.
  TOAST: 🌀 Time ripples.
- *(timeout · `C5_guess`)* YOU (worried): I… it was only a guess, sir.

### S_TRICK *(Ellis only)*
**▶ QTE `S_TRICK`**
**Prompt:** Pick your moment to ask!
- ✓ YOU (neutral): Will, the scouts could use small eyes in that tall grass. Walk me over. You can watch me the whole way.
  WILL (brave): Watch you the whole way. That's still guarding. All right.
  NARRATION: The scouts are glad of the help. They show you every safe path on their map.
- ✗ WILL (nervous): Captain said watch you *here*. I'd remember if he said scouts. I think.
  WILL (brave): No. You're staying right here.

### BIO_BIRDS
🖼 j02_recon_grass · front: f01_grass · 🌿 leaf cue (u10_icon_biology)

**Date line:** April 21, 1836 · Morning

NARRATION: The oak grove lies between two armies. Sentries hide somewhere in those trees.

**▶ SCIENCE `BIO_BIRDS`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: There. The mockingbirds in that oak just went silent. A flock lifts off the brush. Two hiding places.
  [Rowan, first try] NARRATION: You sketch every bird and every sentry. No need to crawl out there.
- ✗ *(after second wrong answer)* LAB ✉: Birds go quiet when people are near. Remember that. For now, feel your way.

### S_RECON *(only if you don't yet know the safe paths)*
🖼 j02_recon_grass · front: f01_grass

**▶ QTE `S_RECON`**
**Prompt:** Crawl while the sentry looks away. **Freeze** when he turns.
- ✓ NARRATION: You reach the edge of the grove, mark it, and crawl all the way back.
- ✗ SENTRY: ¿Quién vive? Who's there? … Rabbits. Always rabbits.
  NARRATION: He turns back to his fire. You scramble away. The compass bounces along the ground behind you.

### S1_COMPANION *(full game; only if Jonah is alive **and** the Treviños trust you)*
🖼 j01_army_camp · portraits: JONAH, TOMÁS

NARRATION: Noon. Jonah has a dispatch to carry. Tomás has water for his father's company.
JONAH (hopeful): Walk with me as far as the oaks? You're good luck.
TOMÁS (brave): No, with me! You always know where to go.

**▶ CHOICE `S1_COMPANION`** "Who stays close to you?" (timeout → A)

- **A · Jonah** → TOMÁS (happy): Fine. But I'll wave from the wagons!
- **B · Tomás** → JONAH (neutral): Smart. Keep him out of trouble. I'll see you after.

### S1_EXIT
🖼 j01_army_camp

NARRATION: The camp is strangely calm. Seguín's Tejano soldiers tuck cards in their hats, so friends know them.
[if family_trust ≥ 1] JOSEFA (worried): Two of my family are on that field today. One on each side.
YOU (neutral): It's today.

→ **S2_CARD**
