# 03 · C2 — Road to Béxar

Rules: GAME_STATE.md §5, C2. History anchor: the Battle of Béxar, December 5–9, 1835. *Not in the demo.*

### C2_CARD
**Chapter card:** ROAD TO BÉXAR
**Date line:** San Antonio de Béxar · December 7, 1835

### C2_ARRIVE
🖼 b01_bexar_street · portrait: YOU

NARRATION: Cold. Bare trees. Stone and adobe houses with flat roofs, and smoke over all of them.
YOU (worried): It was October a minute ago.
LAB ✉: Two months just went by for everyone but you. Try not to mention that.
NARRATION: The Texian army has been camped outside this town since autumn. Two days ago, they came in.
NARRATION: Now the fight goes house by house. The Mexican army holds the plazas. Families hold their breath.

[if gonzales_choice = cannon] TEXIAN VOLUNTEER: Hey, I know you! The cannon girl from Gonzales! Keep your head down, friend.
[if gonzales_choice = cannon] TOAST: 👁 A friendly face. They trust you a little more.

### C2_TOMAS
🖼 b03_night_alley · body: c05_tomas_body

NARRATION: A straw hat pokes around a corner. Under it, a boy of about eleven.
TOMÁS (brave): Psst. You're not a soldier. Are you lost?
YOU (neutral): A little. Is it safe here?
TOMÁS (scared): No. Come inside. Quick, before the patrol comes back.

### C2_HOME
🖼 b02_trevino_home · body: c03_josefa_body · portraits: JOSEFA, TOMÁS

JOSEFA (stern): Tomás! I said stay away from the door. … And who is this?
[if gonzales_choice = approach] JOSEFA (neutral): Wait. I know you. Gonzales, by the river. You spoke to the teniente like he was a person.
[if gonzales_choice = approach] JOSEFA (grateful): Not many did. Sit. You are welcome here.
[if gonzales_choice = approach] TOAST: Josefa remembers you.
YOU (neutral): I'm just passing through. Why haven't you left?
JOSEFA (worried): Left to where? My husband Mateo rides with Captain Seguín, with the Texians.
JOSEFA (worried): My brother wears the blue coat, with the army. This war runs right through my kitchen.
TOMÁS (neutral): The Texians are digging through the house next door. Wall by wall. We can hear them.
JOSEFA (stern): And the patrol walks our street every hour. My sister's house is behind the church. It is safer there.
JOSEFA (neutral): But it is six streets away. And I have a son.
  [R] YOU (worried): She keeps one hand on his shoulder. She hasn't let go since I walked in.
  [M] YOU (determined): Six streets. I've carried heavier things farther.
  [E] YOU (neutral): Six streets, one patrol, one hour between rounds. That's a puzzle. I like puzzles.

**▶ CHOICE `C2_FAMILY`** "What will you do?"

- **A · Escort the family**
  YOU (determined): I'll walk you there. All six streets.
  JOSEFA (grateful): You do not even know us.
  YOU (neutral): I know enough.
  TOAST: Josefa will remember that.
- **B · Warn the soldiers**
  YOU (determined): The fighters next door don't know anyone's in here. I'll tell them.
  NARRATION: You knock on the wall, three times, and call through the crack.
  TEXIAN VOICE: A family? In there? … Hold your fire, boys! Go around! Go around!
  TEXIAN VOICE: How'd you know where we were coming through, girl?
  TOAST: Josefa will remember that. 👁 So will the Texians.
- **B · Send the patrol the wrong way** *(Ellis only · 🦊)*
  YOU (happy): Give me two minutes and that patrol will be on the wrong side of town.
  TOMÁS (happy): How?
  YOU (neutral): By telling them exactly what they hope to hear.
  → **QTE `C2_TRICK`**
- **X · Give supplies and leave** *(needs Field Kit ≥ 1)*
  YOU (neutral): I can't stay. But take this. Salt, clean cloth, a little food.
  JOSEFA (neutral): Thank you. It is more than most have offered. Go with God.
  TOAST: 🎒 Field Kit −1 · Josefa will remember that.
- **Y · Refuse**
  YOU (worried): I'm sorry. I can't get mixed up in this.
  JOSEFA (stern): No. Of course not. Nobody can. Tomás, the door.
  TOAST: Josefa will remember that.

### C2_STREETS_QTE
🖼 b03_night_alley · front: f05_wall_edge

*Lead-in line by choice:*
- A: NARRATION: Josefa holds Tomás's hand. You go first. Lantern light swings at the far corner.
- B / X / Y: NARRATION: Now you have to cross the town alone. The patrol's lantern swings at the far corner.

**▶ QTE `C2_STREETS`**
**Prompt:** Move in the dark. **Freeze** when the lantern swings your way.
- ✓ A: NARRATION: Six streets. Not one shout. Josefa's sister pulls all three of you through the door.
  ✓ others: NARRATION: You reach the edge of town without a sound.
- ✗ SOLDIER: ¡Alto! Who goes there?
  NARRATION: You run. Your pocket slams against a wall. The compass cracks a little more.
  [A only] NARRATION: Tomás trips in the dark. Josefa catches him, but the look she gives you is not a happy one.
  TOAST: 👁 People are watching you. 🔋 The device is damaged.
  [A only] TOAST: Josefa will remember that.

**▶ QTE `C2_TRICK`** *(Ellis only)*
**Prompt:** The sergeant asks which way the rebels ran. Pick your moment, and point!
- ✓ YOU (neutral): That way, señor! Dozens of them! Toward the river!
  NARRATION: The whole patrol clatters off toward the river. Josefa and Tomás walk six quiet streets.
  TOMÁS (happy): You are the best liar I have ever met.
  YOU (happy): I prefer "strategist."
- ✗ SERGEANT: The river? We just came from the river. … Who are you, girl?
  NARRATION: You talk fast and back away faster. The family slips out while he's busy glaring at you.
  TOAST: 👁 People are watching you.

### C2_INK
🖼 b03_night_alley · prop card: d15_invisible_ink · 🧪 flask cue

NARRATION: From the alley you saw something useful: the soldiers have left the north road unguarded.
NARRATION: Josefa needs to know. A water-carrier boy will take her a note. But the checkpoint reads every note.

**▶ SCIENCE `CHEM_INK`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: The checkpoint soldier turns the page over twice, shrugs, and waves the boy through.
  NARRATION: That night, by a candle, brown words bloom on the paper: *North road is open.*
  TOAST: Josefa will remember that.
  [Ellis] NARRATION: You even wrote a boring shopping list on top in real ink. The soldier read it and yawned.
  [Ellis] TOAST: 🦊 👁 Nobody suspects a thing.
- ✗ *(after second wrong answer)* NARRATION: The soldier reads your note out loud, and laughs, and keeps it.
  NARRATION: Next time: lemon juice. It dries invisible and turns brown when the paper is warmed.
  TOAST: 👁 People are watching you.

### C2_END
🖼 b01_bexar_street

**Date line:** December 9, 1835

NARRATION: A white flag goes up over the plaza. The Mexican army agrees to leave Béxar and march south.
NARRATION: The Texians cheer. Many of them pack up and go home. They think the war is over.
YOU (worried): It isn't. It's barely begun.

[if family_trust ≥ 1] 🖼 b02_trevino_home
[if family_trust ≥ 1] JOSEFA (grateful): Listen to me. Wherever you are from, you have a door in Texas now. Ours.
[if family_trust ≥ 1] TOMÁS (happy): And I'll show you the good hiding places!
[if family_trust ≥ 1] TOAST: 🏠 The Treviños will shelter you.
[if family_trust ≤ 0] NARRATION: On your way out of town you pass the Treviño house. The shutters are closed. Nobody waves.

TOAST: 📜 Archive: The Battle of Béxar

### C2_SKIP
NARRATION: The compass sparks again. Winter deepens around you like someone turning a dial.
LAB ✉: Here it comes. Next stop is a big one. We're sorry.
YOU (worried): Why are you sorry?

→ **C3_CARD**
