# VOICES.md — F5-TTS voice registry (The Clever Baron / McCracken Saga)

*One locked reference clip per character for cross-episode continuity. Source of creative truth: `audio/src/voice-direction.md`. Name facts: `story-forge/CANON.md`.*

**ENGINE: F5-TTS (local, ComfyUI).** Voice cloning from a short reference clip — no cloud/ElevenLabs, no API key. Installed 2026-07-02 into `D:\ComfyUI (1)\ComfyUI\custom_nodes\ComfyUI-F5-TTS`; weights `F5TTS_v1_Base` (model `F5v1`) + `vocos` vocoder. Install/quirks logged in `D:\models\SETUP-LOG.md`.

**How F5-TTS casting works (different from ElevenLabs):** there is no "voice ID". Each character's voice is defined by a **reference audio clip** (5-15s clean speech, WAV) plus a **matching transcript** (a `.txt` of the same base name). F5-TTS clones the timbre/prosody of that clip for every line. So the registry key per character is a **reference clip**, not an ID. Change the clip = change the voice; freeze the clip to freeze the voice for the season.

**STATUS: pipeline VALIDATED, casting is PLACEHOLDER.** The engine renders clean speech end-to-end (see proof renders below). But there are no voice-actor / character reference recordings yet, so real casting is not done. The 3 principals below were rendered with F5-TTS's **bundled generic English example clips** as stand-ins — they prove the pipeline and give distinct-sounding drafts, but they are NOT the intended character voices. Everyone else is PENDING a reference clip. **Nothing here is locked.** Stephen reviews and swaps references before any voice is frozen.

## Reference-clip conventions
- Real per-character refs go in `anime/audio/refs/<character>.wav` (+ `<character>.txt` with the exact words spoken). Keep them 5-15s, mono, clean (no music/noise).
- To use a ref in ComfyUI, copy the `.wav`+`.txt` pair into `D:\ComfyUI (1)\ComfyUI\input\F5-TTS\` and pick it in the `F5-TTS Audio` node's `sample` field.
- Placeholder clips currently staged in the input folder: `F5TTS_test_en_1_ref_short.wav` (normal), `.deep.wav` (deep male), `.chipmunk.wav` (high/young) — the only local references available without downloading a voice pack.

## Principals

| Character | Target (from bible) | Reference clip (status) | Proof render |
|---|---|---|---|
| **Aodh** (lead + narrator) | Warm mid-tenor, dry-witted, reflective; ages 10→35. Doubles as narrator — long-form warmth. | `bundled .deep.wav` — **PLACEHOLDER-FOR-REVIEW** (deep male stand-in; needs real warm mid-tenor clip) | `render/voice-tests/aodh.wav` (12.1s) |
| **Eamon** | Earnest, bright, eager → scout-captain steadiness; 7→adult | `bundled normal .wav` — **PLACEHOLDER-FOR-REVIEW** | `render/voice-tests/eamon.wav` (7.5s) |
| **Riven** | Fierce, blunt, low-for-her-age; 3→15; refuses softness | `bundled .chipmunk.wav` — **PLACEHOLDER-FOR-REVIEW** (young/high stand-in; target is LOW for her age — needs a firm low-girl clip) | `render/voice-tests/riven.wav` (3.1s) |
| **Cian** (father) | Precise controlled baritone; soldier's economy; 40s | **PENDING** — needs baritone reference clip | PENDING |
| **Niamh** (mother) | Warm, quick, radiant; maternal sharpness; 40s | **PENDING** — needs warm-female reference clip | PENDING |
| **King Rael** | Young king, grief-forged, plain-spoken; ~20→24 | **PENDING** — needs measured young-male reference clip | PENDING |

## Kung Key / party (in scope: Blue, Sorley, Ciara)

| Character | Target | Reference clip (status) | Proof render |
|---|---|---|---|
| **Master Blue** | Low, resonant female; stern, formidable, fair | **PENDING** — needs deep-female reference clip | PENDING |
| **Master Sorley** | Wiry, warm, rough; forge-dancer's ease | **PENDING** — needs warm rough-male reference clip | PENDING |
| **Ciara** | Guarded, soft-spoken for her size; scarred | **PENDING** — needs grounded soft-female reference clip | PENDING |

## Antagonists (in scope: Gorlak, Ch16 lieutenant, the Archmage — EPITHET ONLY)

| Character | Target | Reference clip (status) | Proof render |
|---|---|---|---|
| **Gorlak Skullsplitter** | Vast, guttural orc; slow menace | **PENDING** — deep-male reference clip → ffmpeg pitch/formant down + gravel (edit step, logged in CUES.md) | PENDING |
| **Ch16 lieutenant** (dragon-blooded sorcerer) | Grey, whispering, shadow-wreathed; layered/detuned | **PENDING** — breathy low-male reference clip → detune-layer in edit | PENDING |
| **The Archmage** (Darkelf Hollow — EPITHET ONLY; name pending CANON §7.9) | Cold, elegant, precise female; soft but carrying; faint unearthly reverb | **PENDING** — cool precise-female reference clip → light reverb in edit | PENDING |

## Rules
- Never render a character's line with an unregistered reference clip. Placeholders above are explicitly flagged PLACEHOLDER-FOR-REVIEW and are not locked.
- Once Stephen approves a reference clip, replace the placeholder/PENDING with the frozen `anime/audio/refs/<character>.wav` path; that clip is then the season's locked voice.
- Antagonist processing (pitch/formant/gravel/reverb) is an **ffmpeg edit step**, logged in CUES.md — not a different reference clip.
- The Archmage's name (Áinfean vs. Geasa etc.) is UNLOCKED (CANON §7.9). Keep filenames/labels as `archmage` only.

## How to re-render a line (F5-TTS)
1. Start ComfyUI headless on 8188 (see `comfyui-server` skill) — only when the GPU is free (single-GPU box; never run alongside image/video gen).
2. Ensure the character's `<ref>.wav`+`<ref>.txt` are in `D:\ComfyUI (1)\ComfyUI\input\F5-TTS\`.
3. Queue an `F5TTSAudio` graph: `sample`=`F5-TTS\<ref>.wav`, `speech`=the line, `model`=`F5v1`, `model_type`=`F5TTS_v1_Base`, `vocoder`=`vocos`, `seed`=fixed for reproducibility → `SaveAudio` (FLAC). Exact params per line live in `CUES.md`.
4. Convert to WAV: `ffmpeg -y -i in.flac -ar 24000 -sample_fmt s16 out.wav` (F5-TTS native rate is 24 kHz).
