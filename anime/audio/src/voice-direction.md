# VOICE DIRECTION & CASTING — *The Clever Baron* (Season 1)

*The voice bible for the anime: per-character voice profiles + ElevenLabs direction, the VO extraction workflow, and the narration model — so the voice/VO agent can start generating dialogue and narration. Additive to the audio track (music lives in the score-cue sheets; this is spoken voice). Names/lines are canon per `CANON.md`. Written 2026-07-02.*

---

## 0. Model & house style

- **Original language:** English. **Optional JP dub** later for anime-festival/Crunchyroll authenticity (keep line timings dub-friendly — the teleplays already run short, punchy beats).
- **Tool:** ElevenLabs (per CORE toolchain). Lock **one voice per character** (save the voice ID; record it in the table below when created) for cross-episode continuity.
- **Accent register:** a **light, consistent Gaelic/Irish lilt** across the cast — enough to match the world's naming register (Aodh, Niamh, Ruaidhrí) without going full brogue. Orcs/dark-fey break register deliberately (see Gorlak, the Archmage).
- **Per-line settings guidance (ElevenLabs):** *Stability* higher (0.5–0.7) for authority/narration, lower (0.3–0.45) for emotional/combat beats; *Similarity* 0.75+ to hold the locked voice; *Style* modest except where noted. Always generate 2–3 takes per hero line and pick.
- **The show is narrated.** Aodh's **V.O.** carries most episodes (see the teleplays' `AODH (V.O.)`), so his voice does double duty as character + narrator — cast it for warmth that reads well in long reflective passages.

---

## 1. Principal cast — voice profiles

| Character | Voice archetype | Age arc | Direction | Sample line | ElevenLabs voice ID |
|---|---|---|---|---|---|
| **Aodh McCracken** (lead + narrator) | Warm mid-tenor, clear, dry-witted; measured over a banked intensity. Ages from bright boy (10) to grave, grey-templed Archon (35) — shift pitch down + slow pace across the season. | 10→35 | Honesty as default; never boastful about power he lacks. Narration: reflective, intimate, a craftsman describing a lock. | "I'm never the strongest man in the room. But give me the right moment, and I'll always be the cleverest." | *TBD* |
| **Eamon McCracken** | Earnest, warm, a touch eager; boy's brightness maturing into a scout-captain's steadiness. | 7→adult | Adores his brother; grows into command. Light. | "Grandfather gave up our whole barony for *this*, and everyone thought he was a fool." | *TBD* |
| **Riven McCracken** | Fierce, blunt, low-for-her-age; refuses softness. | 3→15 (S1) | Never crosses her arms for the audience's comfort; means every word. Combat: clipped, certain. | "I'm going to be a knight. A real one. Not a garden one." | *TBD* |
| **Cian McCracken** (father) | Precise, controlled baritone; a soldier's economy; pride fighting worry. | 40s | Head of Royal Spellcasters — reviews the world and approves of little. Cracks only for family. | "By every rune I've ever cut. *Look* at it." | *TBD* |
| **Niamh McCracken** (mother) | Warm, quick, radiant; maternal sharpness. | 40s | "Niamh" = radiant — pitch it bright. Counts her children; disarms with warmth. | "One of you at least came back the right size. Where is your sister?" | *TBD* |
| **King Rael Valerius** | Young king, grief-forged; measured, plain-spoken; the tremor of Ch 12 burned out by Ch 13. | ~20→24 | Speaks plainly because he's learned what words cost. Authority earned, not born. | "Rise, Archon of the Floating Isles. First of your kind." | *TBD* |

## 2. Kung Key & the party

| Character | Voice archetype | Direction | Sample line | Voice ID |
|---|---|---|---|---|
| **Master Blue** | Low, resonant female; stern, formidable, fair. Ritual-scarred, crystal-eyed. | Approval, never favoritism. Cuts to the truth. | "You may have skill, Baron McCracken — but titles mean little in this workshop." | *TBD* |
| **Master Sorley** | Wiry, warm, rough; a forge-dancer's ease. | Craftsman's wisdom; the network principle; grandfather's memory. | "Every piece of steel has a voice. When you strike it, it tells you if it's ready." | *TBD* |
| **Ciara** | Guarded, soft-spoken for her size; a scarred history under the wall. | Trust earned not given; opens slowly. Combat: grounded command. | "I'm the wall. When it gets dangerous, I stand between the enemy and all of you." | *TBD* |
| **Réaltán "Frostweaver"** | Cool, precise, dry; ex-Academy control. | Questions purpose, not orders. Ice under the wit. | "That is not 'weak' magic. That's tactical genius." | *TBD* |
| **Cormac Thunderhand** | Warm baritone, pragmatic, ready laugh. | The reliable hammer; levity without foolishness. | "Now you're speaking my language." | *TBD* |
| **Sorcha Ó Broin** | Bright, warm, freckle-voiced healer. | Compassion with backbone; field-tested. | "Do you know what we can do with this? Do you have any idea how many people we can keep from dying?" | *TBD* |
| **Ruaidhrí (Rory)** | The louder twin; spokesman, stronger, forward. | Speaks for the pair; proud, knightly. | "Them. We ask them." | *TBD* |
| **Tiernan** | The quieter twin; steadier, drier. | Fewer words, better aim; deadpan. | "One day you're going to run out of clever, and I'd like to be somewhere else when you do." | *TBD* |
| **Borin Stonehand** | Gruff, plain caravan master. | Merchant pragmatism; fair. | "We're merchants, not soldiers. We avoid a fight where we can." | *TBD* |
| **High Cleric** | Aged, grave, ceremonial. | The pronouncement voice; weight of judgment. | "Magical Capacity: Legendary. Aptitude: SSS. Stamina: Infinite. Power… five." | *TBD* |

## 3. Antagonists (break register deliberately)

| Character | Voice archetype | Direction | Sample line | Voice ID |
|---|---|---|---|---|
| **Gorlak Skullsplitter** | Vast, guttural, deep-chested orc; slow menace, occasional Old-Tongue growl. | Contempt for "cleverness" that curdles into respect. Pitch/formant well down; gravel processing. | "I built a city to eat your magic. And you fed it your magic until it burst." | *TBD* |
| **The Archmage of Darkelf Hollow** *(name pending — CANON §7.9; do NOT bake a spoken name until locked)* | Cold, elegant, precise female; soft-spoken but carrying; a scholar's patience. | Never raises her voice until she loses; menace is the calm. Faint unearthly reverb. | "You *stored* even this. You had nothing to spend and you spent it anyway." | *TBD* |
| **Dragon-blooded sorcerer** (lieutenant, Ch 16) | Grey, whispering, shadow-wreathed. | Illusion-caster; layered/detuned takes. | *(episodic)* | *TBD* |

---

## 4. VO extraction & generation workflow (what the voice agent runs)

1. **Extract lines per shot** from the teleplay (`anime/src/epNN-script.md`) — dialogue is marked in caps cues; narration is `AODH (V.O.)`. Tag each with the **shot ID** (`epNN_shSSS`, per `PRODUCTION.md` §2) so VO lays back to the right frames.
2. **Route to the locked voice ID** for that character (table above). Generate 2–3 ElevenLabs takes/line at the settings in §0.
3. **Deliver stems** to `anime/render/epNN/_audio/vo/` as `epNN_shSSS_character.wav` (48 kHz/24-bit), plus a per-episode `vo_script.md` (the extracted lines in order).
4. **Editorial:** VO + music (score-cue ACE-Step renders) + SFX are laid back at the edit step (`PRODUCTION.md` §4 step 10–11).
5. **Continuity:** never change a character's voice ID mid-season; log all IDs back into this table as they're created.

---

## 5. Start trigger

Voice generation needs **only ElevenLabs** (no ComfyUI) — so the voice track can **start now**, ahead of the visual pipeline:
1. Create + lock the principal voice IDs (§1–3) from the sample lines.
2. Extract Ep1 VO from `ep01-script.md` → generate → `render/ep01/_audio/vo/`.
3. Ep2 next (`ep02-script.md`).

**Blocker note:** do not generate the Archmage's spoken *name* lines until CANON §7.9 is locked; all her Ep1–Ep2 appearances are epithet/non-vocal, so she is not on the Ep1–2 critical path.
