# EP1 "Power: Five" — VISUAL GENERATION QUEUE (ComfyUI)

*Planning/coordination pass — NON-GPU. This is the executable queue the GPU stages run later, serially (one GPU, corrupts under contention). Nothing here starts ComfyUI.*

**Sources:** `anime/src/ep01-script.md` · `anime/storyboards/ep01-shotlist.md` (109 shots, authoritative) · `anime/video/src/ep01-shotlist-genspecs.md` (per-shot prompts + routes; referenced as **GS##**) · `anime/video/src/ep01-storyboard.md`. Canon: `story-forge/CANON.md` (read-only). Names LOCKED — Áinfean & Maeve Vex do NOT appear in Ep1.

---

## 0. ASSET INVENTORY (condition on these — approved, locked)

### Character sheets (locked design refs)
| Character (Ep1) | Asset path | Notes |
|---|---|---|
| **Aodh** (10 / 17 / 18 / 19 — age variants) | `visual-dev/character-sheets/aodh_v2_0000{1-4}.png` | locked seed **3003**; lead. Copper-short hair, amber eyes. Age up across ep. |
| **Eamon** (7) | `visual-dev/character-sheets/eamon_v2_0000{1-4}.png` | locked seed **2002**; child variant. |
| **Riven** (3) | `visual-dev/character-sheets/riven_0000{1-4}.png` | locked seed **1003**; toddler variant. RIVEN SEED beats. |
| **Cian** (father, 40s) | `visual-dev/character-sheets/roster/cian.png` | |
| **Master Blue** | `visual-dev/character-sheets/roster/master_blue.png` | one brown eye, one blue-crystal eye (glows). |
| **Master Sorley** | `visual-dev/character-sheets/roster/sorley.png` | |
| **Sorcha / Réaltán / Cormac / Ciara** (Ep2-tease only) | `roster/sorcha.png` · `roster/realtan.png` · `roster/cormac.png` · `roster/ciara.png` | tag shots 106–109 only. |

### Characters with NO locked sheet — design keyframe REQUIRED (pre-gen, Burst B00)
- **High Cleric** (60s, capital vestments, grave) — 4 shots.
- **Woman in Glowing Robes** (dream) — face NEVER resolves; design as luminous silhouette. Unnamed — do NOT bake a name/identity.
- **Gate Guard** (Smiths' Guild breastplate), **Apprentice** (street), **Nurse** (bg), **staff-instructor** (armor demo) — minor; single design keyframe each, reusable.

### Environment plates — BRIEFED, NOT YET GENERATED
⚠ The task's `output\mccracken\environments\` path is **empty** — the 16 plates exist only as prompts in `visual-dev/environments/src/environment-briefs.md` (8 locations × 2 prompts). **They must be generated FIRST** (Burst E-series below) before any shot conditions on them. Ep1 needs ~15 specific plates; some derive directly from the briefs, others are new Ep1 dressings of a brief.

| Ep1 plate ID | Derives from brief | New? |
|---|---|---|
| `estate-courtyard-plate` (ancestral, oaks, pedestal, gallery) | #5 Family Estate (exterior) | new dressing |
| `estate-great-hall-plate` | #5 Family Estate (interior detail) | new dressing |
| `aodh-chamber-plate` + `aodh-worktable-plate` | — | NEW |
| `rampart-horizon-plate` = **MASTER HORIZON PLATE** (islands at world's rim; day/night/dawn variants) | #1 Triple Floating Islands (establishing) | **build once, reuse every episode** |
| `road-to-kungkey-plate` | — | NEW |
| `kungkey-gates-plate` (day + dawn variant) | #4 Kung Key (establishing) | new dressing |
| `kungkey-streets-plate` | #4 Kung Key | new dressing |
| `lords-tower-stair-plate` | — | NEW |
| `illusory-courtyard-plate` + `true-hall-plate` (dissolve pair) | #4 Kung Key (forge interior) | new dressing |
| `practice-yard-plate` (pre-dawn) | — | NEW |
| `forge-plate` | #4 Kung Key (grand forge detail) | new dressing |
| `rooftop-plate` (dusk→stars, city lights) | — | NEW |
| `main-hall-plate` (ceremony) | — | NEW |
| `red-fox-inn-plate` (tag) | #6 Red Fox Inn | new dressing |

### FX / overlay libraries BORN this episode (build once as alpha-EXR comp layers; reused every ep)
- `schematic-vision-kit` — intake rune / release rune / light-bridge circuit; blue line-art; **network variant** (crystal-to-crystal web). Born shots 29, 33, 61, 85, 88.
- `litrpg-overlay-kit` — stat screen `POWER: 5 / CAPACITY: LEGENDARY / APTITUDE: SSS / STAMINA: INFINITE`; material-grade cards (QUARTZ/TOPAZ/AMETHYST); AAh readouts; packing-inventory ticks. Born shots 17, 62, 78, 100.
- `phoenix-sigil-art` — phoenix-over-three-islands; also the **eyecatch** (assembles as rune-circuit → ignites → discharges spark→thirty).
- Prop keyframes: `obsidian-sphere-prop`, `gem-battery-crystal-prop` (glow states), `journeyman-badge-prop`, `metal-scale-prop`, `three-item-set` (dagger/lantern/quartz), `crystal-harness-prop`.

---

## 1. METHOD / TIER LEGEND

**Generation method (does it need a keyframe image and/or a video clip?):**
- **KF** = SDXL/animagineXL keyframe still only (held-cel or micro-motion 2D parallax). No i2v. *Every KF still is also the potential i2v input.*
- **KF→i2v** = keyframe still THEN image-to-video clip (Wan 2.2 / LTX-2 / HunyuanVideo). Needs both.
- **3D** = Unreal Engine 5.8 establisher (Route C). **Out of ComfyUI scope** — separate pipeline, longest lead; queue first but render off the GPU-contention path.
- **CMP** = composite/held (SDXL plate + overlay/parallax, near-still) — horizon beats & graphics.
- **GFX** = pure graphic/title/overlay (litrpg-overlay-kit / title cards) — no diffusion gen.

**Priority tier (animation budget / sakuga):**
- **A** = FULL sakuga — the magic/transformation/action apexes. Spend here.
- **B** = STANDARD — dialogue-with-motion, establishing pushes, montage.
- **C** = HELD-CEL — static holds, horizon composites, graphics, overlays.

**Burst rule:** grouped into bursts of ~4 generations. **Run one burst per fresh ComfyUI server** (restart between bursts). Dependency order: **E-plates → B00 designs → FX libs → 3D establishers → Route-B i2v (needs its KF still first) → Route-A stills → GFX.**

---

## 2. PRE-GEN DEPENDENCY BURSTS (run before shot bursts)

| Burst | Contents | Method | Tier | Depends on |
|---|---|---|---|---|
| **E1** | `estate-courtyard-plate`, `estate-great-hall-plate`, `aodh-chamber-plate`, `aodh-worktable-plate` | SDXL 1216×832 (env-briefs #5 prompts) | — | — |
| **E2** | `rampart-horizon-plate` day/night/dawn (MASTER HORIZON), `road-to-kungkey-plate` | SDXL (env-briefs #1) | — | — |
| **E3** | `kungkey-gates-plate` day+dawn, `kungkey-streets-plate`, `lords-tower-stair-plate` | SDXL (env-briefs #4) | — | — |
| **E4** | `illusory-courtyard-plate`, `true-hall-plate`, `practice-yard-plate`, `forge-plate` | SDXL (env-briefs #4) | — | — |
| **E5** | `rooftop-plate`, `main-hall-plate`, `red-fox-inn-plate` (env-briefs #6) | SDXL | — | — |
| **B00a** | High Cleric, Gate Guard, Apprentice, Nurse — design keyframes | SDXL (GS9/GS17 prompts) | — | roster style |
| **B00b** | Woman in Glowing Robes (faceless), staff-instructor, prop set: obsidian-sphere, gem-battery-crystal, journeyman-badge, metal-scale, crystal-harness | SDXL | — | — |
| **FX1** | `schematic-vision-kit` (base circuit + network variant) — alpha EXR layers | SDXL line-art + comp | A | — |
| **FX2** | `litrpg-overlay-kit` (stat screen, material cards, AAh, inventory), `phoenix-sigil-art` + eyecatch states | SDXL/vector + comp | — | — |

---

## 3. SHOT-BY-SHOT QUEUE (109 shots)

Columns: **Sh** = storyboard shot # · **Beat** · **Method** · **Cond.** (character assets + env plate) · **GS** = genspec prompt ref · **Len** · **Tier** · **Burst**

### COLD OPEN — Scenes 1–2 (shots 1–19)

| Sh | Beat | Method | Cond. | GS | Len | Tier | Burst |
|---|---|---|---|---|---|---|---|
| 1 | Phoenix sigil banner ECU→WS pull | KF→i2v | phoenix-sigil-art + estate-courtyard | OP-el | 4s | B | S01 |
| 2 | Courtyard establish, push to pedestal | 3D | estate-courtyard; cian/eamon/riven(bg) | GS2 | 5s | B | 3D-a |
| 3 | The Obsidian Sphere ECU (pulse) | KF→i2v | obsidian-sphere-prop | GS1 | 4s | B | S01 |
| 4 | Aodh(10) at pedestal MS | KF | aodh(10) + estate-courtyard | GS3 | 4s | B | S01 |
| 5 | Family in gallery WS→MCU pan **RIVEN SEED** | KF (2D pan) | cian, eamon(7), riven(3), nurse + estate-courtyard | GS2 | 6s | B | S01 |
| 6 | Title card (corner): 18 YEARS REMAIN | GFX | litrpg-overlay-kit | — | 3s | C | FX2 |
| 7 | Cian V.O. + High Cleric MCU | KF | high-cleric + estate-courtyard | GS9 | 6s | C | S02 |
| 8 | Charter V.O. + imagined isles INSERT | KF→i2v | rampart-horizon (rune-shell variant) | GS47 | 6s | B | S02 |
| 9 | "Place your hand" 2-shot push | KF | aodh(10), high-cleric | GS3 | 5s | B | S02 |
| 10 | **"Lux." — eruption begins** ECU push | KF→i2v | aodh(10) hand + obsidian-sphere | GS4 | 4s | **A** | S03 |
| 11 | Runes assemble (architectural) crane/rack | KF→i2v | aodh(10) backlit + sphere-interior | GS5 | 5s | **A** | S03 |
| 12 | Gallery in awe (intercut) | KF | eamon(7), cian, high-cleric, guests | GS6 | 4s | B | S02 |
| 13 | **The collapse** — implosion ECU | KF→i2v | obsidian-sphere (invert of 10–11) | GS7 | 4s | **A** | S03 |
| 14 | Shocked courtyard WS held | KF | estate-courtyard + cian | GS8 | 3s | C | S04 |
| 15 | Pronouncement 1–3 CU Cleric | KF (dialogue) | high-cleric | GS9 | 7s | B | S04 |
| 16 | **"Power… Five."** CU Cleric→CU Aodh | KF (micro) | high-cleric, aodh(10) | GS9/10 | 6s | **A** | S03 |
| 17 | **First stat screen** overlay (LitRPG BORN) | GFX | litrpg-overlay-kit over aodh(10) | — | 5s | C | FX2 |
| 18 | "Impossible potential" ECU fist push | KF (micro) | aodh(10) + dead sphere | GS10 | 4s | **A** | S04 |
| 19 | MAIN TITLE graphic | GFX | title card | — | 2s | C | FX2 |

### ACT ONE — Scenes 3–16 (shots 20–69)

| Sh | Beat | Method | Cond. | GS | Len | Tier | Burst |
|---|---|---|---|---|---|---|---|
| 20 | The feast WS drift | KF (parallax) | estate-great-hall + cian,eamon,riven,nobles | — | 5s | C | S05 |
| 21 | The empty chair MS→ECU push | KF (micro) | estate-great-hall + cian,eamon,riven | — | 6s | C | S05 |
| 22 | Discarded robes WS pan | KF (2D pan) | aodh-chamber + aodh(10) | GS11 | 5s | C | S05 |
| 23 | "…infinite stamina." MCU | KF (dialogue) | aodh(10) + aodh-chamber | — | 4s | B | S05 |
| 24 | The motes CU finger+FX (repeat) | KF→i2v | aodh(10) hand + mote-fx | — | 6s | B | S06 |
| 25 | The idea arriving MCU→wide push | KF (micro) | aodh(10) + aodh-chamber | — | 7s | B | S06 |
| 26 | Into the dream CU→dissolve | KF→i2v | aodh(10) asleep + gem-battery-glow | GS13 | 3s | B | S06 |
| 27 | **Dream chamber WS drift** (schematic born) | KF→i2v | dream-gems-plate + schematic-vision-kit | GS14 | 5s | **A** | S07 |
| 28 | **Woman in Glowing Robes MS orbit** | KF→i2v | woman-glowing(faceless) + dream-plate | GS14 | 6s | **A** | S07 |
| 29 | **Two-rune crystal ECU rack** (schematic) | KF→i2v | schematic-vision-kit + gem-battery-crystal | GS14 | 7s | **A** | S07 |
| 30 | "…the greater the command." MCU→glitch | KF→i2v | woman-glowing + crystal-fx | — | 4s | **A** | S07 |
| 31 | Jolt awake CU snap | KF (micro) | aodh(10) + aodh-chamber | GS13 | 3s | B | S08 |
| 32 | Lamp, quartz, tools MS+insert push | KF→i2v | aodh(10) + aodh-worktable | GS12 | 4s | B | S08 |
| 33 | **WORK MONTAGE** (fail→fail→hold) | KF→i2v | aodh(10) hands + schematic-vision-kit + worktable | GS12 | 10s | **A** | S08 |
| 34 | **Seventh crystal HOLDS** ECU zoom | KF→i2v | gem-battery-crystal + schematic-vision | GS12 | 5s | **A** | S09 |
| 35 | **The reservoir fills** CU finger+FX | KF→i2v | aodh(10) hand + crystal-fx (battery voice) | GS12 | 5s | **A** | S09 |
| 36 | Dawn, one steady glow MCU push | KF (micro) | aodh(10) + aodh-chamber(dawn) + crystal-glow | — | 5s | B | S09 |
| 37 | **The release** MS→WS ceiling wash | KF→i2v | aodh(10) + aodh-chamber + light-wash-fx | — | 5s | **A** | S09 |
| 38 | Cian in the doorway MS | KF | cian, aodh(10) + aodh-chamber | — | 6s | B | S10 |
| 39 | The maxim MCU 2-shot (franchise line) | KF (dialogue) | cian, aodh(10) | — | 8s | B | S10 |
| 40 | Eamon & Riven doorway MS push **RIVEN SEED** | KF (micro) | eamon(7), riven(3) + aodh-chamber | — | 6s | B | S10 |
| 41 | **Horizon motif** WS push (MASTER HORIZON) | CMP | rampart-horizon(day) + cian, aodh(10) | GS47 | 5s | C | S11 |
| 42 | Light beside islands MCU (thesis frame) | KF | aodh(10) + crystal-glow + rampart-horizon | — | 6s | B | S11 |
| 43 | **Match dissolve** — crystal hand ages | KF→i2v | crystal-in-hand + baron-signet | — | 4s | **A** | S11 |
| 44 | **Time-skip montage** (age 11/13/15 + batteries) | KF→i2v | aodh(11/13/15), cian + gem-batteries | GS15a–e | 12s | B | S12 |
| 45 | The road, older Aodh FS track + title card | KF→i2v | aodh(17) + road-to-kungkey | GS15d | 6s | B | S12 |
| 46 | Kung Key gates loom EWS→WS push | 3D | kungkey-gates(day) | GS16 | 5s | B | 3D-b |
| 47 | The Gate Guard MS | KF | gate-guard + kungkey-gates | GS17 | 5s | C | S13 |
| 48 | "Masters Blue and Sorley" MCU | KF (dialogue) | aodh(17), gate-guard | GS17 | 7s | C | S13 |
| 49 | City as workshop WS track | KF→i2v | aodh(17) + kungkey-streets | GS18 | 6s | B | S13 |
| 50 | Artisans mid-craft MS inserts | KF→i2v | kungkey-streets + artisan bg | GS18 | 5s | B | S13 |
| 51 | Arcane residue MCU+FX drift (wild-magic) | KF→i2v | aodh(17) + residue-fx | GS18 | 6s | B | S14 |
| 52 | Lord's Tower over roofs WS tilt up | 3D | lords-tower + apprentice | GS19 | 6s | B | 3D-b |
| 53 | The ascent MS vertical pan | KF→i2v | aodh(17) + lords-tower-stair | GS20 | 6s | B | S14 |
| 54 | Into open air (illusory courtyard) WS reveal | 3D | illusory-courtyard + aodh(17) | GS21 | 5s | B | 3D-c |
| 55 | Master Blue MCU (crystal eye) | KF (micro) | master_blue + illusory-courtyard | GS22 | 5s | B | S14 |
| 56 | Master Sorley MS pan | KF (micro) | sorley + illusory-courtyard | GS23 | 7s | B | S14 |
| 57 | "Your best work." WS stone table | KF | illusory-courtyard + blue,sorley,aodh(17) | GS24 | 5s | C | S15 |
| 58 | The three items MCU downshot push | KF→i2v | three-item-set + stone-table | GS25 | 5s | B | S15 |
| 59 | Dagger & lantern 2× MCU | KF | master_blue + three-item-set | GS26 | 8s | B | S15 |
| 60 | The crystal CU push (recognition) | KF (micro) | master_blue + gem-battery-crystal | GS26 | 6s | B | S15 |
| 61 | **Schematic-vision — gem battery** ECU rack | KF→i2v | schematic-vision-kit + gem-battery-crystal | — | 6s | **A** | S16 |
| 62 | AAh capacity readout MCU+overlay | GFX | litrpg-overlay-kit + aodh(17) | — | 5s | C | FX2 |
| 63 | **"Lux Aeterna."** MS+FX | KF→i2v | aodh(17) + gem-battery + light-sphere-fx | GS28 | 5s | **A** | S16 |
| 64 | "Power five… but through these" CU Blue→2sh | KF (dialogue) | master_blue, aodh(17) | GS29 | 8s | B | S17 |
| 65 | "Titles mean little" MCU push | KF (micro) | aodh(17) | GS29 | 6s | B | S17 |
| 66 | The snap CU Blue's hand | KF (micro) | master_blue hand | GS30 | 2s | B | S17 |
| 67 | **Illusion peels away** WS dissolve/peel | KF→i2v | illusory-courtyard→true-hall peel-fx | GS30 | 4s | **A** | S16 |
| 68 | **The true Enchanter's Wing** WS orbit | 3D | true-hall + apprentices + aodh(17) | GS30 | 5s | **A** | 3D-c |
| 69 | "We craft power." MCU→CU (act-out) | KF (dialogue) | master_blue, aodh(17) + forge-glow | — | 6s | B | S17 |

**[ EYECATCH out — phoenix sigil → rune-circuit → ignites | source: phoenix-sigil-art / FX2 ]**

### ACT TWO — Scenes 17–28 (shots 70–105)

**[ EYECATCH return — same circuit discharging, one spark → thirty | FX2 ]**

| Sh | Beat | Method | Cond. | GS | Len | Tier | Burst |
|---|---|---|---|---|---|---|---|
| 70 | Pre-dawn drill WS→MS push | KF→i2v | practice-yard + aodh(17), master_blue | GS32a | 5s | B | S18 |
| 71 | The correction MS→hits dirt | KF→i2v | aodh(17), master_blue + practice-yard | GS32a | 6s | B | S18 |
| 72 | "Again." CU Aodh (winded) | KF | aodh(17) | — | 4s | C | S18 |
| 73 | **Hammer thunder** MS+ECU hot steel | KF→i2v | forge + sorley, aodh(17) | GS32b | 7s | **A** | S19 |
| 74 | Aodh's dull clunk MCU | KF | aodh(17) + forge | GS32b | 4s | B | S18 |
| 75 | The flawless shield boss MCU | KF | master_blue + shield-boss-prop | GS32c | 7s | B | S19 |
| 76 | Purpose is structure MS+FX (shield hums) | KF→i2v | master_blue + shield-boss + hum-fx | — | 8s | B | S19 |
| 77 | **Dawn: combat — gem-battery grenade** | KF→i2v | aodh(17), master_blue + flash-fx + practice-yard | GS32a | 6s | **A** | S20 |
| 78 | Afternoon: forge — crystal-grade cards | KF→i2v + GFX | aodh, sorley + forge + litrpg-cards (QUARTZ/TOPAZ/AMETHYST) | GS32b | 5s | B | S20 |
| 79 | Evening: enchanting CU rune-work | KF (micro) | aodh hands + rune-fx | GS32c | 5s | B | S20 |
| 80 | Night: five hours' sleep MS drift | KF (parallax) | aodh(17) + quarters | — | 5s | C | S21 |
| 81 | Guild halls series MS (outsider warms) | KF | aodh(17) + guild bg | — | 5s | C | S21 |
| 82 | Physical transformation intercut | KF→i2v | aodh(17→19) morph | GS32f | 4s | B | S20 |
| 83 | A bad day MS drift (three ruined plates) | KF | forge + aodh + ruined-plates | — | 5s | C | S21 |
| 84 | "…started making a system." MCU 2-shot | KF (dialogue) | sorley, aodh + metal-scale-prop | GS33 | 7s | B | S22 |
| 85 | **Schematic-vision — the network** ECU+FX | KF→i2v | metal-scale + schematic-vision-kit(network) | GS33 | 6s | **A** | S22 |
| 86 | The spark CU Aodh | KF (micro) | aodh(18) | GS34 | 3s | B | S22 |
| 87 | **Building the harness** series (echo Sc7) | KF→i2v | aodh + crystal-harness-build + quarters | GS35a–c | 8s | **A** | S23 |
| 88 | **Schematic draws it live** ECU (peak beauty) | KF→i2v | schematic-vision-kit(harness) | GS35d | 5s | **A** | S23 |
| 89 | Masters examine it MS | KF | master_blue, sorley, aodh + harness + apprentices | GS36 | 5s | B | S22 |
| 90 | **The harness pulses** WS→CU push | KF→i2v | crystal-harness-prop + pulse-fx | GS35d | 6s | **A** | S23 |
| 91 | The rooftop WS (city lights) | 3D | rooftop + aodh, sorley | GS37 | 5s | B | 3D-d |
| 92 | Caelan the craftsman MCU Sorley push | KF (micro) | sorley + rooftop | GS38 | 8s | B | S24 |
| 93 | "Let my house rise…" WIDE push to horizon | CMP | rooftop + rampart-horizon(night) + aodh, sorley | GS38/39 | 7s | C | S24 |
| 94 | "A different way of wielding power" MCU→WS | KF | aodh + rooftop + islands | GS39 | 7s | B | S24 |
| 95 | Armor demo WS+FX (drinks the blast) | KF→i2v | aodh(18) + armor + staff-instructor + recirc-fx + true-hall | — | 7s | B | S25 |
| 96 | "You're ready." MCU 2-shot | KF (dialogue) | master_blue, aodh + crowd | GS40 | 8s | B | S25 |
| 97 | The ceremony WS | 3D | main-hall + guild-reps + blue, sorley, aodh(19) | GS41 | 5s | B | 3D-d |
| 98 | The recognition 2-shot→CU push | KF (dialogue) | master_blue, sorley, aodh(19) | GS42 | 7s | B | S25 |
| 99 | **The badge** ECU push-in (hero insert) | KF→i2v | journeyman-badge-prop | GS42/49 | 5s | B | S26 |
| 100 | Packing the arsenal MS+inventory overlay pan | KF (pan) + GFX | aodh(19) + gear + litrpg-inventory + quarters | GS45 | 7s | C | S26 |
| 101 | The signet & the islands MCU→WS window push | CMP | aodh(19) + window + rampart-horizon(night) | GS47 | 8s | C | S26 |
| 102 | "A craftsman of power" CU+badge | KF (micro) | aodh(19) + journeyman-badge | GS48 | 6s | B | S26 |
| 103 | The gates open WS push (dawn) | 3D | kungkey-gates(dawn) + aodh(19) | GS50 | 6s | B | 3D-e |
| 104 | The masters watch WS→road crane (dawn horizon) | CMP/3D | kungkey-wall + blue, sorley + road + rampart-horizon(dawn) | GS50 | 8s | C | 3D-e |
| 105 | Smash to ED | GFX | — | — | 1s | C | — |

**[ ED THEME ]**

### NEXT-EPISODE TAG — Scene 29 (shots 106–109, Ep2 tease)

| Sh | Beat | Method | Cond. | GS | Len | Tier | Burst |
|---|---|---|---|---|---|---|---|
| 106 | Hearth table WS→MS push (4 in silhouette) | KF (parallax) | red-fox-inn + sorcha, realtan, cormac, ciara | — | 4s | C | S27 |
| 107 | "Power five" 2-shot hard cuts | KF | sorcha, realtan / ciara | — | 4s | C | S27 |
| 108 | Quick flashes ECU montage (Fire Dancing tease) | KF→i2v | gem-battery-lux + gems + 30-fireball-fx | — | 4s | B | S27 |
| 109 | Ciara's eyes / title card CU | KF + GFX | ciara + "The Red Fox Inn" title | — | 3s | C | S27 |

---

## 4. BURST SCHEDULE (serial GPU order)

Run in this order; **fresh ComfyUI server per burst**. 3D bursts route to the UE5.8 pipeline (off the diffusion GPU where possible; if same box, run when the diffusion queue is idle).

1. **Plates:** E1 → E2 → E3 → E4 → E5
2. **Designs/FX:** B00a → B00b → FX1 → FX2
3. **3D establishers (long lead, queue early):** 3D-a (sh2) → 3D-b (sh46,52) → 3D-c (sh54,68) → 3D-d (sh91,97) → 3D-e (sh103,104)
4. **Route-B i2v + Route-A stills, in shot bursts:** S01 → S02 → S03 → S04 → … → S27 (each ~3–4 shots; KF stills generated first inside the burst, then their i2v pass)

**Sakuga-A bursts to protect (do not rush, best models/settings):** S03 (Testing eruption/collapse/"Five"), S07 (dream + schematic born), S08–S09 (work montage + first battery), S16 (Lux Aeterna + gem-battery schematic), S19–S20 (crucible), S22–S23 (network + crystal harness). These are the 5 sakuga clusters the whole franchise's FX language is built on.

---

## 5. COUNTS (for GPU-queue sizing)

- **Total shots:** 109 (body 1–105 + tag 106–109).
- **Shots needing a VIDEO clip (i2v, Route B):** **40** → `KF→i2v`.
- **Shots needing a UE5.8 3D establisher (Route C):** **8** (sh 2, 46, 52, 54, 68, 91, 97, 103) — separate pipeline; sh104 is a 3D/composite hybrid.
- **Shots delivered as stills / held-cel / composite / graphic (Route A + CMP + GFX):** **61** → `KF` / `CMP` / `GFX`.
- **Motion-image shots total (i2v + 3D):** **~48**; **still/held shots:** **~61**.
- **Sakuga-A shots:** **22** (the five clusters above).
- **Unique SDXL keyframes to generate:** ~95 (109 shots − ~6 pure-GFX − shot pairs sharing a plate/prop). Plus **15 environment plates** (+ day/night/dawn variants) and **~10 design/prop keyframes** and **3 FX/overlay libraries**.
- **Prereqs before ANY shot burst:** 15 env plates ungenerated (briefed only) + 3 FX libs + ~10 designs. These are the true long pole — size them into the queue first.

---

## 6. CANON / CONTINUITY GUARDS (bake into every prompt)
- Names LOCKED: **Ciara** (not Kim), **Réaltán** (not Star), **Cormac** (not Scott), **Sorley** (not Sara), **Kung Key** kept. **Áinfean & Maeve Vex do NOT appear in Ep1.**
- Stats NEVER softened: **Power 5 / Capacity Legendary / Aptitude SSS / Stamina Infinite.**
- Aodh ages 10→19 across the ep — hold copper-short hair + amber eyes; robes(ceremonial)→travel→apprentice-work→journeyman. Lock to seed 3003.
- Magic color rules: gem batteries glow **blue**; Obsidian Sphere pulses **violet-black**; schematic-vision = **blue line-art**. Rendered as engineering, not sparkle.
- Woman in Glowing Robes: face never resolves; unnamed — do not assign identity.
- Schematic-vision & litrpg overlays are **separate alpha-EXR passes** comped on top (never baked per-shot) — this is the show's visual signature.
