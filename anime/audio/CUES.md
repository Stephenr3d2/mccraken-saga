# CUES.md — voice render params (reproducibility ledger)

*Every kept take's generation params + edit commands live here so the stem is a reproducible build artifact. Registry of voice IDs: `VOICES.md`. Creative direction: `src/voice-direction.md`.*

**STATUS: BLOCKED 2026-07-02** — `ELEVENLABS_API_KEY` not set; no takes rendered. This file pre-stages the render recipe so the sample pass is one command each once the key is present.

## Global ElevenLabs settings (from voice-direction.md §0)
- Model: `eleven_multilingual_v2` (accent-flexible for the light Gaelic lilt).
- Stability: 0.5–0.7 for authority/narration; 0.3–0.45 for emotional/combat beats.
- Similarity: 0.75+ (hold the locked voice).
- Style: modest except where noted.
- Generate 2–3 takes per hero line; keep the best.
- Output stems: 48 kHz / 24-bit WAV, named `<character>.wav` under `render/voice-tests/`.

## Sample lines to render (canon, per bible §1–3)
| Label (filename stem) | Sample line | Stability | Notes |
|---|---|---|---|
| aodh | "I'm never the strongest man in the room. But give me the right moment, and I'll always be the cleverest." | 0.6 | adult narrator register |
| eamon | "Grandfather gave up our whole barony for *this*, and everyone thought he was a fool." | 0.5 | bright |
| riven | "I'm going to be a knight. A real one. Not a garden one." | 0.45 | clipped, certain |
| cian | "By every rune I've ever cut. *Look* at it." | 0.6 | controlled baritone |
| niamh | "One of you at least came back the right size. Where is your sister?" | 0.5 | warm |
| king-rael | "Rise, Archon of the Floating Isles. First of your kind." | 0.65 | earned authority |
| blue | "You may have skill, Baron McCracken — but titles mean little in this workshop." | 0.6 | stern |
| sorley | "Every piece of steel has a voice. When you strike it, it tells you if it's ready." | 0.5 | warm/rough |
| ciara | "I'm the wall. When it gets dangerous, I stand between the enemy and all of you." | 0.5 | grounded |
| gorlak | "I built a city to eat your magic. And you fed it your magic until it burst." | 0.4 | + pitch/formant/gravel edit |
| ch16-lieutenant | *(no canon single line — hold; render a neutral menace line only on request)* | 0.4 | + detune-layer edit |
| archmage | "You *stored* even this. You had nothing to spend and you spent it anyway." | 0.55 | EPITHET ONLY; + light reverb edit |

## Post-processing (ffmpeg, antagonists) — apply after render, log final command per kept take
- Gorlak: pitch/formant down + gravel, e.g. `asetrate/atempo` + light distortion (tune on audition).
- Ch16 lieutenant: layered detuned copy mixed under dry take.
- Archmage: faint reverb tail (`aecho`/convolution), name never in filename.

*(No commands logged yet — nothing rendered.)*
