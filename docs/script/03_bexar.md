# 03 · C2 — Road to Béxar

Rules: GAME_STATE.md §5, C2. Order: `entry → C2_FAMILY → C2_STREETS or C2_TRICK → CHEM_INK → exit`.
History anchor: the Battle of Béxar, December 5–9, 1835. *Not in the demo.*

### C2_CARD
**Chapter card:** ROAD TO BÉXAR
**Date line:** San Antonio de Béxar · December 7, 1835

### C2_ENTRY
🖼 b03_night_alley · body: c05_tomas_body

TOMÁS (brave): Psst. You're not a soldier. Come inside, quick, before the patrol comes back!
NARRATION: Cold. Smoke over flat roofs. It was October a minute ago.
LAB ✉: Two months just passed for everyone but you. Don't mention that.
[if gonzales_choice = cannon] TEXIAN VOLUNTEER: Hey, the cannon girl from Gonzales! Keep your head down, friend.

🖼 b02_trevino_home · body: c03_josefa_body · portraits: JOSEFA, TOMÁS
JOSEFA (stern): Tomás! I said stay away from the door. And who is this?
[if gonzales_choice = approach] JOSEFA (neutral): Wait. The soldiers from Gonzales spoke of a girl who talked kindly with their teniente. That was you?
[if gonzales_choice = approach] JOSEFA (grateful): Not many did. Sit. You are welcome here.
[if gonzales_choice = approach] TOAST: Josefa has heard good things about you.
JOSEFA (worried): The Texians fight house by house now.
JOSEFA (worried): My husband Mateo rides with Seguín's Texians. My brother wears the blue coat. This war runs through my kitchen.
TOMÁS (neutral): The Texians are digging through the wall next door. We can hear them.
JOSEFA (stern): My sister's house is safer. But it is six streets away, and I have a son.
  [R] YOU (worried): She hasn't taken her hand off his shoulder. What is she most afraid of?
  [M] YOU (determined): Six streets. I've carried heavier things farther.
  [E] YOU (neutral): Six streets, one patrol, one hour between rounds. That's a puzzle.

### C2_FAMILY
**▶ CHOICE `C2_FAMILY`** "What will you do?" (timeout → X)

- **A · Escort the family**
  YOU (determined): I'll walk you there. All six streets.
    [R] I'll go first and watch every corner.
    [M] Hold my hand, Tomás. Nobody gets left.
    [E] Six streets, one patrol. I've got a plan.
  JOSEFA (grateful): You do not even know us.
  TOAST: Josefa will remember that.
- **B · Warn the Texians a family is inside**
  NARRATION: You knock on the wall, three times, and call through the crack.
  TEXIAN VOICE: A family? In there? Hold your fire, boys! Go around!
  TEXIAN VOICE: How'd you know where we were coming through, girl?
  TOAST: Josefa will remember that.
- **B · Send the patrol the wrong way** *(Ellis only · 🦊)*
  YOU (happy): Give me two minutes. That patrol will be on the wrong side of town.
  TOAST: Josefa will remember that.
  → **C2_TRICK**
- **X · Give supplies and leave**
  YOU (neutral): I can't stay. But take this. Salt, clean cloth, a little food.
  JOSEFA (neutral): It is more than most have offered. Go with God.
  TOAST: Josefa will remember that.
- **Y · Refuse**
  YOU (worried): I'm sorry. If soldiers catch me, I may never get home. I can't risk it.
  JOSEFA (stern): Of course. Nobody can help. Tomás, the door.
  TOAST: Josefa will remember that.

### C2_STREETS
🖼 b03_night_alley · front: f05_wall_edge

- A: NARRATION: Josefa holds Tomás's hand. You go first, corner by corner.
- B / X / Y: NARRATION: Now you have to cross the town alone, corner by corner.

**▶ QTE `C2_STREETS`**
**Prompt:** Pick the dark turns! Follow the arrows.
- ✓ A: NARRATION: Six streets. Not one shout. Josefa's sister pulls all three of you inside.
  ✓ others: NARRATION: You reach the edge of town without a sound.
- ✗ SOLDIER: ¡Alto! Stop! … Only children. Go home, quickly, before my sergeant sees you.
  NARRATION: You run. Your pocket slams against a wall. The compass cracks a little more.
  [A only] NARRATION: Tomás trips in the dark. Josefa catches him and gives you a hard look.
  [A only] TOAST: Josefa will remember that.

### C2_TRICK *(Ellis only)*
🖼 b03_night_alley

**▶ QTE `C2_TRICK`**
**Prompt:** The sergeant asks which way the rebels ran. Pick your moment, and point!
- ✓ NARRATION: The whole patrol clatters off toward the river. Josefa and Tomás walk six quiet streets.
  TOMÁS (happy): You fooled a whole patrol!
  YOU (neutral): I don't like tricking people. Tonight it kept you safe.
- ✗ SERGEANT: The river? We just came from the river. Who are you, girl?
  NARRATION: You back away fast. The family slips out while he's busy glaring at you.

### CHEM_INK
🖼 b03_night_alley · prop card: d15_invisible_ink · 🧪 flask cue

NARRATION: At a checkpoint you overhear it: tonight they search the homes of Seguín's men.
WATER BOY: I carry notes for a coin. But they read everything, señorita.

**▶ SCIENCE `CHEM_INK`** (text in GAME_STATE.md §5c)

- ✓ NARRATION: The soldier turns the blank page over twice, shrugs, and waves the boy through.
  NARRATION: Josefa warms the paper on the hearth stones. Brown words appear. She hides Mateo's letters.
  JOSEFA (grateful): They are searching for strangers too. Inside, quickly. You hide with us tonight.
  TOAST: Josefa will remember that.
  [Ellis, first try] NARRATION: You even wrote a boring shopping list on top in real ink. The soldier yawned.
- ✗ *(after second wrong answer)* NARRATION: The soldier reads your note, laughs, and keeps it.
  WATER SELLER: My mother hid letters with lemon juice. Dry, it shows nothing. Warm it, and it turns brown.
  *(Small print: at home, an adult warms the paper with an iron. Never a flame.)*

### C2_EXIT
🖼 b01_bexar_street

**Date line:** December 9, 1835

NARRATION: A white flag goes up over the plaza. The Mexican general asks for terms. Within days his army marches south.

[if family_trust ≥ 1] 🖼 b02_trevino_home
[if family_trust ≥ 1] JOSEFA (grateful): Wherever you are from, you have a door in Texas now. Ours.
[if family_trust ≥ 1] TOMÁS (happy): And I'll show you the good hiding places!
[if family_trust ≥ 1] TOAST: 🏠 The Treviños will shelter you.
[if family_trust ≤ 0] NARRATION: You pass the Treviño house on your way out. The shutters are closed. Nobody waves.
[if family_trust ≥ 1] TOMÁS (neutral): Mamá says the soldiers will come back. Do you think so?
[if family_trust ≥ 1] YOU (worried): I think your mamá is very smart.
📜 Archive: The Battle of Béxar

NARRATION: The compass sparks again. Winter deepens.
VEGA ✉: Next stop is a hard one. I'm sorry.
YOU (worried): Why are you sorry?

→ **CONTENT_NOTE_C3**
