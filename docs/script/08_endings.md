# 08 · Endings

Rules: GAME_STATE.md §7. `S2_RESOLVE_ENDING` checks in this order, first match wins:

1. **Stranded**: the escape did not succeed (or you used the compass's last power)
2. **Paradox**: Time Ripples at 70 or more
3. **Protector**: your companion was saved
4. **Observer**: otherwise

Each ending plays: **ending card → what happens → the team and Dr. Vega → your girl's epilogue → recap**.
`[companion]` is Jonah, Tomás or Will. T1 and T2 are the two teammates.

---

## 👁 OBSERVER — "The Witness"
🖼 x01_end_observer → p01_research_site · bodies: T1, T2

**Ending card:** THE WITNESS
**Sub-line:** You saw it all. You changed almost nothing.

NARRATION: Cold stone under your hands. Field lights. The hum of the lab.
T1 (happy): She's back! SHE'S BACK!
VEGA: Got her. She's home. Somebody call her family. Seven months of history in forty minutes.
T2 (happy): Did you bring us a souvenir?
YOU (happy): Rule One. Only memories.
T2 (neutral): And [companion]?
[if final_choice = leave] YOU (worried): Other people pulled them out. I ran for the window. I'll always know that.
[if final_choice = help] YOU (worried): I tried. I couldn't do it. Other people pulled them out.

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: Rowan fills three notebooks before she sleeps. Faces. Hands. Who spoke and who stayed silent.
[if goliad_testimony] NARRATION: On page one she writes a survivor's words from Goliad: *Tell someone that boy let me live.* Now someone knows.
[if not goliad_testimony] NARRATION: She keeps thinking about the quiet at Goliad. Was there a story there she didn't stop to hear?
[if courier_trust ≥ 1] NARRATION: She draws Jonah's shaking hand on the bag strap, so she never forgets him.

### Epilogue · Morgan
🖼 m04_morgan_epilogue
NARRATION: Morgan sits a long while with her hands open in her lap. They are used to carrying someone.
[if montage_choice = wagon or wounded] NARRATION: She thinks of the river road, and the people who got a little farther because she stopped.
[if bexar_choice = escort] NARRATION: She thinks of six dark streets in Béxar, and a boy's hand in his mother's.
[if final_choice = leave] NARRATION: At the end she chose the window. She thinks she might forgive herself.
[if final_choice = help] NARRATION: At the end she went back, and wasn't strong enough. Someone else was. She's learning that still counts.

### Epilogue · Ellis
🖼 e04_ellis_epilogue
NARRATION: Ellis takes the Chrono-Compass apart on the lab bench before anyone can stop her.
[if bexar_choice = misdirect] NARRATION: She remembers a whole patrol running toward a river. It worked. She still wishes she hadn't needed to.
[if S_TRICK ✓] NARRATION: Will Carter guarded her all the way to the scouts. She hopes he tells that story.
[if final_choice = leave] NARRATION: She got through a whole war without a scratch. Her feelings were harder.
[if final_choice = help] NARRATION: She had no plan for that cart. She tried anyway. That part she'd keep.

**Recap line:** *You got home, and you kept the past the way it was. A true witness.*

---

## 🛡 PROTECTOR — "The One Who Stayed a Moment"
🖼 x02_end_protector → p01_research_site · bodies: T1, T2

**Ending card:** THE ONE WHO STAYED A MOMENT
**Sub-line:** You came home. And somebody is safe because you didn't hurry.

NARRATION: For a second, someone is still holding your hand. Then it's T1's.
T2 (worried): The window was down to four seconds! What were you *doing*?
YOU (happy): Helping a friend.
VEGA: History is still in one piece. Whoever it was, the world had room for them. Well done.
NARRATION: Later, T2 finds an old county record and brings it to you without a word.
- [companion = courier] NARRATION: *Jonah Pryor, mail rider. Carried the post for fifty years. Never lost a letter.*
- [companion = tomas] NARRATION: *Tomás Treviño, schoolteacher. He told his students about "the girl who always knew where to go."*
- [companion = will] NARRATION: *William Carter, farmer. Said he owed his life to a stranger, and named a daughter for her.*

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: Rowan was sent to observe. For once, she stepped out from the edge of the crowd.
[if goliad_testimony] NARRATION: She carried home a survivor's words from Goliad, and one safe friend from San Jacinto. Both go in the record.
NARRATION: "A good witness," she writes, "notices when it's time to stop only watching."

### Epilogue · Morgan
🖼 m04_morgan_epilogue
[if final_choice = help] NARRATION: Morgan has a bruise on her shoulder. She's a little proud of it.
- [companion = courier] NARRATION: Jonah carried letters for everyone else. Somebody needed to carry him, just once.
- [companion = tomas] NARRATION: She promised Josefa nothing out loud. She kept the promise anyway.
- [companion = will] NARRATION: Will kept saying he'd think of something. In the end, she was the something.
[if montage_choice = wagon or wounded] NARRATION: A wagon, a river, a friend. Wherever people were stuck, Morgan got them moving.

### Epilogue · Ellis
🖼 e04_ellis_epilogue
[if final_choice = help] NARRATION: Ellis had the whole escape planned to the second. Then she threw the plan away for a person.
[if final_choice = hide] NARRATION: Ellis found a third way: save them *and* go home. It cost power, and somebody saw. She'd still do it.
[if S_TRICK ✓ or bexar_choice = misdirect] NARRATION: She out-thought a patrol and a captain. She couldn't out-think leaving a friend.
NARRATION: "Backup plans," she tells the others, "are for things. Not people."

**Recap line:** *You got home, and you saved [companion] on the way. You helped without breaking history.*

---

## 🌅 STRANDED — "The Window Will Open Again"
🖼 x03_end_stranded → p01_research_site · bodies: T1, T2

**Ending card:** THE WINDOW WILL OPEN AGAIN
**Sub-line:** The window closed. The rescue didn't stop.

NARRATION: The window flickers shut. But the compass still blinks.
[if final_choice = give_device] NARRATION: You chose to help instead of escape. You'd choose it again.
*Where you wait:*
- [family_trust ≥ 1] NARRATION: The Treviños keep their word. You have a door in Texas. Tomás shows you the good hiding places.
- [else, companion_saved] NARRATION: [companion]'s family takes you in without one question.
- [else] NARRATION: A kind family gives you a corner by their fire, and a share of the work.
NARRATION: Every evening you check the compass. Every evening, the small light blinks back.

🖼 p01_research_site · bodies: T1, T2 *(night; a wall covered in notes)*
T1 (determined): Signal found. It's faint, but it's her.
VEGA ✉: This is Dr. Vega. We see your light. Your family knows we're coming for you. Hold on.
T2 (determined): We don't stop. She wouldn't stop for us.
**Card:** Dr. Vega and your team are locking on. *To be continued…*

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: While she waits, Rowan keeps a journal nobody in 1836 can quite explain. It is very detailed.
[if goliad_testimony] NARRATION: The Goliad survivor's words are in it, safe, ready to bring home.

### Epilogue · Morgan
🖼 m04_morgan_epilogue
NARRATION: While she waits, Morgan shows people how to clean water and wrap a cut. Simple things. 1836 things.
[if companion_saved] NARRATION: [companion] tells everyone who'll listen how she earned their trust.

### Epilogue · Ellis
🖼 e04_ellis_epilogue
NARRATION: While she waits, Ellis stacks copper and iron and salty cloth. A bigger battery means a brighter signal.
[if final_choice = give_device] NARRATION: She gave up her ride home in one second flat. She has not once called it a mistake.
NARRATION: "Stranded," she says, "is just a puzzle with a long timer."

**Recap lines:**
- [final_choice = give_device] *You chose to help instead of escape. Your team is coming for you.*
- [otherwise] *You didn't reach the window in time. Your team is locking on. To be continued…*

---

## 🌀 PARADOX — "Not Quite Home"
🖼 x04_end_paradox → p01_research_site · bodies: T1, T2

**Ending card:** NOT QUITE HOME
**Sub-line:** You made it back. But back to where?

NARRATION: Cold stone under your hands. Field lights. The hum of the… Institute?
NARRATION: There's a tower on the skyline you've never seen. The river runs on the wrong side of it.
T1 (happy): She's back! Welcome home to the Temporal Archaeology *Institute*!
YOU (worried): Institute? It's a lab. It's always been a lab.
VEGA: Are you feeling all right? It's been the Institute since 1911.
NARRATION: T1 is wearing your pendant. She says it's always been hers.
[if device_exposed] NARRATION: In the hallway hangs an old painting: a girl holding a blue star. The label says *Texas folk legend, 1836.*
[if knowledge_claim = exposed] NARRATION: On the shelf is a history book you've never heard of: *The Prophet of San Jacinto.*
[if cover_identity = truth] NARRATION: In a glass case, a settler's diary lies open: *Met a girl who said she came from tomorrow.*
YOU (worried): I told them too much. And time noticed.
VEGA: Sit down. Tell us everything, from the beginning. We'll work out what changed. Together.

### Epilogue · Rowan
🖼 r04_rowan_epilogue
NARRATION: Rowan starts a list called *Things That Are Different.* By midnight it is four pages long.
NARRATION: A careful list is where every repair begins.

### Epilogue · Morgan
🖼 m04_morgan_epilogue
NARRATION: Morgan tried to help by telling the future. Some things weren't hers to tell.
[if companion_saved] NARRATION: [companion] is safe. Whatever else changed, that part she'd keep.
NARRATION: "Next time," she says, "I'll help with my hands. Not with what I know."

### Epilogue · Ellis
🖼 e04_ellis_epilogue
NARRATION: Ellis studies the strange new skyline for a long minute. Too many people saw too much of what she knows.
[if final_choice = hide] NARRATION: The compass blazing in the grove. That was probably the last straw.
NARRATION: Then she pulls out a notebook. "Okay," she says. "New idea."

**Recap line:** *You changed too much. Time noticed.*
**Then list every Time Ripples source from this run**, one line each:
*🌀 You told the riders the truth. · 🌀 Someone saw the compass glow. · 🌀 You warned Jonah what would happen. · 🌀 You explained germs thirty years early. · 🌀 You led people with the compass map. · 🌀 You told Captain Reed the future. · 🌀 You used the compass in front of [companion].*

---

## RECAP SCREEN

**Heading:** YOUR JOURNEY
**Layout:** ending card · your girl's emblem · "Why this ending?" (the recap line) · key choices · 1836 science · counts · buttons

**Key choices** (one line each, built from what you did):

| When | Line |
|---|---|
| cover = traveler | You said you were a traveler. |
| cover = confused | You didn't know what to say. Will Carter walked you to town. |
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
| letter = listened | You listened to Jonah's letter home. |
| courier_fate = safe | Jonah rode out of the Alamo with the letter. |
| courier_fate = injured | Jonah got out of the Alamo with you, hurt. |
| courier_fate = lost | Jonah stayed at the Alamo. 🕯 |
| goliad_testimony | You listened to a survivor at Goliad. 🦌 |
| montage = wagon | You freed a wagon on the Runaway Scrape. |
| montage = wounded | You cared for the sick and hurt on the river road. |
| montage = crossing (map) | You led everyone to a safer crossing. 🌀 |
| montage = crossing (Tomás) | You followed Tomás to a ford he knew. |
| montage = leave | You kept walking on the river road. |
| road = shared | You shared your food with Lucy and Isaac. |
| claim = credible | Captain Reed believed you. |
| claim = doubted | Captain Reed didn't believe you. |
| claim = exposed | You told Captain Reed what was going to happen. 🌀 |
| companion picked | You asked [companion] to stay close. |
| final = help | You went back for [companion]. |
| final = leave | You ran for the window. |
| final = hide | You saved [companion], and let them see the device. 🌀 |
| final = give_device | You used the compass's last power to save [companion]. |

**1836 science:** *You helped with science people already knew in 1836:* then one line per puzzle you got right first try, with a ⭐ (not 🌀 answers, not the tutorial puzzle).

**Counts:** Archive **x / 11** · Science Notebook **x / 9** · Endings found **x / 12**

**Closing line:** *History can't be changed. But you can choose how you witness it.*
**Buttons:** Replay from San Jacinto · New run
