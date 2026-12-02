# 00 · Title, Character Select, Tutorial, Demo Cold Open

Rules: GAME_STATE.md §5 "Tutorial" and "Demo".

## TITLE
🖼 s01_title · logo lettered in the open sky on the left

**Logo:** TEXAS: FRACTURED TIME
**Tagline:** *Witness history. Stay hidden. Find your way home.*

**Menu:** New Journey · Continue · Field Notes · Settings
**Toggles:** Timers: **Normal** / **Relaxed (off)** · Classroom mode: **On** / **Off**
**Progress:** Endings found: x / 12
**Controller prompt:** Press any button to connect your controller.
**Offline badge:** ✔ Ready to play offline

**New Journey asks:** Full story (about 25 minutes) · Short demo (about 13 minutes)

---

## SELECT
🖼 s02_select_bg · three panels: r01_rowan_select, m01_morgan_select, e01_ellis_select

**Heading:** Who steps through?
**Sub-heading:** Three scientists. One trip. The other two guide you from the lab.

### Rowan
- **Name line:** ROWAN · The Observer 🦌
- **Age / job:** 13 · Sample analyst
- **About:** Rowan notices what everyone else misses. She listens first and asks good questions.
- **Science:** Analytical chemist. Before each puzzle, she rules out one wrong answer.
- **Edge:** More time to hide and sneak.
- **Quote:** "Wait. Look at that again."

### Morgan
- **Name line:** MORGAN · The Protector 🐴
- **Age / job:** 14 · Field medic and safety officer
- **About:** Morgan walks straight toward trouble if someone needs help. She makes people feel safe.
- **Science:** Medical chemist. Clean water and first aid are her thing.
- **Edge:** More time on pushing, lifting and holding on.
- **Quote:** "I've got you. Let's go."

### Ellis
- **Name line:** ELLIS · The Strategist 🦊
- **Age / job:** 13 · Device engineer
- **About:** Ellis always has a plan, and a backup plan. She can think her way out of almost anything.
- **Science:** Reaction chemist and inventor. Her second try at a puzzle counts like a first.
- **Edge:** One second chance when a sneak, trick or escape goes wrong.
- **Quote:** "Okay. New idea."

### CONFIRM
**Prompt:** Travel as **[name]**?
**Buttons:** A · Yes, that's me — B · Go back

---

## TUTORIAL · The Temporal Archaeology Lab

*Skippable after the first time: "Skip training? A · Skip — B · Play it again".*

### TUT_INTRO
🖼 p01_research_site · bodies: T1 left, T2 right · portrait: YOU

**Card:** San Antonio, Texas · Tonight · The Temporal Archaeology Lab

VEGA: Evening, team. Dr. Vega here. I'm running tonight's launch. Your job is to watch and learn.
T1 (happy): Ten minutes in 1835, then straight home!
T2 (neutral): You watch. You take samples. You touch nothing.
YOU (determined): Watch. Sample. Touch nothing.
  [R] I'll remember everything I see.
  [M] In and out. Nobody hurt.
  [E] Easy. What could possibly go wrong?

### TUT_CONTROLS
🖼 p01_research_site

T1 (neutral): Walk to the sample table. Use the stick.
**Prompt:** Move with the **left stick** or **D-pad**.
T2 (neutral): People in 1835 will ask who you are. You'll have a few seconds. Try it. What's our mission called?

**▶ practice choice** (timer shown, no effects; timeout → hidden "hesitate")
- **A** Project Witness → T2 (happy): Right. We witness. We don't change things.
- **B** Project Sandwich → T2 (happy): I wish. Project *Witness*.
- *(timeout)* → T1 (neutral): You hesitated. That's okay. When time runs out, your girl just hesitates.

**Tip card:** The bar is your time. If it runs out, you hesitate. Hesitating never hurts anyone.

T1 (neutral): Last one. The compass needs a steady hand. Follow the arrows.
**▶ practice QTE:** arrow sequence, 3 inputs, cannot fail.
✓ T2 (happy): Nice. You're ready.

### CHEM_INDICATOR
🖼 p01_research_site · prop card: d13_indicator_jars · 🧪 flask cue (u09_icon_flask)

T1 (neutral): One of these jars got mislabeled. See the glowing flask?
**Tip card:** A glowing flask means science can help. Press **X** to open it. Press **Y** for a hint.

**▶ SCIENCE `CHEM_INDICATOR`** (text in GAME_STATE.md §5c)

### TUT_FIELD_RULE
🖼 p01_research_site · prop card: d01_compass_whole

VEGA: Good. Now the rule that matters most. Field Rule Number One.
T1 (determined): "Only use science people already knew in 1836."
VEGA: Anything newer could change history. Open the compass. See the swirl? Those are Time Ripples.
**Tip card:** 🌀 Time Ripples grow when people in the past learn about the future. Too many, and home changes. Choices that cause ripples are marked 🌀.
**Card line:** *Keeping the future secret isn't lying. It protects people's right to make their own choices.*
T2 (happy): Bring us back a souvenir.
YOU (happy): Rule One. Only memories.

→ **P0_INTRO**

---

## DEMO_COLD_OPEN *(demo only, about 45 seconds, no puzzle)*
🖼 p01_research_site · bodies: T1, T2

**Card:** San Antonio, Texas · Tonight · The Temporal Archaeology Lab

VEGA: Dr. Vega here. Launch in one minute. Ten minutes in 1835, then home.
T1 (determined): Field Rule One: only use science people already knew in 1836.
T2 (neutral): Tell nobody about the future. That makes 🌀 Time Ripples. Too many, and home changes.
YOU (happy): Watch. Sample. Touch nothing. Got it.

→ **P0_INTRO**
