# 🎨 Texas: Fractured Time — Art Guide

This guide has everything you need to make the game's art with an AI image tool. The goal is to match the look we already have: a **cinematic storybook**, not just a watercolor painting.

---

> 🚀 **Shortcut:** every picture's prompt is already put together for you in **[ART_PROMPTS.md](ART_PROMPTS.md)**. Just copy, paste and go. Use this guide to understand the style and to fix pictures that come out wrong.

## 🧭 How to use this guide (4 steps)

1. **Pick a picture** from the **Art Checklist** (Part 8). Start with the ⭐ **MVP** list.
2. **Upload the reference picture(s)** if your AI tool allows it (Part 0). For people, this matters more than anything you type.
3. **Build your prompt** by copying these blocks, in this order:
   1. 🎬 **Style Spine** (Part 1). Always first. (The ready-made prompts in ART_PROMPTS.md put a short note about the reference picture before it; that's fine.)
   2. 👧 **Character block(s)** (Parts 2–3), if people are in the picture.
   3. 🏞️ **Scene Builder** (Part 5), with the blanks filled in.
   4. 🖼️ **Format block** (Part 6).
   5. 🚫 **Avoid list** (Part 1). Paste it at the end, or into the "negative prompt" box.
4. **Save it.** Put all your tries in `art/drafts/`. Save the best one using the file name in the checklist, in the folder shown, and tick the box ✅. (More help: [`art/README.md`](art/README.md).)

> ✏️ **Only change words inside `[square brackets]`.** Everything else keeps the art consistent, so leave it alone.

### Contents
0. 🔒 Locked References (the approved art)
1. 🎬 Style Spine (always paste first)
2. 👧 Main Characters: Rowan, Morgan, Ellis
3. 🧑‍🤝‍🧑 Supporting Characters & Props
4. 🎥 Making It Cinematic (composition rules)
5. 🏞️ Scene Builder
6. 🖼️ Format Blocks
7. 📜 History Cheat-Sheet
8. ✅ Art Checklist (⭐ MVP 56 + optional 38)
9. 🛠️ Fixing Problems

---

## 0. 🔒 Locked References

These pictures are **approved and final**. Every new picture of Rowan, Morgan or Ellis must look like the same girl as in her reference.

| File | What it locks |
|---|---|
| `art/reference/ref_rowan.png` | Rowan's face, hair, outfit, the deer composition and her 3 expressions |
| `art/reference/ref_morgan.png` | Morgan's face, hair, outfit, the horse composition and her 3 expressions |
| `art/reference/ref_ellis.png` | Ellis's face, hair, outfit, the fox composition and her 3 expressions |
| `art/reference/ref_character_select_board.png` | The whole character select screen: layout and mood |
| `art/reference/ref_style_storyboard.png` | **Style only**: lighting, camera framing, scene drama. ⚠️ Ignore the man in it; he isn't our hero. |

**The three rules of references**
1. 🖼️ **Always upload the girl's reference** when she's in the picture. If two girls are in it, upload both.
2. 🏆 **The reference beats the words.** If the picture matches the words but not the reference, it's wrong. Make it again.
3. 🔁 **Never make a new picture from a new picture.** Always go back to the locked reference, or small changes add up and she slowly turns into someone else.

> 💡 If your tool doesn't take reference images, paste the character block word-for-word, make 4 versions, and keep the one closest to the reference.

---

## 1. 🎬 Style Spine

### Style Spine: paste this first, every time
```
Cinematic storybook illustration for a historical adventure game set in 1830s Texas, like a frame from a hand-painted animated film. Confident ink linework with visible pencil sketch lines underneath, rich watercolor and gouache washes with soft bleeding edges, painted on warm textured cream paper. Expressive characters whose faces and body language show what they feel without words. Environmental storytelling: small details like footprints, scattered belongings, weather and smoke hint at what just happened. Carefully composed like a film shot: one clear focal point, framing elements in the foreground, depth through layers of atmosphere. Dramatic but natural lighting: golden sunlight, long shadows, glowing lanterns, cool indigo shade. Earthy palette of dusty ochre, sienna brown, indigo, smoke gray, sage green, cream and small accents of muted vermilion. Historically grounded, emotional and human.
```

### 🚫 Avoid list: paste at the end (or into the "negative prompt" box)
```
Do not include: photorealism, photographs, 3D render, CGI, video-game screenshot, anime, chibi, cartoon mascots, flat vector art, glossy or plastic look, neon colors, lens flare, airbrushed digital look, stiff posed characters staring at the camera, empty generic backgrounds, modern objects, text, letters, words, captions, logos, signatures, watermarks, frames or borders, suggestive poses, revealing or form-fitting clothing, romance, blood, gore, visible injuries.
```

> 💡 **Why no words in pictures?** AI tools spell badly. We add all titles, names and labels in the game itself.

### 🎨 Color cheat-sheet
| Color | Use it for |
|---|---|
| Dusty ochre | Sunlight, dry grass, adobe walls |
| Sienna brown | Leather, wood, horses |
| Indigo blue | Shadows, night, the time-travel glow |
| Smoke gray | Stone, smoke, rainy skies |
| Sage green | Trees, Rowan's cloak |
| Muted vermilion | Small accents only: Morgan's neckerchief, a flag, a sunset |
| Cream | Paper, shirts, highlights |

---

## 2. 👧 Main Characters

**Rules for all three girls**
- About 12–15 years old. They look like **real kids**, not grown-ups.
- They're a **team of student scientists** (chemists!) from a summer research program. They wear **research-team travel clothes** made to blend into the 1830s.
- 🧪 **Don't draw science gear on the girls.** Their outfits stay exactly like the locked references. The game shows science with separate **icons** that appear whenever science can be used (U-09 flask for chemistry, U-10 leaf for biology, U-11 lever for physics), and with the chemistry props (D-11 to D-17).
- Each has an **animal symbol**: deer, horse or fox.
  - On the **character select screen**, the real animal is in the picture with her (see 2d).
  - **Everywhere else**, the animal only appears as her pendant or charm. Never animal ears, tails, costumes or magic powers.

### 2a. 👤 Silhouette test: can you tell them apart in the dark?

If you colored each girl solid black, you should **still know who is who**. Each girl has her own shape:

| | 🦌 Rowan | 🐴 Morgan | 🦊 Ellis |
|---|---|---|---|
| **Big shape** | Tall, soft and **draped**: the hooded shawl makes a long cloak shape | **Broad, sturdy triangle**: square shoulders, wide stance, straps and vest | **Huge round cloud of curls** on a small, compact body |
| **Head shape** | Long wavy hair falling past her shoulders | **High bun** = a peak on top of the head | The biggest head shape of the three: the curls |
| **Posture** | Still, slightly leaning forward, head tilted as if listening | Upright, chin up, weight planted on both feet | Low and coiled: crouching, perched, leaning on walls |
| **Hands** | Close to her body: holding the pendant, the journal or the strap of her bag | Busy and strong: gripping, lifting, resting on a horse or a friend's shoulder | Talking with them: pointing, counting on fingers, fiddling with a compass |
| **How she moves** | Slowly and carefully, from the edge of a crowd | Straight toward the problem | Sideways, finding another way around |
| **Where she stands in a scene** | At the edge, watching | In front, between danger and others | Off to the side or above, scouting |
| **Eyes** | Soft gaze looking up or into the distance | Steady, looking straight ahead | Side glance, half-smile, always thinking |

> ✅ **Group shots:** never put two girls in the same pose. If all three are in a picture, Rowan watches, Morgan steps forward and Ellis looks for another way.

### 2b. Character cards

#### 🦌 Rowan, the Observer
| | |
|---|---|
| Reference | `art/reference/ref_rowan.png` |
| Age | 13 |
| Personality | Gentle, watchful, empathetic, a little cautious |
| Science specialty | 🧪 **Analytical chemist**: tests, indicators, identifying substances |
| Hair | Long wavy chestnut-brown, **half-up/half-down**, thin braids |
| Colors | Sage and olive green, cream, brown leather |
| Must-have | Round brass **deer-antler pendant**; green hooded shawl with **leaf embroidery on the sleeve** |
| Never | Hair fully up; bright colors; standing in the center of the action |

**Rowan block (paste into prompts)**
```
ROWAN (match the reference image exactly): a 13-year-old girl with long wavy chestnut-brown hair worn half-up, half-down with thin braids, fair skin with light freckles, soft hazel-green eyes and a gentle, watchful expression. She wears a sage-green hooded shawl with leaf embroidery on the sleeve over a cream linen blouse, brown leather straps and a belt with small pouches, olive trousers and brown boots, and a round brass pendant engraved with deer antlers. Body language: still and careful, leaning slightly forward, head tilted as if listening, hands close to her body. [what Rowan is doing or feeling, e.g. "quietly studying the crowd from the edge"]
```

#### 🐴 Morgan, the Protector
| | |
|---|---|
| Reference | `art/reference/ref_morgan.png` |
| Age | 14 |
| Personality | Brave, loyal, determined, warm and approachable |
| Science specialty | 🧪 **Medical chemist**: clean water, antiseptics, remedies |
| Hair | Auburn-brown, **messy high bun** with loose strands |
| Colors | Chestnut brown, cream, rust red |
| Must-have | **Rust-red neckerchief**, layered leather vest and straps, small **horseshoe charm** |
| Never | Hair down; slouching; looking scared and frozen |

**Morgan block (paste into prompts)**
```
MORGAN (match the reference image exactly): a 14-year-old girl with auburn-brown hair pulled up into a messy high bun with loose strands, fair skin with freckles, warm brown eyes and a confident, friendly look. She wears a cream work shirt with rolled sleeves, a rust-red neckerchief, a layered brown leather vest with buckled straps and belts, a fingerless leather glove and wrist bracer, dark trousers and riding boots, and a small iron horseshoe charm. Body language: upright and grounded, square shoulders, chin up, feet planted, hands strong and ready to help. [what Morgan is doing or feeling, e.g. "pushing hard against a wagon wheel"]
```

#### 🦊 Ellis, the Strategist
| | |
|---|---|
| Reference | `art/reference/ref_ellis.png` |
| Age | 13 |
| Personality | Clever, resourceful, adaptable, thinks ahead |
| Science specialty | 🧪 **Reaction chemist / inventor**: reactions, electricity, building things |
| Hair | **Very big, voluminous, long dark curly hair, always fully down**. Naturally dark, **no dyed or orange tips**. |
| Colors | Charcoal gray, slate blue, dark brown |
| Must-have | **Slate-blue neckerchief**, charcoal jacket, small silver **star pin** and a silver **fox-head pendant** |
| Never | Hair tied up; colored hair tips; standing stiff and straight |

**Ellis block (paste into prompts)**
```
ELLIS (match the reference image exactly): a 13-year-old girl with very big, voluminous, long dark-brown curly hair worn fully down (natural dark color all the way to the tips), light tan skin with freckles, dark brown eyes and a clever, thoughtful expression. She wears a charcoal-gray jacket over a dark vest, a slate-blue neckerchief, fingerless gloves, dark gray trousers, worn boots, a small silver star pin, a silver fox-head pendant and a brown leather satchel. Body language: low and coiled, crouching or leaning, glancing sideways with a half-smile, one hand pointing or gesturing. [what Ellis is doing or feeling, e.g. "pointing out a hidden path"]
```

### 2c. 😊 Expressions

Each girl's reference has 3 expressions (calm, smiling, eyes closed). In the game we need **4 per girl**, and each girl shows the same feeling **her own way**:

| Feeling | 🦌 Rowan | 🐴 Morgan | 🦊 Ellis |
|---|---|---|---|
| Neutral | Soft, listening | Calm, steady | Thinking, one eyebrow slightly up |
| Happy | Shy, gentle smile | Big open grin | Sly half-smile |
| Worried | Eyes wide, hand at her pendant | Jaw tight, brows down | Biting her lip, glancing away |
| Determined | Quiet, firm gaze | Fierce, chin up | Narrowed eyes, small smirk |

### 2d. 🦌🐴🦊 Character select panels (keep the animal compositions!)

These three pictures are the **heart of the select screen**. Copy the reference composition as closely as you can, just bigger and cleaner. Upload the matching reference and use format **F8**.

**Rowan + the deer**
```
COMPOSITION (match the reference image): Rowan, waist-up, in the left and center of the picture, three-quarter view, looking up and off to the side with quiet curiosity, one hand near her deer pendant. Behind her on the right, a white-tailed deer doe stands calmly at the edge of a sunlit oak woodland, looking toward the viewer. Leafy branches frame the top left; faint Spanish mission ruins of pale limestone in the hazy distance, no cypress trees. Soft golden afternoon light. Leave the top-right area as calm, plain sky or leaves for the name to be added later.
```

**Morgan + the horse**
```
COMPOSITION (match the reference image): Morgan, waist-up, center-right, standing close beside a tall chestnut horse with a white blaze and a worn leather bridle on the left side of the picture. Her gloved hand rests gently on the horse's cheek; she looks off into the distance with calm confidence. Behind them, a warm sunset over a wide Texas river valley with distant flat-topped hills. Leave the top-right area as calm sunset sky for the name to be added later.
```

**Ellis + the fox**
```
COMPOSITION (match the reference image): Ellis sitting on crumbling pale limestone Spanish mission ruins (no cypress trees), center-left, forearm resting on her knee, glancing sideways with a thoughtful look, her huge curly hair filling the upper left. A gray fox sits beside her on the right, alert and looking the same direction. Ruined stone walls and a live oak behind them, cool silvery-blue light. Leave the top-right area as plain stone wall or sky for the name to be added later.
```

---

## 3. 🧑‍🤝‍🧑 Supporting Characters & Props

All of these people are **made up for the game**. Famous real people (Sam Houston, Santa Anna and others) only appear far away or from behind. Once you have an approved full-body picture of a supporting character, **use it as their reference** from then on.

**Jonah Pryor: the Alamo courier (16)**
```
JONAH: a 16-year-old boy messenger with shaggy light-brown hair, sunburned cheeks and nervous blue eyes, wearing a wide-brimmed tan hat, a faded red neckerchief, a worn cream shirt, a brown homespun vest and a leather shoulder bag full of letters. Body language: restless, shoulders a little hunched, clutching his bag strap. [expression or action]
```

**Josefa Treviño: Tejana mother in Béxar (about 35)**
```
JOSEFA: a Tejana woman in her mid-thirties with dark hair in a low braid under a dark blue rebozo shawl, calm, determined brown eyes, a cream cotton blouse and a long dark skirt. Body language: protective, one arm always near her son. [expression or action]
```

**Tomás Treviño: Josefa's son (11)**
```
TOMÁS: an 11-year-old Tejano boy with short black hair and curious eyes, wearing an oversized straw hat, a white cotton shirt and trousers, and a small striped serape over one shoulder. Body language: curious, peeking around things, trying to look braver than he feels. [expression or action]
```

**Will Carter: young Texian volunteer (17)**
```
WILL: a skinny 17-year-old Texian volunteer with messy blond hair, a too-big gray wool coat, a battered slouch hat and a long rifle that looks too big for him. Body language: nervous but trying to stand tall. [expression or action]
```

**Captain Reed: Texian officer (40s)**
```
CAPTAIN REED: a weathered Texian officer in his forties with a short gray-streaked beard and sharp, suspicious eyes, wearing a dark frock coat, a slouch hat and a pistol belt. Body language: arms crossed, looking down at people. [expression or action]
```

**Teniente Ortiz: Mexican army lieutenant (30s)**
```
TENIENTE ORTIZ: a Mexican army lieutenant in his thirties with a neat mustache, wearing a dark blue coat with red collar and cuffs, white crossbelts and a tall black shako hat. Body language: straight-backed and formal, serious but polite. [expression or action]
```

**🧭 The Chrono-Compass: the time device**
```
THE CHRONO-COMPASS: a palm-sized brass instrument that looks like an antique pocket compass, with a [cracked / unbroken] glass face, tiny visible gears and a soft blue glow shining from inside.
```

**🌀 The Return Window: the time portal**
```
THE RETURN WINDOW: a swirling ring of blue-white light, like a whirlpool made of starlight and ink wash, glowing softly against the scene.
```

---

## 4. 🎥 Making It Cinematic

Our art isn't just pretty. Every picture is a **moment in a story**. Before you write a scene prompt, answer these three questions:

1. 🎯 **What's the focal point?** One thing the eye goes to first (a face, the cannon, the glowing device).
2. ⏪ **What just happened?** Show a clue: footprints, a dropped hat, smoke drifting, an open door.
3. ⏩ **What's about to happen?** Show tension: soldiers on the horizon, a rising river, a worried glance.

**Composition tricks** (add one or two to the ACTION or CAMERA line):
| Trick | Words to add |
|---|---|
| Frame the shot | `framed by dark foreground branches / a doorway / a wall edge` |
| Small people, big history | `tiny figures against a huge sky / fort / battlefield` |
| Lead the eye | `a road / river / fence line leading toward [the focal point]` |
| Light tells the story | `a single beam of golden light on [focal point], the rest in shadow` |
| Feelings first | `close enough to read the emotion on her face` |
| Depth | `layers of haze and smoke fading into the distance` |

---

## 5. 🏞️ Scene Builder

### Fill-in-the-blanks template
```
SCENE: [place], [date or season], [time of day and weather].
WHO: [paste character blocks here, or write "no main characters"].
STORY MOMENT: [what just happened] → [what is happening now] → [what is about to happen].
FOCAL POINT: [the one thing the eye should see first].
CAMERA: [pick from the camera word bank + a composition trick].
MOOD & LIGHT: [pick from the mood word bank].
```

### 📷 Camera word bank
| Shot | When to use it |
|---|---|
| `wide establishing shot` | The first picture of a new place |
| `medium shot, waist-up` | Two people talking |
| `close-up on hands` | Holding the device, pushing a wheel |
| `over-the-shoulder shot` | Seeing what a character sees |
| `low angle looking up` | Something big or scary |
| `high angle looking down` | A crowd, a river, a camp |
| `hidden view through grass/branches` | Sneaking and spying |

### 🌤️ Mood & light word bank
`warm golden sunset` · `cold blue dawn fog` · `gray rainy afternoon` · `candlelit night, deep indigo shadows` · `hazy smoky battlefield light` · `bright spring morning` · `quiet, sad, still evening` · `tense, moonlit night`

### ⭐ Example (G-01)
```
[STYLE SPINE]
SCENE: the small frontier town of Gonzales beside the Guadalupe River, early October 1835, late afternoon with a dusty golden sky.
WHO: no main characters; small groups of settlers in the middle distance.
STORY MOMENT: riders have just brought news that Mexican soldiers are coming → settlers gather around a small brass cannon in an ox cart → a white flag with a black cannon and star is about to be raised.
FOCAL POINT: the little cannon in the ox cart, lit by a beam of low sun.
CAMERA: wide establishing shot, framed by a dark cabin corner in the foreground, a dirt road leading toward the cannon.
MOOD & LIGHT: warm golden sunset, tense and quiet.
[FORMAT F1]
[AVOID LIST]
```

---

## 6. 🖼️ Format Blocks

Choose the **shape** in your AI tool too. Always pick the **biggest size** the tool allows and save as **PNG**.

| Code | Kind of picture | Shape |
|---|---|---|
| F1 | Background scene (no main characters) | Landscape 3:2 |
| F2 | Character cutout | Portrait 2:3 |
| F3 | Expression sheet | Square 1:1 |
| F4 | Object / prop / icon | Square 1:1 |
| F5 | Full illustrated moment (with characters) | Landscape 3:2 |
| F6 | Foreground layer | Landscape 3:2 |
| F7 | Paper texture | Square 1:1 |
| F8 | Character select panel | Portrait 2:3 |

**F1: Background scene**
```
FORMAT: a background scene with NO main characters in the front, leaving open space in the lower middle where characters will be added later. Wide landscape composition.
```

**F2: Character cutout**
```
FORMAT: [full body, standing / waist-up portrait] of ONE character in her own typical pose and body language, facing slightly to the [left / right], on a plain flat cream background with nothing else, so it can be cut out easily.
```

**F3: Expression sheet**
```
FORMAT: a 2-by-2 grid of the SAME character's head and shoulders, same outfit and same angle in every square, showing four expressions: top-left [neutral], top-right [happy], bottom-left [worried], bottom-right [determined]. Plain cream background.
```
> ✂️ After you make it, crop it into 4 separate squares and name them exactly as the ✂️ line under that picture in ART_PROMPTS.md says (each character has its own four feelings).

**F4: Object / prop / icon**
```
FORMAT: one single object, centered, drawn like a page in an explorer's sketchbook, on a plain cream paper background with nothing else.
```

**F5: Full illustrated moment**
```
FORMAT: a complete illustrated moment with the characters in the scene, like one frame of a hand-painted animated film. Wide landscape composition.
```

**F6: Foreground layer** (the ready prompts ask for a transparent background; if your tool can't do that, white is fine)
```
FORMAT: only [tall grass / oak branches and leaves / smoke wisps / brush and bushes / a broken wall edge] along the [bottom / left and right edges / top] of the picture, on a plain flat white background with nothing else, so it can be cut out and placed in front of other scenes.
```

**F7: Paper texture**
```
FORMAT: a flat, evenly lit, seamless texture of [warm cream rag paper / watercolor wash stains / torn paper edges], with no objects or drawings, filling the whole picture.
```

**F8: Character select panel**
```
FORMAT: a tall storybook panel showing ONE girl with her animal, painted with soft, ragged watercolor edges that fade into cream paper, like the reference image. No name, no words.
```

---

## 7. 📜 History Cheat-Sheet

Add a **location block** after `SCENE:` to help the AI. Then check your picture against the ✅ / ❌ tips.

> 🛡️ **Keep it PG.** Show what happened through faces, smoke, empty places and distance. Never show injuries or bodies.

**👕 Who wore what (1835–1836)**
- **Texian volunteers:** everyday frontier clothes (homespun shirts, frock coats, slouch hats, long rifles). Hardly anyone had a uniform.
- **Mexican army soldiers:** infantry wore dark blue coats with red trim, white crossbelts, light trousers, tall black shako hats and muskets with bayonets. On campaign, many wore plain white cotton uniforms. The soldiers at Gonzales were **dragoons** (cavalry) with lances, carbines and crested helmets.
- **Tejano families and riders:** cotton shirts, wide-brimmed hats, rebozo shawls, serapes, leather riding gear.
- ❌ No cowboy hats like in modern movies, no revolvers (they barely existed yet), no metal buildings or barbed wire.

| Place & date | Location block (paste after SCENE) | ✅ Get it right | ❌ Watch out |
|---|---|---|---|
| 🌃 **Modern San Antonio** (Prologue) | `a quiet research site at night near old Spanish mission ruins, portable lights, equipment cases and a folding table of glass beakers, flasks and chemistry equipment, the modern San Antonio skyline glowing far away` | Modern gear is OK only here | — |
| 🏘️ **Gonzales**, Oct 2 1835 | `the small frontier town of Gonzales on the Guadalupe River, log cabins and simple wooden houses, dirt roads, autumn grass` | The "Come and Take It" flag is **white with a black cannon and one black star** (we add the words in the game) | No stone buildings, no bluebonnets (wrong season) |
| 🏛️ **Béxar** (San Antonio), Dec 1835 | `the streets of San Antonio de Béxar in December 1835, flat-roofed stone and adobe houses, a dusty plaza, the stone church of San Fernando with its dome` | Cold winter: bare trees, people in shawls | No flowers, no tall buildings |
| 🏰 **The Alamo**, Feb–Mar 1836 | `the old Alamo mission in winter 1836, a roofless weathered stone church with a flat broken top edge, long adobe walls around a big dusty courtyard, wooden cannon platforms` | ⚠️ **The church's famous curved "hump" top was NOT there yet**; it was added in 1850. Make the top **flat and broken**. | No hump, no green lawns, no modern city |
| 📜 **Washington-on-the-Brazos**, Mar 2 1836 | `an unfinished wooden building with cloth covering the window holes, cold and drafty, men in frock coats around rough wooden tables with papers and ink` | It was freezing that day | No fancy marble hall |
| ⛪ **Goliad**, Mar 1836 | `the old stone fort Presidio La Bahía at Goliad with its small stone chapel and bell tower` | Quiet, sad, empty; smoke in the distance | No bodies, no violence shown |
| 🌧️ **Runaway Scrape**, Mar–Apr 1836 | `muddy roads in heavy rain, families fleeing east on foot, in ox carts and covered wagons, swollen brown rivers` | Show many kinds of families: Anglo settlers, Tejano families and enslaved Black people, most forced east by their enslavers (some escaped toward the Mexican army, which promised freedom) | Not snow, but cold rain and mud |
| 🌾 **San Jacinto**, Apr 21 1836 | `open prairie beside Buffalo Bayou with live oak trees and marshy grass, spring wildflowers, a Mexican army camp behind a low barricade of packs and saddles` | Afternoon battle, lots of smoke; bluebonnets are OK here (spring) | No mountains, no deserts with cactus. ⚠️ **No modern Texas flag**: it wasn't adopted until 1839. |

---

## 8. ✅ Art Checklist

Tries go in `art/drafts/`, named `<file name>__anything.png`. ✅ ticks are checked by `python3 tools/build_art_prompts.py --check`. Finished pictures go into these folders: `art/characters/`, `art/props/`, `art/scenes/`, `art/foreground/`, `art/ui/`.
File names are all lowercase with underscores, starting with the ID (for example `g01_gonzales_town.png`).

### ⭐ Part A: MVP (56 pictures). Make these first.

With these 56, the whole game is playable from start to finish, with all 4 endings. Work **top to bottom**: characters first, so everything else can match them.

#### A1. 👧 Main characters (9) → `art/characters/`
| ✅ | ID | What | Format | File |
|---|---|---|---|---|
| ✅ | R-01 | Rowan + deer select panel (Part 2d) | F8 | `r01_rowan_select.png` |
| ✅ | R-02 | Rowan full body, her own pose | F2 full body | `r02_rowan_body.png` |
| ✅ | R-03 | Rowan expressions | F3 | `r03_rowan_expressions.png` |
| ✅ | M-01 | Morgan + horse select panel (Part 2d) | F8 | `m01_morgan_select.png` |
| ✅ | M-02 | Morgan full body, her own pose | F2 full body | `m02_morgan_body.png` |
| ✅ | M-03 | Morgan expressions | F3 | `m03_morgan_expressions.png` |
| ✅ | E-01 | Ellis + fox select panel (Part 2d) | F8 | `e01_ellis_select.png` |
| ✅ | E-02 | Ellis full body, her own pose | F2 full body | `e02_ellis_body.png` |
| ✅ | E-03 | Ellis expressions | F3 | `e03_ellis_expressions.png` |

> 🔍 **Silhouette check** after R-02, M-02 and E-02: put them side by side, squint, and make sure you can tell who is who just from the shape (Part 2a).

#### A2. 🧑‍🤝‍🧑 Supporting characters (8) → `art/characters/`
| ✅ | ID | What | Format | File |
|---|---|---|---|---|
| ✅ | C-01 | Jonah full body | F2 full body | `c01_jonah_body.png` |
| ✅ | C-02 | Jonah expressions: neutral, hopeful, scared, sad | F3 | `c02_jonah_expressions.png` |
| ✅ | C-03 | Josefa full body | F2 full body | `c03_josefa_body.png` |
| ✅ | C-05 | Tomás full body | F2 full body | `c05_tomas_body.png` |
| ✅ | C-07 | Will full body | F2 full body | `c07_will_body.png` |
| ✅ | C-09 | Captain Reed full body | F2 full body | `c09_reed_body.png` |
| ✅ | C-11 | Teniente Ortiz full body | F2 full body | `c11_ortiz_body.png` |
| ✅ | C-15 | Lucy and her son Isaac, escaping slavery toward the Mexican lines (Runaway Scrape) | F2 pair, transparent | `c15_lucy_isaac.png` |

#### A3. 🧭 Props, science & icons (16) → `art/props/` and `art/ui/`
| ✅ | ID | What | Format | File |
|---|---|---|---|---|
| ✅ | D-02 | Chrono-Compass, cracked, glow flickering | F4 | `props/d02_compass_cracked.png` |
| ✅ | D-03 | Chrono-Compass held in two hands, blazing blue (extraction) | F4 | `props/d03_compass_hands.png` |
| ✅ | D-11 | 🧪 Chemistry field kit: leather roll of vials, dropper, brass scale | F4 | `props/d11_chem_kit.png` |
| ✅ | D-12 | 🧪 Voltaic pile battery wired to the Chrono-Compass (`CHEM_BATTERY`) | F4 | `props/d12_voltaic_pile.png` |
| ✅ | D-13 | 🧪 Red-cabbage indicator jars, pink to green (`CHEM_INDICATOR`) | F4 | `props/d13_indicator_jars.png` |
| ✅ | D-14 | 🧪 Sand-and-charcoal water filter dripping into a bucket (`CHEM_WATER`) | F4 | `props/d14_water_filter.png` |
| ✅ | D-15 | 🧪 Invisible-ink letter browning over a candle (`CHEM_INK`) | F4 | `props/d15_invisible_ink.png` |
| ✅ | U-01 | Cream rag-paper texture | F7 | `ui/u01_paper.png` |
| ✅ | U-06 | Small ink icon: deer head with antlers | F4 | `ui/u06_icon_deer.png` |
| ✅ | U-07 | Small ink icon: horseshoe | F4 | `ui/u07_icon_horseshoe.png` |
| ✅ | U-08 | Small ink icon: fox head | F4 | `ui/u08_icon_fox.png` |
| ✅ | U-09 | 🧪 Chemistry icon: a flask (appears when chemistry can be used) | F4 | `ui/u09_icon_flask.png` |
| ✅ | U-10 | 🌿 Biology icon: a leaf under a hand lens | F4 | `ui/u10_icon_biology.png` |
| ✅ | U-11 | ⚙️ Physics icon: a lever on a fulcrum | F4 | `ui/u11_icon_physics.png` |
| ✅ | U-12 | 🔋 Compass HUD icon, strong power (always on screen) | F4, transparent | `ui/u12_hud_compass_strong.png` |
| ✅ | U-13 | 🔋 Compass HUD icon, low power (under 40) | F4, transparent | `ui/u13_hud_compass_low.png` |

#### A4. 🏞️ Scenes (22) → `art/scenes/`
| ✅ | ID | Chapter | What | Format | File |
|---|---|---|---|---|---|
| ✅ | S-01 | Title | Texas hills at sunset, Spanish mission ruins of pale limestone far away, bluebonnets, open sky on the left for the logo | F1 | `s01_title.png` |
| ✅ | P-01 | Prologue | The team's modern field lab at night among mission ruins, with chemistry equipment (also used for the tutorial) | F1 | `p01_research_site.png` |
| ✅ | P-02 | Prologue | The time vortex: swirling blue-white light (also reused at San Jacinto) | F1 | `p02_vortex.png` |
| ✅ | P-03 | Prologue | 1835 woods at dawn, riders approaching through the trees | F1 | `p03_woods_riders.png` |
| ✅ | G-01 | Gonzales | Gonzales town by the river (example in Part 5) | F1 | `g01_gonzales_town.png` |
| ✅ | G-02 | Gonzales | Close-up: small cannon on an ox cart, hands on the wheel | F1 | `g02_cannon_closeup.png` |
| ✅ | B-01 | Béxar | Béxar street with soldiers and worried families | F1 | `b01_bexar_street.png` |
| ✅ | B-03 | Béxar | Narrow alley at night, lantern light (stealth) | F1 | `b03_night_alley.png` |
| ✅ | A-01 | Alamo | The Alamo from outside, winter 1836, **no hump** | F1 | `a01_alamo_outside.png` |
| ✅ | A-02 | Alamo | Inside the Alamo courtyard, defenders preparing | F1 | `a02_alamo_courtyard.png` |
| ✅ | A-03 | Alamo | Night escape: a gap in the wall, dark fields, distant cannon flashes | F1 | `a03_alamo_escape.png` |
| ✅ | N-02 | Montage | Washington-on-the-Brazos: delegates in the cold, unfinished hall | F1 | `n02_declaration_hall.png` |
| ✅ | N-04 | Montage | Goliad: the quiet stone chapel at dusk, smoke in the distance | F1 | `n04_goliad_chapel.png` |
| ✅ | N-05 | Montage | Runaway Scrape: muddy road in the rain, wagons and families, one wagon stuck | F1 | `n05_runaway_road.png` |
| ✅ | N-07 | Montage | Flooded brown river crossing, people wading with a rope | F1 | `n07_river_crossing.png` |
| ✅ | J-01 | San Jacinto | Texian army camp under live oaks in the rain | F1 | `j01_army_camp.png` |
| ✅ | J-02 | San Jacinto | Hidden view through tall grass toward the Mexican camp (recon) | F1 | `j02_recon_grass.png` |
| ✅ | J-03 | San Jacinto | The battlefield from the treeline: smoke, distant charging lines | F1 | `j03_battlefield.png` |
| ✅ | X-01 | Ending | **Observer:** a figure stepping into blue light, a city glowing beyond | F1 | `x01_end_observer.png` |
| ✅ | X-02 | Ending | **Protector:** a peaceful prairie sunset, two places to sit on a fence | F1 | `x02_end_protector.png` |
| ✅ | X-03 | Ending | **Stranded:** an 1836 homestead at sunset, a new life beginning | F1 | `x03_end_stranded.png` |
| ✅ | X-04 | Ending | **Paradox:** modern San Antonio skyline that looks *slightly wrong* (strange towers, odd colors) | F1 | `x04_end_paradox.png` |

#### A5. 🌿 Foreground (1) → `art/foreground/`
| ✅ | ID | What | Format | File |
|---|---|---|---|---|
| ✅ | F-01 | Tall prairie grass along the bottom (used for every sneaking scene) | F6 | `f01_grass.png` |

> 🧩 **How 56 pictures cover the whole game:** chapter cards, ending cards and the recap are built **in the game** by putting scenes, characters and hand-lettered titles together. Sneaking challenges reuse a scene with the grass layer (F-01) in front. The return window at San Jacinto is the vortex (P-02) glowing over the battlefield (J-03). The wagon challenge zooms into the road scene (N-05).

### ➕ Part B: Optional (38 pictures). Only after the MVP is done.

Each of these makes the game richer, but nothing breaks without it. They're listed **most useful first**.

| ✅ | ID | What | Format | File | Adds |
|---|---|---|---|---|---|
| ✅ | C-13 | Group: 3 Mexican army soldiers standing together | F2 | `characters/c13_mexican_soldiers.png` | Soldiers in the front of scenes |
| ✅ | C-12 | Group: 3 Texian volunteers standing together | F2 | `characters/c12_texian_group.png` | Volunteers in the front of scenes |
| ✅ | J-04 | Oak grove with the glowing Return Window | F1 | `scenes/j04_return_window.png` | A custom finale shot |
| ✅ | R-04 | Rowan thoughtful at sunset (epilogue) | F5 | `characters/r04_rowan_epilogue.png` | Personal ending card |
| ✅ | M-04 | Morgan thoughtful at sunset (epilogue) | F5 | `characters/m04_morgan_epilogue.png` | Personal ending card |
| ✅ | E-04 | Ellis thoughtful at sunset (epilogue) | F5 | `characters/e04_ellis_epilogue.png` | Personal ending card |
| ✅ | N-01 | Hand-drawn map of Texas in 1836: rivers, towns as dots, **no words** | F4 | `scenes/n01_texas_map.png` | Travel between chapters |
| ✅ | C-04 | Josefa expressions: neutral, grateful, worried, stern | F3 | `characters/c04_josefa_expressions.png` | More emotional dialogue |
| ✅ | C-10 | Reed expressions: stern, doubtful, suspicious, impressed | F3 | `characters/c10_reed_expressions.png` | Interrogation drama |
| ✅ | C-06 | Tomás expressions: neutral, happy, scared, brave | F3 | `characters/c06_tomas_expressions.png` | Companion scenes |
| ✅ | C-08 | Will expressions: neutral, nervous, relieved, brave | F3 | `characters/c08_will_expressions.png` | Companion scenes |
| ✅ | A-04 | Dawn: smoke over the faraway Alamo, seen from a quiet hill | F1 | `scenes/a04_alamo_dawn.png` | Chapter ending moment |
| ✅ | B-02 | Inside the Treviño home, candlelit | F1 | `scenes/b02_trevino_home.png` | Family scene |
| ✅ | G-03 | Mexican soldiers across the river in morning fog | F1 | `scenes/g03_soldiers_river.png` | Gonzales tension |
| ✅ | G-04 | Sneaking path behind cabins and a cornfield | F1 | `scenes/g04_sneak_path.png` | Custom sneak scene |
| ✅ | P-04 | Thick brush, hiding view (escape challenge) | F1 | `scenes/p04_brush_hide.png` | Custom escape scene |
| ✅ | N-06 | Close-up: wagon wheel stuck deep in mud | F1 | `scenes/n06_stuck_wagon.png` | Wagon challenge |
| ✅ | N-03 | Close-up: the Declaration paper, quill, ink and candle | F4 | `scenes/n03_declaration_paper.png` | Flashback detail |
| ✅ | S-02 | Character select background: soft landscape fading into paper | F1 | `scenes/s02_select_bg.png` | Fancier select screen |
| ✅ | F-02 | Oak branches and leaves along the top and sides | F6 | `foreground/f02_oak_branches.png` | More depth |
| ✅ | F-03 | Smoke wisps | F6 | `foreground/f03_smoke.png` | Battle atmosphere |
| ✅ | F-04 | Brush and bushes along the bottom | F6 | `foreground/f04_brush.png` | More depth |
| ✅ | F-05 | Broken adobe wall edge on the left side | F6 | `foreground/f05_wall_edge.png` | More depth |
| ✅ | C-14 | Group: a fleeing family walking with bundles | F2 | `characters/c14_refugee_family.png` | Runaway Scrape crowd |
| ✅ | D-16 | 🧪 Pot of cloths boiling over a campfire (`CHEM_WOUNDS`) | F4 | `props/d16_boiling_cloths.png` | Wounds puzzle art |
| ✅ | D-17 | 🧪 Damp gunpowder spread thin on a cloth, drying in the sun (`CHEM_POWDER`) | F4 | `props/d17_drying_powder.png` | Powder puzzle art |
| ✅ | D-07 | "Come and Take It" flag: white, black cannon, black star, **no words** | F4 | `props/d07_gonzales_flag.png` | Journal and archive |
| ✅ | D-01 | Chrono-Compass, unbroken, glowing | F4 | `props/d01_compass_whole.png` | Prologue and title |
| ✅ | D-04 | Rowan's brass deer-antler pendant | F4 | `props/d04_deer_pendant.png` | Journal detail |
| ✅ | D-05 | Morgan's iron horseshoe charm | F4 | `props/d05_horseshoe.png` | Journal detail |
| ✅ | D-06 | Ellis's silver fox-head pendant | F4 | `props/d06_fox_pendant.png` | Journal detail |
| ✅ | D-08 | Field journal, open, blank pages | F4 | `props/d08_journal.png` | Journal screen |
| ✅ | D-09 | Jonah's folded letter with a wax seal | F4 | `props/d09_letter.png` | Courier scene |
| ✅ | D-10 | Leather supply satchel | F4 | `props/d10_satchel.png` | Supplies icon |
| ✅ | U-02 | Watercolor wash stains | F7 | `ui/u02_wash_stains.png` | UI texture |
| ✅ | U-03 | Torn paper edges | F7 | `ui/u03_torn_edges.png` | UI texture |
| ✅ | U-04 | Black ink brush-stroke banner (behind titles) | F4 | `ui/u04_brush_banner.png` | Title style |
| ✅ | U-05 | Ink stamp marks (circle, star, X), for the journal | F4 | `ui/u05_stamps.png` | Journal style |

---

## 9. 🛠️ Fixing Problems

| Problem | Try this |
|---|---|
| A character looks different every time | Upload her **locked reference** (Part 0) and paste the **exact** character block. Make 4 versions and keep the closest. Never use a newer picture as the reference. |
| The three girls look too similar | Do the silhouette check (Part 2a). Add her body-language line again at the end of the prompt. |
| It looks like a flat watercolor, not cinematic | Add a FOCAL POINT, a framing trick and a light trick (Part 4). Add: `dramatic storybook lighting, like a still from a hand-painted animated film.` |
| The picture is pretty but boring | Answer the 3 questions in Part 4 and put the answers in STORY MOMENT. |
| Ellis's hair comes out tied up, or with orange tips | Add at the end: `Her curly hair is completely down and loose, natural dark brown all the way to the tips.` |
| Rowan's or Morgan's hairstyle is wrong | Repeat the hairstyle at the end: `Hair: half-up, half-down with thin braids.` or `Hair: messy high bun.` |
| The girls look too old | Add: `She looks like a real 13-year-old middle schooler, youthful face.` |
| The animal is missing or wrong on a select panel | Name it again at the end: `A white-tailed deer doe / chestnut horse with a white blaze / gray fox is clearly visible beside her.` |
| Animals show up in story scenes | Add `no deer, no fox` to the Avoid list. Horses are fine in history scenes. |
| It looks like a photo or 3D game | Move the Style Spine to the very start and add: `traditional ink and watercolor on paper, visible brush strokes.` |
| There are random words or letters | Add `no text, no letters` near the start as well as in the Avoid list. |
| Ruins look European (castle towers, tall thin cypress trees) | Add: `Spanish mission ruins of pale limestone, no cypress trees.` |
| The modern Texas flag shows up in 1835–36 | Add: `no modern Texas flag (it did not exist until 1839), only small plain homemade banners.` |
| The Alamo has a curved hump | Add: `the top of the church front is flat and broken, no curved parapet.` |
| Hands look weird | Hide them (in pockets, behind things) or make a separate close-up. |
| Too scary or too violent | Move the camera farther away and use smoke and silhouettes. Show feelings on faces, not injuries. |
| Colors are too bright | Add: `muted, earthy, faded watercolor colors.` |

**Before you tick ✅, check:**
- [ ] Looks like a **cinematic storybook** frame: hand-drawn ink and watercolor, with a clear focal point
- [ ] Tells a story moment (you can say what just happened)
- [ ] Matches the **locked reference**: hair, colors, pendant, face
- [ ] Passes the silhouette test: her shape and body language are her own
- [ ] No words, logos or watermarks
- [ ] Nothing modern (unless it's the prologue or the Paradox ending)
- [ ] Kept PG: no injuries or blood
- [ ] Saved as PNG with the right file name in the right folder
