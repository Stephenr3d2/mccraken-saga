# STATUS — McCracken Saga

*Phase state snapshot. Updated 2026-07-02. Plan of record: `ROADMAP.md`. Tree manifest: `INDEX.md`.*

## Phase state

### Phase 1 — Canon build: DONE (2026-07-02)
`CORE.md`, `CANON.md`, `ROADMAP.md` locked and in place.

### Phase 2 — Book 1 revision (*The Clever Baron*): DRAFT COMPLETE
- **Full draft done — Prologue → Ch 17 + Epilogue** (`book1-revised\src\` files `00`–`19`), all built to per-chapter `.docx` + compiled **`The Clever Baron - revised draft.docx` (~163 KB)**.
- Ch 16 = Orc's Maw (Doomsday **countered**; won by cleverness; **Gorlak killed**). Ch 17 = Darkelf Hollow (Archmage undone by the **sealed flask**; Barrier flaw *sealed*, not re-claimed). Epilogue = Caelan II + legacy loop; seeds Sea (Eamon) & Crown (Riven).
- **Remaining (not yet done):** polish/countdown-normalization/**KDP formatting** pass (ROADMAP exit crit. 6).
- **Open decision:** Archmage name (CANON §7.9) — still OPEN; prose is epithet-only. (Coordinator pushed Áinfean; NOT user-confirmed. Rec: Geasa.)
- Rebuild: `"D:\ComfyUI (1)\standalone-env\python.exe" "D:\Clever  Baaron\story-forge\scripts\build_book1_docx.py"`

### Phase 3 — Book 2 (*The Shadow of the Floating Isles*): STARTED (2026-07-02, user directive)
- **`book2\src\01-chapter-01.md` written** — "Salt's End": the Sky→Sea hand-off dispatches Eamon (closes the dropped-quest thread, CANON §7.3), arrival at cursed McCracken Port, gothic tone locked, the drowned bells / Elara grief-hook, House Vael / Lyra introduced.
- Remaining per ROADMAP Phase 3: restore missing Ch 6; write Riven in (supporting); apply Muirís; expand to ~60–70k.

### Phase 4 — Book 3 (*The Blade and the Crown*): STARTED (2026-07-02, user directive)
- **`book3\src\01-chapter-01.md` written** — "The Sword and the Sun": opens on **Riven already established** (payoff of Book 1 seed), meets soft Prince Theo, mercy-as-strength theme locked, Shattered Crown / Earl Gorim / cross-branch threat seeded.
- Remaining per ROADMAP Phase 4: expand; continuity vs. CANON; anime medium-fit note.

### Build tooling — RESOLVED
`scripts\build_book_docx.py` is a **parameterized general builder** (`--book-dir --title --subtitle --output`); `build_book1_docx.py` left untouched. Book 2 + Book 3 ch1 built: `book2\The Shadow of the Floating Isles - draft.docx`, `book3\The Blade and the Crown - draft.docx`. (Minor: book2/3 ch1 md leads with a `# Book Two/Three:` H1 that becomes a chapter heading — fold into a front-matter file once more chapters land.)

### ⚠ Continuity hazard found in Book 1 polish sweep — NEEDS DECISION
`book1-revised\src\04-chapter-04.md` names the Trading Co. rep **"Elara Vex"** — collides with **Elara Vael** (major Book 2 character, the bound soul). Anime map reportedly renamed her **"Maeve Vex"**; recommend aligning Book 1 prose. **NOT changed** — awaiting user pick (like the Archmage name). The "Earl"/"Earldom" hits in Ch 12 are intentional (King Rael *declining* the title) — correct.

### Parallel track — anime pre-production: IN PROGRESS
- Ep1 + **Ep2** scripted with score cues; Ep1 storyboard + shot-list/genspecs; Season 1 map; **`anime\PRODUCTION.md`** (render/EXR/handoff spec) + **`anime\audio\src\voice-direction.md`** (voice bible) added.
- Generation (roster/env/shots/music) BLOCKED on ComfyUI (port 8188 down); owned by the asset-pipeline agent.

### Parallel track — anime pre-production: IN PROGRESS
- **Done:** Episode 1 storyboard + shot list (`anime\video\src\ep01-storyboard.md`, `ep01-shotlist-genspecs.md`); Season 1 episode map (`anime\src\season1-episode-map.md`).
- **In progress:** Episode 1 teleplay; audio design (`anime\audio\` not yet populated).
- **Running:** character roster generation (`visual-dev\scripts\`; locked seeds Aodh 3003 / Eamon 2002 / Riven 1003; sheets in `visual-dev\character-sheets\`).

## Locked decisions (recent)
- **The two mothers' names:** Niamh McCracken; Lady Órlaith.
- **Book 2 missing Chapter 6:** restore (write it), do not renumber around it.

*(Canon ownership: decisions above should also live in CANON.md §7/change log — CANON.md and CORE.md are owned by the canon agent; this file only mirrors state.)*
