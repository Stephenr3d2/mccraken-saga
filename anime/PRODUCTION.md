# ANIME PRODUCTION — *The Clever Baron* (Season 1) — build/handoff/start spec

*The master production doc that makes the anime track **render-ready, EXR-ready, handoff-ready, and startable**. Ties together the sheets (character/env/shot), the scripts, and a canonical technical + EXR pipeline so the generation/asset agent (or Stephen at the box) can start producing frames the moment ComfyUI is up. Sources of truth: `CORE.md` §7 (toolchain), `CANON.md` (names/continuity), `season1-episode-map.md` (episode plan). Written 2026-07-02.*

---

## 0. Where the anime stands (inventory)

| Layer | Asset | Path | Status |
|---|---|---|---|
| **Character sheets** | Aodh / Eamon / Riven (v2, 4 each) | `visual-dev/character-sheets/*.png` | DONE (locked seeds Aodh 3003 / Eamon 2002 / Riven 1003) |
| **Roster (rest of cast)** | Ciara, Réaltán, Cormac, Sorcha, twins, Blue, Sorley, Gorlak, Archmage… | `visual-dev/scripts/gen_roster_sheets.py` | SCRIPTED, not generated (needs ComfyUI) |
| **Environment sheets** | key locations | `visual-dev/environments/src/environment-briefs.md` (+ `gen_environments.py`) | BRIEFED, not generated (needs ComfyUI) |
| **Episode map** | all 12 eps | `anime/src/season1-episode-map.md` | DONE |
| **Scripts (teleplay)** | Ep1, Ep2 | `anime/src/ep0{1,2}-script.md` | DONE; Ep3–12 pending |
| **Storyboard** | Ep1 | `anime/video/src/ep01-storyboard.md` | DONE; Ep2+ pending |
| **Shot list + gen specs** | Ep1 (50 shots, Route A/B/C, prompts) | `anime/video/src/ep01-shotlist-genspecs.md` | DONE; Ep2+ pending |
| **Score cues** | Ep1, Ep2 | `anime/audio/src/ep0{1,2}-score-cues.md` | DONE; Ep3+ pending |
| **OP/ED concepts** | 3 OP + 2 ED + leitmotif | `anime/audio/src/op-ed-concepts.md` | DONE — ⚠ Book 2/3 titles wrong (see §8) |

**Blocked on one thing only:** ComfyUI (port 8188) must be **running** for any generation. All *writing/spec* layers proceed without it.

---

## 1. Master technical standard (the EXR-ready core)

Everything renders to a **linear-light EXR frame sequence** as the interchange/intermediate, then grades + assembles to delivery. This is what "EXR ready" means for handoff: the compositor/editor consumes EXR, not baked MP4s.

- **Aspect / resolution:** 16:9. **Base gen 1280×720 @ 24 fps** (matches Ep1 genspecs / RX 9060 XT 16 GB budget) → **upscale to 1920×1080** delivery (optional 3840×2160 master for OP/ED + key hero shots).
- **Frame rate:** 24 fps throughout. i2v clips generated at 24 fps or interpolated up (RIFE/FILM) to 24.
- **Interchange format:** **OpenEXR, 16-bit half-float, PIZ compression, scene-linear (ACEScg working space).** One EXR **per frame**, zero-padded frame sequences.
- **Color pipeline:** gen output (sRGB/Rec.709) → convert to **ACEScg linear** on ingest → grade in linear → **ACES Rec.709 ODT** to delivery. Keep a single OCIO config for the whole show so Route A/B/C shots match.
- **Alpha:** hold a straight-alpha EXR for any element needing compositing (FX overlays, title cards, sigils, the gem-battery "schematic-vision" layer).
- **Delivery masters:** ProRes 4444 (grade master) + H.264/H.265 (review). Audio 48 kHz/24-bit stems (dialogue / music / SFX) laid back at edit.
- **Signature FX layer:** the gem-battery **rune-circuit "schematic-vision"** and the phoenix sigil are rendered as **separate alpha EXR passes** (comp on top), so they read consistently across all three routes — this is the show's visual signature and must not be baked per-shot.

---

## 2. Folder + naming convention (handoff contract)

So generated frames land where the editor/compositor expects. Create under `anime/`:

```
anime/
  render/
    ep01/
      sh001/                     # one folder per shot
        raw/                     # gen output (png/mp4) as delivered by the route
        exr/  sh001.####.exr     # ingested linear EXR sequence (the interchange)
        fx/   sh001_fx.####.exr  # straight-alpha FX/sigil pass (if any)
        comp/ sh001_comp.####.exr# graded/composited result
      _audio/                    # per-ep music/SFX/dialogue stems
      ep01_edit.md               # editorial order + timings (from the shot list)
    ep02/ …
```

**Shot ID = `epNN_shSSS`** (e.g., `ep01_sh028` = Ep1 "Lux Aeterna" activation). Frame numbers zero-padded to 4 (`.0001.exr`). This ID is the join key across shot list ↔ score cue ↔ render ↔ edit.

---

## 3. Per-route output contract (all routes → EXR)

| Route | Tool (CORE §7) | Native output | → EXR ingest step |
|---|---|---|---|
| **A** — stills + micro-motion | SDXL / animagineXL (ComfyUI) | PNG still (+ subtle 2D motion/parallax) | still → hold or 2D-anim → per-frame EXR (sRGB→ACEScg) |
| **B** — image-to-video | Wan 2.2 / LTX-2 / HunyuanVideo (ComfyUI) | short MP4/PNG seq | decode → per-frame EXR; interp to 24 fps if needed |
| **C** — 3D cinematic | Unreal Engine 5.8 | Movie Render Queue | **render straight to EXR** (multi-pass: beauty + depth + cryptomatte) |

Route C should export **multi-pass EXR** (beauty, depth/Z, cryptomatte, and an FX/emissive pass for rune-glow) so establishing shots grade and comp cleanly with the 2D routes.

---

## 4. Per-episode pipeline (the checklist each episode walks)

1. **Teleplay** (`anime/src/epNN-script.md`) ✅ Ep1–2
2. **Storyboard** (`anime/video/src/epNN-storyboard.md`) ✅ Ep1
3. **Shot list + gen specs** (`anime/video/src/epNN-shotlist-genspecs.md`) ✅ Ep1 — per-shot: route, prompt/asset, duration, res, fps
4. **Score cues** (`anime/audio/src/epNN-score-cues.md`) ✅ Ep1–2
5. **Generate** (ComfyUI up): Route C first (slow UE builds), then Route B i2v (needs Route A stills as inputs), then Route A batch — per the workflow-priority in `ep01-shotlist-genspecs.md` §"Generation Workflow"
6. **Upscale / interpolate** → 1080p, 24 fps
7. **Ingest → EXR** (linear ACEScg) per §1–3
8. **FX/sigil comp pass** (schematic-vision + phoenix, alpha EXR)
9. **Grade** (ACES ODT) → comp EXR
10. **Music/SFX** from ACE-Step prompts in the score-cue sheets (ComfyUI music) + ElevenLabs VO
11. **Edit/assemble** to `epNN_edit.md` order → delivery masters (§1)

---

## 5. Ep1 render manifest (render-ready sheet)

The 50 Ep1 shots in `ep01-shotlist-genspecs.md` become the render queue. Summary by route (full per-shot specs live in that file — this is the manifest/status layer):

| Shot ID | Scene | Route | Dur | EXR out | Status |
|---|---|---|---|---|---|
| ep01_sh001 | Obsidian Sphere pulse | B | 3s | `render/ep01/sh001/exr/` | queued |
| ep01_sh002 | Courtyard ceremony (est.) | C | 4s | multi-pass EXR | queued |
| ep01_sh003 | Aodh at threshold (CU) | A | 2s | hold→EXR | queued |
| ep01_sh004 | Hand→sphere, light erupts | B | 3s | +fx pass | queued |
| … | *(sh005–sh050 per genspec file)* | A/B/C | — | — | queued |
| **Totals** | **50 shots** | A×22 / B×22 / C×6 | ~21 min | — | **0 rendered (ComfyUI down)** |

Est. compute once ComfyUI is up (from genspec): Route A ~8–10 min, Route B ~25–35 min, Route C ~45–60 min — parallelizable across GPU queues.

---

## 6. START procedure (how to actually begin)

**Trigger:** ComfyUI running on `127.0.0.1:8188` (check: `curl -s http://127.0.0.1:8188/system_stats`).

Then, in order:
1. **Character roster:** `"D:\ComfyUI (1)\standalone-env\python.exe" "D:\Clever  Baaron\story-forge\visual-dev\scripts\gen_roster_sheets.py"` → fills `visual-dev/character-sheets/` for the full cast (locks the design refs the shots depend on).
2. **Environments:** `…\visual-dev\scripts\gen_environments.py` → key locations from `environment-briefs.md`.
3. **Ep1 Route C** (UE 5.8, longest lead): build the 6 establishing sets, render to multi-pass EXR.
4. **Ep1 Route A** batch (SDXL stills) → **Route B** i2v (uses the Route A stills as inputs).
5. **Ingest → EXR → FX → grade → edit** per §1–4; **music** from the ACE-Step prompts in `ep01-score-cues.md`; **VO** via ElevenLabs.
6. Assemble Ep1; then Ep2 (needs its storyboard + shot list written first — see §7).

**If ComfyUI stays down:** everything in §7 "writing" continues; only generation waits.

---

## 7. Task breakdown for handoff (who does what)

- **`asset-pipeline` agent (generation; needs ComfyUI):** owns §6 — roster + env sheets, Ep1 Route A/B/C generation, EXR ingest/comp/grade, music/VO gen, edit. This is the "start producing" agent.
- **`anime-scripter` agent (writing; no ComfyUI):** Ep2 **storyboard** + **shot-list/genspec** (Ep2 script + score cues already exist), then Ep3→Ep12 teleplay + storyboard + shot list + score cues, following the Ep1 template + `season1-episode-map.md`.
- **`canon-keeper`:** the op-ed title fix (§8) + lock the Archmage name; keeps `CANON.md` authoritative for all names the shot prompts use.

**Parallelism:** writing (scripter) and generation (asset-pipeline) run concurrently on different folders over read-only `CANON.md`. Do §8 title-fix before OP/ED music renders.

---

## 8. Continuity guards for generation

- **Names in prompts must match `CANON.md`:** Ciara (not Kim), Réaltán "Frostweaver" (not Star), Cormac (not Scott), Ruaidhrí/Tiernan (not Tarrel/Larrel/Terry/Randy), Sorley (not Sara), King **Rael Valerius**, **Archon** (not Earl). The Dark Elf Archmage stays **"the Archmage of Darkelf Hollow"** until the name is user-locked (CANON §7.9 — do not bake a name into art before then).
- **⚠ `op-ed-concepts.md` fix (owned by `canon-keeper`):** it labels Book 2 "The Drowned Crown" and Book 3 "The Iron Throne" — WRONG (correct: *The Shadow of the Floating Isles*, *The Blade and the Crown*; "Iron Throne" is a GoT hazard). Fix the leitmotif Book 2/3 rows before any OP/ED art or music that references sequel branding.
- **Design continuity:** aging progressions, palette, and magic-color rules in `ep01-shotlist-genspecs.md` §"Notes for Production" are the show bible for look — carry them to every episode.
```
```
