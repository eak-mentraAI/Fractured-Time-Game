# 00 · Title, Character Select, Tutorial

## TITLE
🖼 s01_title · logo lettered in the open sky on the left

**Logo:** TEXAS: FRACTURED TIME
**Tagline:** *Witness history. Stay hidden. Find your way home.*

**Menu:** New Journey · Continue · Field Notes · Settings
**Controller prompt:** Press any button to connect your controller.
**Offline badge:** ✔ Ready to play offline

---

## SELECT
🖼 s02_select_bg · three panels: r01_rowan_select, m01_morgan_select, e01_ellis_select

**Heading:** Who steps through?
**Sub-heading:** Three scientists. One trip. The other two guide you from the lab.

### Rowan
- **Name line:** ROWAN · The Observer 🦌
- **Age / job:** 13 · Sample analyst
- **About:** Rowan notices what everyone else misses. She listens first and speaks second.
- **Science:** Analytical chemist. She can run a test to rule out one wrong answer.
- **Edge:** More time to hide and sneak.
- **Quote:** "Wait. Look at that again."

### Morgan
- **Name line:** MORGAN · The Protector 🐴
- **Age / job:** 14 · Field medic and safety officer
- **About:** Morgan walks straight toward trouble if someone needs help. She makes people feel safe.
- **Science:** Medical chemist. Clean water and safe medicine are her thing.
- **Edge:** More time on pushing, lifting and holding on.
- **Quote:** "I've got you. Let's go."

### Ellis
- **Name line:** ELLIS · The Strategist 🦊
- **Age / job:** 13 · Device engineer
- **About:** Ellis always has a plan, and a backup plan. She can talk her way out of almost anything.
- **Science:** Reaction chemist and inventor. If it sparks or fizzes, she built it.
- **Edge:** One second chance when a sneak, trick or escape goes wrong.
- **Quote:** "Okay. New idea."

### CONFIRM
**Prompt:** Travel as **[name]**?
**Buttons:** A · Yes, that's me — B · Go back
**After yes:** *[name] steps forward. [T1] and [T2] head for the control desk.*

---

## TUTORIAL · The Temporal Archaeology Lab
🖼 p01_research_site · bodies: T1 left, T2 right · portrait: YOU

*Skippable after the first time: "Skip training? A · Skip — B · Play it again".*

### TUT_INTRO
**Card:** San Antonio, Texas · Tonight · The Temporal Archaeology Lab

NARRATION: Field lights hum over the old mission stones. Tonight is the first real test of Project Witness.
T1 (happy): Systems check! Ten minutes in 1835, then straight home.
T2 (neutral): You watch, you take samples, you touch nothing. Easy.
YOU (determined): Ten minutes. Watch. Sample. Touch nothing.
  [R] Ten minutes. I'll remember everything I see.
  [M] Ten minutes. In and out, nobody hurt.
  [E] Ten minutes. What could possibly go wrong?

### TUT_MOVE
T1 (neutral): First, walk to the sample table. Use the stick.
**Prompt:** Move with the **left stick** or **D-pad**.
✓ T1 (happy): Perfect. You can walk. Science is saved.

### TUT_CHOICE
T2 (neutral): Quick question before you go. People in 1835 will ask who you are.
T2 (neutral): You'll have a few seconds to answer. Try it. What's the mission called?

**▶ practice choice** (timer shown, no effects)
- **A** Project Witness → T2 (happy): Right. We witness. We don't change things.
- **B** Project Sandwich → T2 (happy): I wish. Project *Witness*.
- **X** I forgot → T1 (neutral): Project Witness. Don't forget that in 1835.
- **Y** *(say nothing)* → T1 (neutral): If you run out of time, the game picks for you. So pick!

**Tip card:** The bar is your time. When it runs out, the story chooses for you.

### TUT_SCIENCE
T1 (neutral): One of these jars got mislabeled. See the glowing flask?
**Tip card:** A glowing 🧪 flask means science can help. Press **X** to open it.

**▶ SCIENCE `CHEM_INDICATOR`** (text in GAME_STATE.md §5c)

After, any result:
T2 (happy): That's Field Rule Number One, by the way.
T1 (determined): "Only use science people already knew in 1836."
T2 (neutral): Anything newer could change history. And then we'd all be in trouble.
**Tip card:** Every science moment adds a page to your Science Notebook.

### TUT_QTE
T1 (neutral): Last thing. The compass needs a steady hand to start. Follow the arrows.
**▶ practice QTE:** directional sequence, 3 inputs, cannot fail (repeats until done).
**Prompt:** Press the arrows as they light up!
✓ T2 (happy): Nice. You're ready.

### TUT_DEVICE
🖼 prop card: d01_compass_whole
T2 (neutral): This is the Chrono-Compass. Press **Y** any time to check it.
T1 (neutral): It shows your power, your supplies, and how much you've changed the past.
T2 (worried): Keep that last one low. Please.

### TUT_LAUNCH
🖼 p01_research_site → p02_vortex
T1 (determined): Power cell at one hundred percent. Opening the window in three…
T2 (neutral): Two…
YOU (happy): One.
NARRATION: The compass glows blue. Then it glows *too* blue.
T2 (worried): That's not right. The cell is overloading—
T1 (worried): Shut it down! SHUT IT—
NARRATION: The glass cracks. The world tears like paper.

→ **P0_FALL** (see 01_fracture.md)
