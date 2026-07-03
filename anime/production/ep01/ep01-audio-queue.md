# EP1 "Power: Five" — AUDIO / MUSIC GENERATION QUEUE (ACE-Step + SFX)

*Planning pass — NON-GPU. The queue the audio GPU stage (ComfyUI ACE-Step, local) runs later, serially. TTS/VO is in `ep01-vo-script.md` (separate; engine switching ElevenLabs → local ComfyUI TTS).*

**Source of truth:** `anime/audio/src/ep01-score-cues.md` (CUE-01…CUE-15, full prompts + timings) · `anime/audio/src/op-ed-concepts.md` (OP/ED). Route all cues + OP/ED to **ACE-Step (local ComfyUI)** per pipeline. Leitmotif: **"The Triune Seed"** (Root–m3–P5–Tritone).

**Burst rule:** ~4 generations per fresh ACE-Step server; restart between bursts. Music and VO do NOT run concurrently with the visual GPU queue (one GPU — serialize).

---

## 1. SCORE CUES (15) — generation queue

Target lengths are the scene's on-picture duration; generate ~10–15s longer for crossfade headroom (all cues crossfade 2–3s unless noted). Full key-beat breakdowns live in the score-cue sheet — prompts reproduced verbatim below for the generator.

### Burst A-CUE1 — CUE-01 → CUE-04
**CUE-01 "The Obsidian Ceremony"** · cold open, sphere approach · **~1:30** · 80 BPM · C major
```
orchestral-ceremonial, 80 BPM, C major with chromatic-mystery, sustained-strings-pads,
harp-glissandos-ascending, wordless-choir-hum, bells-and-chimes-soft,
crystalline-synth-arpeggio, processional-slow-tempo, reverent-weight,
anticipation-building-tension, magical-sphere-energy, anime-cold-open-establish
```
**CUE-02 "The Golden Eruption"** · the cast, awe · **~1:15** · 80→90 BPM accel · C major
```
orchestral-triumph-bright, 80-90 BPM accelerando, C major ascending-runs,
full-string-swell-violins-soaring, harp-rapid-arpeggios-rising, bright-woodwinds-flutes,
crystalline-bells-cascade, choir-wordless-awe, synth-swells-sphere-energy,
magical-eruption-golden-light, anime-moment-of-glory-before-fall
```
**CUE-03 "The Inversion" — CENTERPIECE / stat reveal / Triune Seed DEBUT** · **~0:45 + drone tail** · 80→0 BPM · E major tritone-shift · SILENCE is a tool
```
orchestral-inversion-paradox, 80 BPM → halt to silence, E major tritone-shift,
dissonant-string-tremolo-descending, triune-seed-motif-glitchy-hybrid,
clarinet-flute-fragmentation, synth-bursts-and-artifacting, low-brass-ominous,
reversed-sphere-sound-effect, granular-synth-textures, eerie-drone-final-hold,
HIGH-CLERIC-PRONOUNCEMENT-EMPHASIS, anime-stat-reveal-paradox-centerpiece,
shock-and-foreshadowing, felt-by-all-audience-characters
```
**CUE-04 "Solitude at Midnight"** · chamber, obsessive work · **~1:15** · 110 BPM · A minor
```
minimalist-driven-obsessive, 110 BPM, A minor, sparse-harp-fast-fingerpicked,
ambient-drones-soft-unresolved, string-pizzicatos-tool-strikes, electronic-pulse-heartbeat,
sparse-woodwind-whispers, nocturnal-isolation-tone, desperate-creativity,
hands-working-in-firelight, anime-midnight-invention-montage
```

### Burst A-CUE2 — CUE-05 → CUE-08
**CUE-05 "The Dream Vision"** · dream, Woman in Glowing Robes · **~0:45** · 70 BPM · E major floating
```
ethereal-dream-sequence, 70 BPM, E major floating-unresolved, reverb-drenched-synth-pads,
wordless-female-vocal-whispered-layered, crystalline-bells-and-chimes-spaced,
sparse-string-swells-gentle, glitch-artifacts-dream-boundary, alien-yet-right-feeling,
mysterious-inspiration-channeling, anime-dream-sequence-otherworldly-wisdom
```
**CUE-06 "The First Battery Glows"** · eureka, hope · **~1:00** · 90 BPM · G major *(BORN: the gem-battery "voice" — crystalline pad + bell per cast, detune-drop when spent)*
```
quiet-triumphant-eureka, 90 BPM, G major, fingerstyle-acoustic-guitar-warm,
soft-synth-chord-glow, crystalline-bell-tone-sustained, ambient-strings-gentle,
electronic-harmonic-overtones-hum, hope-rising-tone, personal-victory-intimate,
gem-battery-first-success, anime-breakthrough-quiet-moment-in-darkness
```
**CUE-07 "Seven Years Pass"** · growth montage · **~4:00** (longest cue — trimmable for slot) · 100 BPM · D major · bright Triune Seed callbacks
```
time-lapse-montage-growth, 100 BPM, D major, fingerstyle-guitar-foundation,
soft-strings-rising-gradually, bright-woodwinds-flute-oboe, electronic-pulses-cuts,
triune-seed-callbacks-bright-major, accumulation-of-skill-tone, anticipation-building,
seven-year-passage-compressed, anime-training-montage-progression-fantasy,
each-cut-marked-by-pulse, visual-rhythm-sync
```
**CUE-08 "Arrival at the Gates"** · Kung Key gates · **~0:45** · 100 BPM · D major
```
arrival-threshold-awe, 100 BPM, D major, orchestral-swell-strings-french-horns,
harp-glissando-ascending, metallic-percussion-distant-gongs, synth-pads-city-energy,
pizzicato-strings-formality, anticipatory-energized-tone, destiny-weight,
anime-arrival-at-guild-city-threshold, grandeur-mixed-with-apprehension
```

### Burst A-CUE3 — CUE-09 → CUE-12
**CUE-09 "Through Kung Key's Streets"** · living workshop · **~1:15** · 120 BPM · G major
```
bustling-artisan-city, 120 BPM, G major, layered-metallic-percussion-collage,
bright-acoustic-guitar-walking, energetic-woodwinds-flutes, wonder-strings-soft,
synth-pulses-arcane-residue, sensory-overload-organized, living-breathing-workshop,
anime-city-exploration-montage, craftsmanship-all-around
```
**CUE-10 "The Enchanter's Wing — Illusion Revealed"** · masters, act break · **~1:15** · 85 BPM · C major
```
enchanter-wing-formality-warmth, 85 BPM, C major, sustained-strings-wisdom-gravitas,
harp-illusion-ethereal, glowing-synth-note-blue-eye, church-bell-respect-formal,
metallic-percussion-sorley-forge, woodwind-whispers-magic-space, noble-clear-truthful,
anime-master-introduction-apprentice-threshold, illusory-courtyard-wonder
```
**CUE-11 "The Crucible — Training Montage"** · **~3:00** (2nd longest — trimmable) · 130 BPM · A minor · fragmented Triune Seed
```
training-montage-crucible, 130 BPM, A minor, driving-rhythm-section,
low-strings-pizzicato-effort, bright-guitar-riffs-clarity, woodwind-bursts-victory,
layered-synth-obsessive-focus, triune-seed-fragmented-clarinet-potential,
hammer-strike-sync-percussion, brutal-beautiful-forging-hero, failures-as-steps,
anime-training-arc-montage, physical-transformation-visual-arc
```
**CUE-12 "The Crystal Harness Breakthrough"** · **~0:45** · 100→120 BPM · D major · **FULL bright Triune Seed (first complete play)**
```
eureka-breakthrough-innovation, 100-120 BPM accelerando, D major ascending-strings,
harp-arpeggios-crystal-arrangement, electronic-arpeggios-modern-innovation,
triune-seed-motif-clear-major-key-bright, clarinet-flute-lead-full-harmony,
chiming-bell-tone-completion, insight-building-energy, apprentice-becoming-master,
anime-breakthrough-moment-genius-emerges
```

### Burst A-CUE4 — CUE-13 → CUE-15
**CUE-13 "The Rooftop Reflection"** · legacy · **~0:45** · 75 BPM · E minor · SILENCE tool
```
rooftop-reflection-legacy, 75 BPM, E minor, solo-cello-wisdom-voice,
sparse-guitar-starlight-simplicity, ambient-strings-pad-night-sky, soft-brass-nobility,
wordless-male-vocal-hum-grandfather-presence, crystalline-chimes-stars,
contemplative-warm-heavy-with-meaning, wisdom-passed-down-lineage,
anime-mentor-moment-of-understanding, tower-roof-dusk-scene
```
**CUE-14 "The Journeyman Trial — Ceremony"** · **~1:30** · 90 BPM · D major · full-orchestration Triune Seed
```
journeyman-ceremony-formal, 90 BPM, D major, full-orchestral-ensemble-strings-brass-woodwinds,
processional-rhythm-snare-drum, triune-seed-motif-full-orchestration-all-voices,
church-bells-ritual-formality, harp-gleaming-badge, organ-chord-authority-completion,
proud-transformative-rite-of-passage, official-threshold-crossed,
anime-ceremony-formal-recognition, guild-hall-assembly
```
**CUE-15 "Aodh's Vigil — The Window to Destiny"** · end card · **~2:00** · 85 BPM · G major · gentle bright Triune Seed + Islands "destiny" color
```
end-card-vigil-resolve, 85 BPM, G major, sparse-acoustic-guitar-soft,
ambient-strings-island-distance, triune-seed-motif-gentle-major-bright-flute,
synth-pads-vast-night-sky, soft-choir-hum-internal-voice-resolve,
final-orchestral-swell-epic-scope, bells-marking-islands, meditation-resolute-tone,
destiny-calling-clarity-achieved, internal-narration-throughout, anime-end-card-hook,
personal-journey-begins-from-city-to-islands
```

---

## 2. OP / ED SONGS — hand off as MUSIC-VIDEO jobs (per music-video-production skill)

Full-length track (generate ~2:00, cut to 90s TV edit) via ACE-Step; the OP/ED are also picture jobs (imagery evolves mid-season — Ep1 is the debut).

| Job | Track | Length | Genre / Tempo / Key | ACE-Step prompt | Picture job |
|---|---|---|---|---|---|
| **OP-EP1** | **"The Ascendant Spark"** (recommended OP-1) | 90s TV cut | Celtic-Punk Rock / 170 BPM / D major | see below | 89–90s OP sequence — spoils TONE not plot; gem-battery/phoenix/sibling silhouettes; title over final image |
| **ED-EP1** | **"Whispers in the Gem"** (recommended ED-1) | 90s TV cut | Ambient Folk / 60 BPM / A minor | see below | ED — single-concept decompress: Aodh alone at night, islands sleeping, fade to black |

**OP ACE-Step prompt:**
```
celtic-punk-rock, 170 BPM, D major, distorted-electric-guitars,
fiddles-bright-arpeggios, bodhran-driving-rhythm, synth-bass-glitchy,
high-energy-explosive, soaring-vocals, power-chords, anthemic-hook,
phoenix-motif-ascending, digital-glitch-finale, anime-opening-shonen-energy,
visually-kinetic-cuts-of-craftsmanship-and-siblings, title-card-emphasis
```
**ED ACE-Step prompt:**
```
minimalist-ambient-folk, 60 BPM, A minor, fingerstyle-acoustic-guitar-ostinato,
breathy-intimate-vocals, rain-wind-ambient-sounds, analog-synth-pad-breathing,
minimal-percussion-or-none, meditative-contemplative-tone, soft-emotional-vocals,
nocturnal-introspective-mood, acceptance-and-reframing-lyrics, lonely-peaceful,
visually-solitude-night-scenes-islands-sleeping, fade-to-black-ambient-outro,
anime-ending-introspective-intimate-tone
```
*⚠ Continuity: `op-ed-concepts.md` mislabels Book 2/3 leitmotif titles — irrelevant to Ep1 OP/ED audio, but do NOT let sequel-branding text bleed into the OP picture. (Canon-keeper's fix, tracked in PRODUCTION.md §8.)*

---

## 3. EYECATCH STINGS (2) — short ACE-Step jobs

| Job | Placement | Length | Prompt |
|---|---|---|---|
| **EYE-OUT** | after sh69 (act break) — phoenix sigil assembles as rune-circuit, then ignites | ~8s | `short-sting, D major, triune-seed-stab, single-bell-to-power-chord, rune-circuit-assembling-then-igniting, bright-litrpg, anime-eyecatch-out` |
| **EYE-RET** | act-two return — same circuit discharging, one spark → thirty | ~8s | `short-sting, D major, ascending-arpeggio-burst, spark-multiplying-thirty, synth-glitch-to-orchestral-hit, anime-eyecatch-return` |

---

## 4. SFX LIST (design/foley — source or generate per SFX pipeline)

Grouped by the signature systems that recur all season. **Bold = franchise-signature SFX born this episode; keep consistent.**

**Gem-battery / magic (BORN here — the sonic signature):**
- **Gem-battery cast** — crystalline pad + single bell tone per "Lux"; **detune-drop when a crystal is spent** (sh 24, 28, 33, 35, 63, 77, 108).
- **Sphere charge / eruption** — golden swell + light-trail whoosh (sh 10–11).
- **Sphere implosion** — **reversed crystal tone** (the CUE-03 signature; sh 13).
- Schematic-vision materialize — soft digital shimmer / line-draw ticks (sh 27, 29, 61, 85, 88).
- Battery discharge / light-wash — airy release (sh 37).
- Shield hum — deep resonant frequency that "vibrates the lamplight" (sh 76).
- Armor drinks blast — impact + recirculating-energy whoosh (sh 95).
- Harness pulse — sequential water-drip-to-bell cascade (sh 90).
- Thirty-fireball bloom (tease) — layered ignition swarm (sh 108).

**Ceremony / world:**
- Ceremonial ambience — courtyard hush, distant birds, cloth (sh 1–9).
- Collective gasp / held breath (sh 12, 14).
- Feast murmur that dies on "five" (sh 20).

**Kung Key / forge:**
- **Anvil hammer-on-steel** — clear ringing "ready" tone vs. dull "clunk" (sh 73–74; forge beats).
- Living-workshop collage — overlapping hammers, forge-crackle, clockwork loom, glassblowing, grindstone sparks (sh 49–50).
- Illusion peel — "burned film" crackle/whoosh on the dissolve (sh 67).
- City-gate groan (open/close) (sh 46, 103).

**Foley / intimate:**
- Rune-inscribing tool scratch (sh 32–35, 79).
- Pack/inventory clinks; wax seal press; lamp snuff (sh 100, 42-equiv).
- Wooden-sword whiff + body-hits-dirt (sh 70–72).
- Signet-ring turn; badge pin (sh 99, 102).

---

## 5. COUNTS (for audio GPU-queue sizing)
- **Score cues:** **15** (CUE-01…CUE-15) → 4 ACE-Step bursts.
- **Songs (music-video jobs):** **2** (OP "The Ascendant Spark", ED "Whispers in the Gem").
- **Eyecatch stings:** **2**.
- **Total music generations:** **19** (15 cues + 2 songs + 2 stings).
- **SFX cues to source/design:** ~30 (≈10 franchise-signature born here).
- **Longest cues (trim targets for the 24-min slot):** CUE-07 (4:00) + CUE-11 (3:00) — trim ~1:45 combined; see edit timeline.
