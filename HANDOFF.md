# HANDOFF — The McCracken Saga (production continuation)

*Original: 2026-07-02. **Updated 2026-07-03: COORDINATOR LAUNCH.** Full 11-agent suite deployed. All critical decisions locked. 25 tasks active. 2-day Ep1 sprint + Books 2–3 expansion in motion. Authoritative sources: `CORE.md` (invariants), `CANON.md` (ledger + §7 open items), `ROADMAP.md` (phase plan). This file = the executable to-do + current coordinator state. Memory system: `~/.claude/projects/D--Clever--Baaron/memory/` (ongoing context for next session).*

---

## 0. Where we are (snapshot)

- **Book 1 (*The Clever Baron*, Sky/LitRPG):** drafting layer `book1-revised/src/` holds `00`–`16` — Prologue, Ch 1–15 + Letters interlude — all built to `.docx`. Compiled draft: `book1-revised/The Clever Baron - revised draft.docx` (~148 KB). **Remaining: Ch 16, Ch 17, Epilogue** (files `17`, `18`, `19`).
- **Anime:** Ep1 fully scripted (teleplay + storyboard + shot list + score cues + OP/ED concepts + env briefs). **Ep2 scripted + scored this session.** Ep3–12 not yet scripted (Season 1 map exists for all 12).
- **Visual-dev / ComfyUI:** owned by the separate asset-pipeline agent. ComfyUI was **down** (port 8188) this session; do not gate writing on it.
- **Open decision:** Dark Elf Archmage name (CANON §7.9) — recommend **Geasa**.

### Rebuild command (run after any new/changed md in `book1-revised/src/`)
```
"D:\ComfyUI (1)\standalone-env\python.exe" "D:\Clever  Baaron\story-forge\scripts\build_book1_docx.py"
```
Incremental; never touches source `.docx`. Numeric file prefix = build order, not chapter number (the `05` interlude offsets prefixes by +1, so Chapter N ≥ 5 → prefix N+1).

---

## TRACK A — Finish Book 1 (the book)

Three deliverables remain, then a polish pass. Match the dramatized register of Ch 11–15 (scene-level prose, close third on Aodh, sensory detail, dialogue, LitRPG stat/craft texture, ~2,000–2,400 words each). Apply all renames (CANON §3.2). Strip any residual LLM artifacts / word-count notes (§7.6).

### A1 — Ch 16 "The Fall of Orc's Maw" → `src/17-chapter-16.md`
Picks up on the ridge where Ch 15 ended (dawn; Aodh about to "open the lock").
**Beats:**
1. Dawn assault on Orc's Maw. Aodh throws **Doomsday Thunderstrike** at the great wards — *Luminous Sparks → Thunderstorm → Doomsday*.
2. **Complication (the point of the chapter):** the wards have been **tuned against his known sequence** — the Archmage studied the crystal-key encounter (Ch 14) and hardened the Maw specifically to swallow Doomsday. **His signature weapon glances off.** (Source has "Doomsday was useless" here — keep it, but make it *her* counter, not a plot cheat.)
3. Aodh must **out-think, not out-power** (theme lock, CORE §1). Suggested solve: he doesn't hit the wards harder — he uses the **network principle** (Sorley's lesson) + *Fire Dancing Time* to feed the wards a resonance they weren't tuned for, or turns the beacon-tower's own drawn power against its wards. Cleverness beats the counter.
4. The wall breaks; the crusade pours through (payoff of the Ch 15 "be ready to walk through the door" setup). Cormac's heavies, the Knights of the Floating Isles (Ruaidhrí/Tiernan), Réaltán's enchanter-cavalry, Eamon's scouts.
5. **Gorlak Skullsplitter falls** — but keep him Aodh's foil: brute strength undone by preparation. His hord shatters.
6. **Turn:** the beacon-tower's violet light does NOT die with Gorlak — the Archmage has already withdrawn to **Darkelf Hollow** with a crystal key, and the tower was only ever her siphon. End pointing Aodh at the true enemy → sets up Ch 17.
**Reconciliations:** King = **Rael Valerius**. Aodh = **Archon** (already elevated Ch 13). Dragon **Shadow** stays (Book 1 name). No re-claiming of islands (claimed Ch 10).

### A2 — Ch 17 "The Hollow and the Oath" → `src/18-chapter-17.md`
The true finale; the Archmage gets her due.
**Beats:**
1. The crusade pushes to **Darkelf Hollow** — a city of shadow, her seat (§3.6).
2. Confrontation with **the Archmage of Darkelf Hollow** (use chosen name once §7.9 is locked; else epithet). She still holds a **crystal key** and means to force the **Barrier of Oath** open and take the isles.
3. Doomsday works here (she is not the Maw) but she counters with illusion/shadow — a duel of two clever mages, not a slugfest.
4. **Golden-light payoff — RECONCILE:** the source uses "the Phoenix Feather" as Aodh's final battery, but **Eamon already burned the Phoenix Feather at Ch 9** (Squire's Oath / Orc King's Warband) to seal Dragon Shadow's walls. **Do NOT reuse the spent Feather.** Instead pay off the **sealed crystal flask** Aodh made (one drop each of his tears, his blood, and Eamon's — established at the Ch 10/end-of-front-half beat): a *Phoenix-successor* gem battery. Golden light erupts, shields the crusade, unmakes her stolen key.
5. Her false key shatters against true McCracken blood (echo the Ch 14 anchor beat — real vs. stolen). Archmage defeated; the **Shadow Hand** network rolled up (ties forward to Riven's backstory, §3.6 — leave a thread, don't tie it fully).
6. **Denouement:** the war is over. Aodh stands before the Barrier — but it is already his (claimed Ch 10); this is not a re-claim, it is him **sealing the realm's peace** from the Spire. Quiet, earned. The countdown deadline (28th birthday) is met with years to spare (§2).

### A3 — Epilogue "The Weight of Legacy" → `src/19-epilogue.md`
CORE sacred-set #5 (the generational gem-battery loop).
**Beats:**
1. ~8 years later (Aodh ~35, §2). Archon Aodh in McCracken City.
2. He places a small gem battery in the hands of his young son **Caelan II** (~6) — and speaks the maxim a third generation will carry: **"Limitations are just opportunities in disguise."**
3. **Lady Órlaith** present as Caelan II's mother — **name-only / warm but off-page depth**; do NOT retcon a courtship (CANON §3.1). A light touch is enough.
4. **Final family tableau — seed Sea & Crown without revealing them (anthology hooks):** **Eamon** gazing seaward, bound for the port he'll govern (Book 2); **Riven** — her twin blades now real (Aodh kept the promise), bound for the capital (Book 3). The phoenix rising above three floating islands.
5. Close on the sigil / the maxim. End of Book 1.

### A4 — Polish pass (after A1–A3)
1. **Countdown normalization** (§7.6.2): make the years-remaining monotonic across the front half.
2. **Full continuity read** against CANON (names, titles, geography, timeline). Confirm no "Earl," no re-knighting of Aodh, no re-claim, Dragon Shadow vs Rise correct for Book 1.
3. **KDP formatting** of the compiled `.docx` (front matter, chapter breaks, byline **Ashley Rayne**) — ROADMAP Phase 2 exit criterion 6.
4. Rebuild; verify `The Clever Baron - revised draft.docx` is clean end-to-end.

---

## TRACK B — Start the anime

Season 1 map (`anime/src/season1-episode-map.md`) covers all 12 episodes; Ep1–8 map to finished chapters, Ep9–12 to the (now nearly complete) back half. Pattern for each episode is established by Ep1 + Ep2.

### B1 — Scripts (no ComfyUI needed — pure writing)
Produce, per episode, in order Ep3 → Ep12:
- `anime/src/epNN-script.md` — teleplay (format: cold open / OP / Act One / eyecatch / Act Two / ED / next-episode tag; countdown title card; schematic-vision FX; locked names).
- `anime/audio/src/epNN-score-cues.md` — cue sheet reusing the palette + "Triune Seed" leitmotif; carry recurring motifs ("Ciara's Wall," "Shadow Hand cell," and introduce per-arc motifs).
- **Ep3 next** = "The Shadow Hand" (adapts revised Ch 3 + arrival at Dragon Rise; the professional Shadow Hand attack; Elara Vex names the enemy). Ep2's next-episode tag already teases it.
- **Ep9–12** can now be upgraded from one-paragraph outlines to full breakdowns, since Ch 13–17 + epilogue exist/are-specified (see the map's pacing note re: split-cour if the back half runs long).

### B2 — Continuity fix (do FIRST in Track B)
`anime/audio/src/op-ed-concepts.md` mislabels **Book 2 as "The Drowned Crown"** and **Book 3 as "The Iron Throne."** Correct to **Book 2 = *The Shadow of the Floating Isles*** and **Book 3 = *The Blade and the Crown*** (CORE §2). "The Iron Throne" is also a Game-of-Thrones originality hazard — must not ship. Update the leitmotif table's Book 2/3 rows accordingly.

### B3 — Generation (BLOCKED on ComfyUI; owned by asset-pipeline agent)
When ComfyUI (port 8188) is up: character roster + environment sheets (`visual-dev/scripts/*.py`, locked seeds Aodh 3003 / Eamon 2002 / Riven 1003), then Ep1 shots from `anime/video/src/ep01-shotlist-genspecs.md` (LTX-2 / Wan 2.2 / HunyuanVideo per CORE §7), then music from the ACE-Step prompts embedded in the score-cue sheets. **Story Forge does not run these** — hand the shot lists + cue sheets + character sheets to the asset agent.

---

## Open decisions (need the user)

1. **Archmage name** (CANON §7.9). Slate: **Geasa** ★ (recommended — "bindings," ties to her forged key) / Duibheasa / Áinfean / Neamhain (myth-flagged). Until picked, prose stays **"the Archmage of Darkelf Hollow."**
2. **Book 1 back-half length / cour split** — if Ch 16–17 + epilogue run long, confirm whether Season 1 stays 12 eps or splits cour (map's pacing note).
3. **Shadow Hand → Riven backstory depth** — how much to seed in Book 1's finale vs. reserve for Book 3.

---

## Suggested task breakdown (for the project's Claude Code agents)

Feed `CORE.md` + `CANON.md` + this file to the project coordinator, then dispatch:

- **`book1-finisher` (writing subagent):** execute Track A1→A2→A3 in order, one chapter per run, rebuild `.docx` after each, log to CANON §8. Then A4 polish. Cites CANON for every name/title/timeline call; stops and asks if it hits a contradiction.
- **`anime-scripter` (writing subagent):** execute B2 (fix titles) then B1 (Ep3→Ep12 teleplays + score cues), one episode per run, following the Ep1/Ep2 template and the Season 1 map.
- **`asset-pipeline` (generation agent, already active):** owns B3 (ComfyUI character/env/shot/music generation) once ComfyUI is up; not a Story Forge job.
- **`canon-keeper`:** owns `CORE.md`/`CANON.md` edits; resolves the open decisions with the user; records locks.

**Ordering for "finish the book, start the anime":** Track A (finish Book 1) and Track B1 (anime scripts) can run **in parallel** — they don't collide (different folders, shared read-only canon). Do B2 (title fix) before any B1. Lock the Archmage name before Ch 17 (A2) ships, or ship A2 with the epithet and find-replace on lock.

---

## File map (quick reference)

- Book 1 drafting: `book1-revised/src/00-prologue.md … 16-chapter-15.md` (+ `17`,`18`,`19` to come)
- Book 1 deliverables: `book1-revised/*.docx` + `book1-revised/The Clever Baron - revised draft.docx`
- Build pipeline: `scripts/build_book1_docx.py` (+ `convert_html_to_docx.ps1`)
- Anime scripts: `anime/src/epNN-script.md`; audio: `anime/audio/src/`; video specs: `anime/video/src/`
- Visual-dev: `visual-dev/scripts/`, `visual-dev/character-sheets/`, `visual-dev/environments/`
- Canon: `CORE.md`, `CANON.md`; plan: `ROADMAP.md`; state: `STATUS.md`, `INDEX.md`; source (read-only): `../*.docx`
