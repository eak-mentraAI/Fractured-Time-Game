# 08 · Endings

Rules: GAME_STATE.md §7. Checked in this order, first match wins:

1. **Stranded**: extraction did not succeed
2. **Paradox**: Time Ripples at 70 or more
3. **Protector**: your companion was saved
4. **Observer**: otherwise

Each ending plays: **ending card → what happens → the team → your girl's epilogue → recap**.
`[companion]` is Jonah, Tomás or Will. T1 and T2 are the two teammates (see README).

---

## 👁 OBSERVER — "The Witness"
🖼 x01_end_observer → p01_research_site · bodies: T1, T2

**Ending card:** THE WITNESS
**Sub-line:** You saw it all. You changed almost nothing.

NARRATION: Cold stone under your hands. Field lights. The hum of the lab.
T1 (happy): She's back! SHE'S BACK!
T2 (happy): Six months of history in forty minutes of lab time. You look terrible. It's wonderful.
NARRATION: The skyline of San Antonio glows in the distance. Every tower is where it should be.
T1 (neutral): History's exactly where you left it. We checked. Twice.
YOU (neutral): I watched. I remembered. I think that was the job.
T2 (neutral): And [companion]?
[if final_choice = leave] YOU (worried): Other people pulled them out. I ran for the window. I'll always know that.
[if final_choice = help] YOU (worried): I tried. I couldn't move the cart. Other people pulled them out.

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: Rowan fills three notebooks before she sleeps. Faces. Hands. Who spoke and who stayed silent.
[if goliad_testimony] NARRATION: On the first page she writes the words of a boy in the reeds at Goliad. *Tell someone that soldier let me live.* Now someone knows.
[else] NARRATION: She keeps thinking about the quiet at Goliad. There was a story there she didn't stop to hear.
[if courier_trust ≥ 1] NARRATION: And she draws Jonah's shaking hand on the bag strap, so she never forgets what brave looks like.

### Epilogue · Morgan
🖼 m04_morgan_epilogue
NARRATION: Morgan sits a long while with her hands open in her lap. They are used to carrying someone.
[if montage_choice = wagon or wounded] NARRATION: She thinks of the river road, and the people who got a little farther because she stopped.
[if bexar_choice = escort] NARRATION: She thinks of six dark streets in Béxar, and a boy's hand in his mother's.
[if final_choice = leave] NARRATION: At the last moment she chose the window. She isn't sure yet whether she forgives herself. She thinks she might.
[if final_choice = help] NARRATION: At the last moment she went back, and wasn't strong enough. Someone else was. She's learning that still counts.

### Epilogue · Ellis
🖼 e04_ellis_epilogue
NARRATION: Ellis takes the Chrono-Compass apart on the lab bench before anyone can stop her.
[if bexar_choice = misdirect] NARRATION: She grins, remembering a whole patrol running toward a river for no reason at all.
[if recovery used] NARRATION: "Okay. New idea." It worked. It usually does.
NARRATION: She slipped through a whole war without leaving a mark. The one thing she couldn't outsmart was how it felt.

**Recap line:** *You got home, and you kept the past the way it was. A true witness.*

---

## 🛡 PROTECTOR — "The One Who Stayed a Moment"
🖼 x02_end_protector → p01_research_site · bodies: T1, T2

**Ending card:** THE ONE WHO STAYED A MOMENT
**Sub-line:** You came home. And somebody is alive because you didn't hurry.

NARRATION: Cold stone under your hands. Field lights. The hum of the lab.
T1 (happy): She's back! SHE'S BACK!
T2 (worried): You cut that close. The window was down to four seconds. What were you *doing*?
YOU (happy): Helping a friend.
T1 (neutral): History's still in one piece. Whoever it was, the world had room for them.
NARRATION: Later, T2 finds something in an old county record and brings it to you without a word.
- [companion = courier] NARRATION: *Jonah Pryor, mail rider, 1820–1894. Carried the post for fifty years. Never lost a letter.*
- [companion = tomas] NARRATION: *Tomás Treviño, schoolteacher, Béxar County. Remembered for telling his students about "the girl who always knew where to go."*
- [companion = will] NARRATION: *William Carter, farmer and father of nine. Said he owed his life to a stranger and named a daughter for her.*

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: Rowan was sent to observe. For once, she stepped out from the edge of the crowd.
[if goliad_testimony] NARRATION: She carried home a survivor's words from Goliad, and one saved life from San Jacinto. Both go in the record.
NARRATION: "A good witness," she writes, "notices when it's time to stop only watching."

### Epilogue · Morgan
🖼 m04_morgan_epilogue
NARRATION: Morgan has a bruise on her shoulder the exact shape of a cart rail. She's a little proud of it.
- [companion = courier] NARRATION: Jonah carried letters for everyone else. Somebody needed to carry him, just once.
- [companion = tomas] NARRATION: She promised Josefa nothing out loud. She kept the promise anyway.
- [companion = will] NARRATION: Will kept saying he'd think of something. In the end, she was the something.
[if montage_choice = wagon or wounded] NARRATION: A wagon, a river, a cart. Wherever people were stuck, Morgan got them moving.

### Epilogue · Ellis
🖼 e04_ellis_epilogue
NARRATION: Ellis had the whole escape planned to the second. Then she threw the plan away for a person.
[if S_TRICK succeeded or bexar_choice = misdirect] NARRATION: She tricked a patrol, a sentry and a war. She couldn't trick herself into leaving a friend.
NARRATION: "Backup plans," she tells the others, "are for things. Not people."

**Recap line:** *You got home, and you saved [companion] on the way. You helped without breaking history.*

---

## 🌅 STRANDED — "A New Old Life"
🖼 x03_end_stranded

**Ending card:** A NEW OLD LIFE
**Sub-line:** The window closed. The story didn't.

*Opening line by cause:*
- [final_choice = give_device] NARRATION: The compass never glowed again. You knew it wouldn't. You'd do it again.
- [device power was 0] NARRATION: The compass never woke. No window ever opened in the oaks.
- [otherwise] NARRATION: You missed the window by the width of your own fingertips.

NARRATION: Summer comes to a country that is three months old. People are building again.
*Where you live:*
- [family_trust ≥ 1] NARRATION: The Treviños keep their word. You have a door in Texas. Tomás shows you all the good hiding places.
- [else, companion_saved] NARRATION: [companion]'s family takes you in without one question. You saved their own. That's all they need to know.
- [else] NARRATION: A family from the river road gives you a corner of their cabin and a share of the work.
NARRATION: You know a great deal about clean water and clean bandages. Out here, that makes you worth your weight in gold.
NARRATION: And every evening you check the old brass compass. Just in case.

🖼 p01_research_site · bodies: T1, T2 · *(night; a wall covered in notes)*
NARRATION: Two hundred years away, a lab light is still on.
T1 (determined): Attempt two hundred and twelve. Again.
T2 (determined): Again. We don't stop. She wouldn't stop for us.

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: Rowan keeps a journal that nobody in 1836 can quite explain. It is very, very detailed.
[if goliad_testimony] NARRATION: The Goliad survivor's words are in it. One day a historian will find them and wonder who wrote them down.
NARRATION: If she can't carry the record home, she'll leave it where the future can find it.

### Epilogue · Morgan
🖼 m04_morgan_epilogue
NARRATION: By autumn, people ride half a day to ask "the young doctor" about a fever or a bad well.
[if companion_saved] NARRATION: [companion] tells everyone who'll listen exactly how she earned that name.
NARRATION: Morgan was trained to keep a team safe. Now she has a whole county.

### Epilogue · Ellis
🖼 e04_ellis_epilogue
NARRATION: Ellis has copper, iron, salt, and all the time in the world. She is building a bigger battery.
[if final_choice = give_device] NARRATION: She gave away her only way home in one second flat. She has not once called it a mistake.
NARRATION: "Stranded," she says, "is just a puzzle with a long timer."

**Recap lines (pick by cause):**
- *You gave your device away to save [companion]. That was your choice, and it was a brave one.*
- *Your device ran out of power, so the window home never opened.*
- *You didn't reach the window in time. Your friends in the lab are still trying.*

---

## 🌀 PARADOX — "Not Quite Home"
🖼 x04_end_paradox → p01_research_site · bodies: T1, T2

**Ending card:** NOT QUITE HOME
**Sub-line:** You made it back. But back to where?

NARRATION: Cold stone under your hands. Field lights. The hum of the lab. You're home!
NARRATION: Then you look at the skyline. There's a tower you've never seen. The river runs on the wrong side of it.
T1 (happy): She's back! Welcome home to the Temporal Archaeology *Institute*!
YOU (worried): Institute? It's a lab. It's always been a lab.
T2 (neutral): …Are you feeling all right? It's been the Institute since 1911.
NARRATION: T1 is wearing your pendant. She says it's always been hers.
[if device_exposed] NARRATION: In the hallway hangs an old painting: a girl holding a blue star. The label says *Texas folk legend, 1836.*
[if knowledge_claim = exposed] NARRATION: On the shelf is a history book you've never heard of: *The Prophet of San Jacinto.*
[if cover_identity = truth] NARRATION: In a glass case sits a settler's diary, open to one line: *Met a girl who said she came from tomorrow.*
YOU (worried): I told them too much. I showed them too much. And time noticed.
T2 (neutral): You keep staring at us. Did something happen back there?
YOU (neutral): …I'll tell you everything. I think I have to start from the beginning.

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: Rowan starts a list titled *Things That Are Different.* By midnight it is four pages long.
NARRATION: She notices everything. That used to feel like a gift. Tonight it feels like counting cracks.
NARRATION: But a careful list is where every repair begins.

### Epilogue · Morgan
🖼 m04_morgan_epilogue
NARRATION: Morgan tried to protect people with the truth. The truth turned out to be the dangerous part.
[if companion_saved] NARRATION: [companion] lived. She holds on to that. Whatever else changed, that part she'd keep.
NARRATION: "Next time," she says, "I'll help with my hands. Not with what I know."

### Epilogue · Ellis
🖼 e04_ellis_epilogue
NARRATION: Ellis was always the clever one. This time she was too clever, too loudly, in front of too many people.
NARRATION: She studies the strange new skyline for a long minute. Then she pulls out a notebook.
NARRATION: "Okay," she says. "New idea."

**Recap line:** *You got home, but you shared too much about the future. Time noticed. Home isn't quite the home you left.*

---

## RECAP SCREEN

**Heading:** YOUR JOURNEY
**Layout:** ending card · your girl's emblem · "Why this ending?" line · key choices · counts · buttons

**"Why this ending?"** uses the recap line above.

**Key choices** (one line each, built from what you did):

| When | Line |
|---|---|
| cover = louisiana | You said you came from Louisiana. |
| cover = confused | You said you didn't understand what had happened. |
| cover = fled | You ran from the riders. |
| cover = truth | You told the riders the truth. 🌀 |
| gonzales = cannon | You helped move the Gonzales cannon. |
| gonzales = supplies | You carried supplies at Gonzales. |
| gonzales = observe | You watched Gonzales from the shadows. |
| gonzales = approach | You crossed the river to hear the other side. |
| bexar = escort | You walked the Treviños through Béxar. |
| bexar = warn | You warned the fighters that a family was inside. |
| bexar = misdirect | You sent a whole patrol the wrong way. 🦊 |
| bexar = supplies | You shared your supplies with the Treviños. |
| bexar = refuse | You walked away from the Treviños. |
| courier_fate = safe | Jonah rode out of the Alamo with the letter. |
| courier_fate = injured | Jonah got out of the Alamo, hurt, covering your escape. |
| courier_fate = lost | Jonah stayed at the Alamo. 🕯 |
| montage = wagon | You freed a wagon on the Runaway Scrape. |
| montage = wounded | You cared for the sick and hurt on the river road. |
| montage = crossing | You led everyone to a safer crossing. 🌀 |
| montage = leave | You kept walking on the river road. |
| claim = credible | Captain Reed believed you. |
| claim = doubted | Captain Reed didn't believe you. |
| claim = exposed | You told Captain Reed what was going to happen. 🌀 |
| final = help | You went back for [companion]. |
| final = leave | You ran for the window. |
| final = hide | You saved [companion], and let them see the device. 🌀 |
| final = give_device | You gave [companion] your only way home. |

**Counts:** Archive **x / 9** · Science Notebook **x / 9** · Time Ripples: **Calm / Rippling / Breaking**

**Closing line:** *History can't be changed. But you can choose how you witness it.*
**Buttons:** Play again as someone else · Read your Field Notes · Title screen
