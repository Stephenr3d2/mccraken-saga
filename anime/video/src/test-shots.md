# Episode 1: Test Shots — Proof-of-Concept Pipeline Validation
## Three Critical Shots to Generate First (One Per Route)

---

## OVERVIEW

Before proceeding to full Episode 1 production, generate these three test shots in parallel to validate the generation pipeline:

1. **Route A test:** Validates SDXL character generation and dialogue staging
2. **Route B test:** Validates i2v motion, magical effects, and light simulation
3. **Route C test:** Validates UE 5.8 3D cinematic rendering and landscape scope

Each shot is self-contained and immediately recognizable as success or failure.

---

## TEST SHOT 1 — Route A (SDXL + Micro-Motion)

**Shot number:** 29 (Master Blue's Judgment)  
**Duration:** 2 seconds  
**Rationale:** This shot is the keystone for all Route A character work. Master Blue has the most complex character design in the episode (crystal eye, ritual scars, specific armor); if this character renders correctly, all other character shots will follow. The shot is brief, dialogue-adjacent, and emotionally loaded—perfect for validating both the SDXL prompt engineering and the micro-motion overlay approach.

### Full Generation Spec

**Model:** SDXL (animagineXL)  
**Resolution:** 1280×720 (16:9)  
**Sampler:** DPM++ 2M Karras (or equivalent for anime)  
**Steps:** 30  
**CFG Scale:** 7.5  
**Seed:** [to be assigned during generation; record for reproducibility]

**Positive prompt (final version):**
```
Close-up of Master Blue, a tall woman with dark skin, ritual scars forming intricate patterns down her arms, hair shaved on one side and long and braided on the other, threaded with metal rings. Most striking: one human brown eye and one eye crafted from blue crystal that glows faintly when she focuses. She is dressed in practical leather reinforced with metal plates at the joints. Her expression is appraising and severe, showing respect and judgment. She is speaking to the viewer (Aodh) with authority. Anime fantasy character art, detailed design, professional portrait lighting, intimidating presence, deep character design, sharp focus on face, golden hour warm backlighting, studio quality portrait
```

**Negative prompt (final version):**
```
blurry, photorealistic, watermark, low quality, soft expression, too friendly, portrait distortion, closed eyes, bad anatomy, asymmetrical face, bad proportions, watermark, text, signature, cartoon, sketch, 3D render
```

**Micromotion overlay (after generation):**
- Blue's glowing crystal eye: subtle increase in glow intensity (0.5–1 second into the 2-second clip, then hold)
- Head: minimal micro-rotation left (approx. 2–3 degrees), subtle breathing/chest movement
- Optional: very subtle eye focus shift as she appraises Aodh

**Output file naming:** `ep01_shot29_blue_judgment_v1.png` (still) → `ep01_shot29_blue_judgment_v1_motion.mp4` (with 2D motion)

---

## TEST SHOT 2 — Route B (i2v Wan 2.2 or LTX-2)

**Shot number:** 4 (Aodh's Hand Touching Sphere, Light Erupting)  
**Duration:** 3 seconds  
**Rationale:** This is the visual climax of the Cold Open and the franchise's most iconic moment—the Obsidian Sphere testing reveals Aodh's paradox stats through magical light eruption. This shot validates i2v's ability to generate:
  - Complex magical effects (light trails, rune formation)
  - Proper light physics (luminosity, refraction through crystal)
  - Fine hand detail (a 10-year-old's small hand on a sphere)
  - Slow-motion magical revelation (smooth, dramatic pacing)

If this shot works, the training montages and other effect-heavy sequences will follow.

### Full Generation Spec

**Model options (choose one, ranked by preference):**
1. **LTX-2 19B distilled** (if available in your deployment) — best for fast i2v with effect detail
2. **Wan 2.2 i2v 14B** — proven stable, good light effects
3. **HunyuanVideo 1.5 720p** — fallback, good general motion

**Input still (generated via SDXL first):**
```
Positive: "A close-up of a small boy's hand (age 10, pale skin, thin fingers) touching the black-violet surface of the Obsidian Sphere on a stone pedestal. The moment is frozen just as the first golden light begins to flow from his fingertips into the crystal. The sphere's surface shows the beginning of complex runes forming, glowing softly. Ceremonial temple setting, soft daylight. The energy is just beginning to awaken."

Negative: "blurry, photorealistic, distorted hand, adult hand, watermark, low quality, dark scene"
```

**i2v Motion Spec:**
- **Duration:** 3 seconds (72 frames at 24 fps)
- **Resolution:** 1280×720 (16:9)
- **FPS:** 24
- **Motion strength:** Medium-High (the light effect drives the visual motion, not the hand itself—hand should remain mostly static while light flows around it)

**Positive prompt for i2v (motion generation):**
```
A small boy's hand touches the black-violet Obsidian Sphere. Golden light erupts from his fingertips and flows into the crystal, cascading in waves. Complex arcane runes form and glow brightly within the sphere, tracing patterns in the crystal's interior. The light intensifies in brightness and complexity over 3 seconds, reaching a dramatic crescendo of brilliant golden radiance. Ceremonial magic reveal, slow-motion effect, ethereal light-trails visible in the air around the hand and sphere. Professional cinematic magical effects. Anime fantasy visual effects style. The light should feel powerful but controlled, like a ritual unfolding.
```

**Negative prompt for i2v:**
```
weak magic, low energy, blurry, watermark, photorealistic, low contrast, amateur effects, hand disappears, sphere disappears, fast chaotic motion, lightning effects, explosions, orange fire, red glow
```

**Technical parameters:**
- **Motion guidance:** If available, set to 0.6–0.8 (moderate motion; the hand stays mostly still, the light does the work)
- **Seed:** [assign and record]
- **Number of inference steps:** 50–60 (higher for smooth magic effects)

**Success criteria:**
- Light should glow golden, not white or yellow
- Runes should be clearly visible forming inside the sphere
- The hand should remain clearly visible (not washed out by light)
- Light should flow smoothly, not flicker or jump
- Duration should be exactly 3 seconds at 24 fps
- No watermarks or artifacts

**Output file naming:** `ep01_shot04_sphere_eruption_v1.mp4`

---

## TEST SHOT 3 — Route C (UE 5.8 3D Cinematics)

**Shot number:** 47 (Triple Floating Islands at Night Horizon)  
**Duration:** 4 seconds  
**Rationale:** This is the ultimate visual prize of the entire Episode 1 arc—the moment where Aodh sees his destiny. Generating this shot validates UE 5.8's ability to render:
  - Large-scale environmental assets (the islands, landscape, sky)
  - Atmospheric lighting (night sky, starlight, magical glow from the islands)
  - Proper scale and perspective (the islands distant but clearly visible)
  - Magical effects (the faint glow indicating the islands' magical seals)
  - Cinematic quality output suitable for anime-scale production

This shot is less complex than the ceremony crowd scene (Shot 2) and more achievable as a first pass, while still being visually definitive.

### Full Generation Spec

**Engine:** Unreal Engine 5.8  
**Output resolution:** 1280×720 (16:9)  
**Render quality:** High (cinematic presets)  
**Frame rate:** 24 fps  
**Total frames:** 96 frames (4 seconds)

**Scene Description:**
A night-time landscape view from a high tower window (implied framing, but asset focus is the islands). The camera looks out over rolling terrain—forests and grasslands visible in foreground—toward the horizon where the Triple Floating Islands hang suspended in the night sky.

**Key 3D Assets to Build / Import:**

1. **The Triple Floating Islands**
   - Three crescent-shaped landmasses
   - Material: Sky-iron and Levistone (shimmering, slightly translucent surfaces)
   - Overall silhouette should suggest "three crescents stacked vertically or arranged organically"
   - Size: Large enough to be clearly visible from the horizon, but small enough to fit in frame
   - Interior detail: The islands should show faint architectural elements (towers, structures) visible from this distance as small silhouettes

2. **Magical Seal Aura**
   - Faint glow surrounding the islands (violet-gold light)
   - Should pulse subtly over the 4-second duration (very slow, gentle pulsing)
   - Not overwhelming—just enough to indicate "magical" without obscuring the islands

3. **Landscape (Foreground/Mid-ground)**
   - Rolling forested terrain
   - Grasslands (open clearings visible)
   - Weathered grass and trees (this is the world below the islands)
   - Should be rendered realistically but in a way consistent with anime aesthetic

4. **Sky (Background)**
   - Night sky with stars
   - Moon optional (if included, should not dominate)
   - Slight atmospheric haze/depth cueing
   - Should feel vast and open

**Lighting Setup:**
- **Primary light:** Starlight (cool, directional)
- **Secondary light:** Soft moonlight (if moon included) or ambient sky light
- **Tertiary light:** The islands' magical seal aura (warm violet-gold glow, global illumination)
- **Overall mood:** Cool night tones with warm magical glow from islands = contrast and drama

**Camera movement:**
- **Move type:** Slow pan right
- **Duration:** 4 seconds
- **Arc:** Start framed mostly on landscape, pan right to reveal the islands in full view by second 3–4
- **Speed:** Constant, smooth, no acceleration/deceleration (linear motion)

**Post-processing:**
- Color grade: Cool night tones (blue/purple cast), with warm golden glow from islands
- Bloom/glow pass on the island's magical aura
- Slight film grain or subtle noise (anime-style cinematic, not overly sharp)

**Success criteria:**
- Islands clearly visible and recognizable as "floating"
- Landscape and sky proportions correct (islands should appear distant, scale should feel right)
- Night sky convincing and starlit
- Magical glow visible but not overwhelming
- Pan motion smooth and cinematic
- Render at 24fps, 1280×720, no dropped frames
- Output as ProRes or H.264 suitable for editing

**Output file naming:** `ep01_shot47_islands_horizon_v1.mp4`

---

## GENERATION SCHEDULE & NEXT STEPS

### Phase 1: Prepare Input Assets (Est. 2–4 hours)
- Generate the SDXL still for Shot 29 (Master Blue close-up)
- Generate the SDXL input still for Shot 4 (hand + sphere at moment of eruption)
- Build or finalize the 3D asset list for Shot 47 in UE 5.8

### Phase 2: Parallel Rendering (Est. 1.5–2.5 hours)
- **In parallel:**
  - SDXL + motion: Shot 29 (Route A) — ~5 min generation + motion overlay
  - i2v motion: Shot 4 (Route B) — ~20 min generation (larger model, slower)
  - UE 5.8 render: Shot 47 (Route C) — ~45–60 min (depends on settings and GPU efficiency)

### Phase 3: QA & Iteration (Est. 1–2 hours)
- Review all three outputs for:
  - Technical correctness (no corruption, proper resolution, correct duration)
  - Visual correctness (colors, lighting, scale, motion feel right for anime)
  - Canon alignment (characters match approved designs, settings match story descriptions)
- If any shot fails criteria, iterate on prompt/settings and re-generate

### Phase 4: Pipeline Validation & Production Go/No-Go
- Consolidate learnings from all three test shots
- Adjust prompts, settings, and workflow based on results
- **Decision point:** If all three test shots pass QA, proceed to full production batch rendering for Episode 1 (40+ total shots)
- If any shot fails, diagnose root cause (prompt, model, hardware, settings) and re-iterate before full production

---

## COMPARISON MATRIX: Expected Visual Style & Quality

| Route | Model | Input | Output | Typical Use | Challenge |
|-------|-------|-------|--------|-------------|-----------|
| **A** | SDXL (animagineXL) | None (direct generation) | Still + 2D motion overlay | Character dialogue, reactions, held shots | Accurate character details (especially eyes, ritual scars) |
| **B** | LTX-2 / Wan 2.2 / HunyuanVideo | SDXL still | Video (720p, 24fps) | Motion, effects, transformations | Smooth light effects without artifacts; hand detail preservation |
| **C** | UE 5.8 3D | 3D assets in engine | Video (720p, 24fps) | Establishing shots, environments, vistas | Scale calibration; magical glow integration with landscape |

---

## SUCCESS SIGNATURES (What to Look For)

**Shot 29 (Route A) — Master Blue Passes When:**
- Her blue crystal eye is clearly distinct and glows faintly (not oversaturated)
- Ritual scars are visible and detailed on her arms
- Her expression is serious and authoritative (not smiling, not menacing)
- Hair threading and braids are visible and detailed
- Overall anime aesthetic (not photorealistic, not cartoon-overly-stylized)
- Micro-motion is subtle (eye glow increase, breathing, no jarring head movement)

**Shot 4 (Route B) — Sphere Eruption Passes When:**
- The hand remains clearly visible throughout (not washed out by light)
- Golden light flows smoothly from fingertips into sphere (no stuttering/jumping)
- Runes form inside the sphere and glow (clearly visible, complex pattern)
- Light intensity builds over 3 seconds, reaching crescendo by second 2.5–3
- No watermarks, artifacts, or distortion
- Duration is exactly 3 seconds at 24fps (72 frames)
- Overall feel is "powerful ritual moment," not "explosion" or "chaos"

**Shot 47 (Route C) — Islands Horizon Passes When:**
- Islands are clearly visible and appear to float (proper silhouette, no "sinking")
- Landscape in foreground is realistic and detailed (trees, grass visible)
- Night sky is convincing (stars visible, proper darkness with depth)
- Magical glow around islands is subtle but visible (violet-gold, not neon)
- Camera pan is smooth and constant (no acceleration/deceleration stutters)
- Overall perspective and scale feel correct ("distant islands viewed from a tower")
- Render is at 1280×720, 24fps, ProRes/H.264 quality

---

## TROUBLESHOOTING QUICK REFERENCE

**If Shot 29 (SDXL) fails:**
- **Issue: Blue's eye looks wrong** → Adjust prompt to emphasize "crystal eye" and "glowing blue"; try adding "fantasy character design" instead of "anime"
- **Issue: Ritual scars invisible** → Add "visible ritual scars, dark patterns on dark skin" explicitly to positive prompt
- **Issue: Too photorealistic** → Add "anime art style," "illustration," remove any photo-like terms

**If Shot 4 (i2v) fails:**
- **Issue: Hand disappears under light** → Reduce motion strength; adjust i2v guidance (try 0.5 instead of 0.7)
- **Issue: Light doesn't look golden** → Ensure input still has golden light; adjust color-grading in prompt (specify "golden glow, not white light")
- **Issue: Runes unclear** → Increase inference steps (try 60+); ensure input still shows clear rune patterns

**If Shot 47 (UE 5.8) fails:**
- **Issue: Islands too small/large** → Adjust asset scale or camera distance
- **Issue: Magical glow too bright** → Reduce bloom pass intensity; adjust emissive material brightness
- **Issue: Night sky too dark** → Increase ambient sky light; add more stars or subtle nebula

---

## DELIVERABLES AFTER TEST SHOT COMPLETION

Once all three test shots pass QA:
1. **Test shot outputs:** Three .mp4 files (or .mov/.webm as needed for editing pipeline)
2. **QA report:** Brief checklist of what passed/failed per shot
3. **Revised prompts & settings:** Document any changes made during iteration
4. **Production schedule:** Timeline for full Episode 1 batch rendering (est. 6–8 hours total for all 50 shots)
5. **Go/No-Go decision:** Proceed to full production or iterate further

---

## FINAL NOTES

- **Record all seeds and settings** for reproducibility (if a test shot needs to be re-generated, use same seed)
- **Keep test outputs** for reference during full production (visual continuity baseline)
- **Expect 1–2 iteration rounds** per test shot (rarely perfect on first try; this is normal and expected)
- **Total estimated test phase time:** 4–6 hours wall-clock, can be parallelized (multiple GPU queues at once)
