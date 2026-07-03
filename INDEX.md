# INDEX — story-forge\

*Manifest of the McCracken Saga working tree. Last verified against the filesystem: 2026-07-02.*
*Convention: `src\` folders are the internal markdown drafting layer; `.docx` files at a folder's root are user-facing deliverables. Never hand-edit generated .docx — edit the md and rebuild.*

---

## Sacrosanct sources (one level up, `D:\Clever  Baaron\`)
The three original manuscripts. **Read-only. Never edit; every deliverable is a new file.**
- `Floating McCracken Triple Islands.docx` — Book 1 source (*The Clever Baron*, Sky)
- `Book 2 The Shadow of the Floating Isles.docx` — Book 2 source (Sea)
- `The Blade and Crown rd.docx` — Book 3 source (Crown)

## Root of story-forge\
| File | Type | Purpose |
|---|---|---|
| `CORE.md` | canon ledger (internal) | Invariant spine of the saga. **Owned by the canon agent — do not edit here.** |
| `CANON.md` | canon ledger (internal) | Living ledger: decisions, contradictions (§7), change log. **Owned by the canon agent — do not edit here.** |
| `ROADMAP.md` | planning (internal) | Phase plan toward anime + ebook end goals. |
| `INDEX.md` | manifest (internal) | This file. |
| `STATUS.md` | status (internal) | Current phase state and locked decisions snapshot. |
| `_docx_extract.txt` | scratch (internal) | Raw text extraction of the Book 1 source manuscript. Orphaned working file — candidate for archiving (see STATUS/flags). |

## book1-revised\ — Phase 2 deliverables
- **Deliverables (user-facing, generated):** one `.docx` per chapter — `00 Prologue - The Testing.docx` … `11 Chapter 10 - The Barrier of Oath.docx` (12 files, incl. `05 Interlude - Letters from Home.docx`) — plus the compiled `The Clever Baron - revised draft.docx` (title page + all chapters).
- **`src\` (internal drafting layer):** `00-prologue.md` … `11-chapter-10.md` (12 md files). Numeric prefix = build order, not chapter number (the interlude at `05` offsets prefixes from chapter numbers thereafter). Chapters 11–17 + epilogue not yet drafted here (in progress).

## anime\ — parallel anime pre-production
- **`src\` (internal):** `season1-episode-map.md` — Season 1 episode breakdown.
- **`video\src\` (internal):** `ep01-storyboard.md`, `ep01-shotlist-genspecs.md` (Episode 1 storyboard + shot list w/ generation specs — done), `test-shots.md`.
- **`video\`, `audio\` roots:** reserved for Word/production deliverables — none built yet (teleplay + audio design in progress; `audio\` currently holds no files).

## market\ — positioning research
Reserved for market/positioning research. **Currently holds no files.**

## visual-dev\ — character art pipeline (ComfyUI)
- **`character-sheets\`:** generated PNGs — `aodh_v2_00001_–00004_`, `eamon_v2_00001_–00004_`, `riven_00001_–00004_` (locked seeds: Aodh 3003, Eamon 2002, Riven 1003).
- **`scripts\`:** `gen_character_sheets.py`, `gen_roster_sheets.py` — ComfyUI generation scripts (roster generation running).
- **`environments\`:** reserved for environment art. **Currently holds no files.**

## scripts\ — md → Word build pipeline
- `build_book1_docx.py` — builds every Book 1 deliverable from `book1-revised\src\*.md`: per-chapter docx + compiled full draft. Incremental (rebuilds only stale files); never modifies source md.
- `convert_html_to_docx.ps1` — Word COM converter invoked by the build script via a manifest.
- `build\` (internal, generated): intermediate HTML per chapter, `book1-revised-full.html`, `convert_manifest.txt`, `full_draft_sources.txt`. Safe to regenerate; do not hand-edit.

### Rebuild command (run any time new/changed md lands in src\)
```
"D:\ComfyUI (1)\standalone-env\python.exe" "D:\Clever  Baaron\story-forge\scripts\build_book1_docx.py"
```
