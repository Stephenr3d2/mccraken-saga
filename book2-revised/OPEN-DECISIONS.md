# OPEN DECISIONS — Book 2 revision (`book2-revised/`)

*These are the five judgment calls the Phase 3 EXECUTION pass deliberately did **not** make. The working copy in `book2-revised/src/` now holds the source content plus only the unambiguous, canon-locked, decision-free changes (chapter split, Ch 6 heading repair, locked renames, LLM-artifact scrub). Everything below needs Stephen. Cross-references: REVISION-PLAN.md §3–§8, §10; CANON.md; CORE.md.*

---

## 1. Chapter 6 — intent beyond the heading repair
The malformed heading was repaired to `## **Chapter 6: The Twin Tides Festival**` so the chapter is detected (per the LOCKED "restore, not renumber" decision, CANON §7.5.3). **Not done:** the expansion. Ch 6 is currently ~1,177 words (one of the two thinnest chapters) and carries three load-bearing seeds (civic charter, the Shattered Crown sigil's first on-page appearance, the "bleeding black" Void-Drake foreshadow).
- **Decide:** confirm "restore = repair + dramatize the existing Twin Tides Festival" (REVISION-PLAN §3 recommendation), **or** you actually want a net-new Ch 6.
- *Rec: repair + expand the existing chapter. No drafting done pending your word.*

## 2. Chapter 1 — keep the hand-off vs. cut it
The stray "Salt's End" draft (Aodh→Eamon hand-off) was carried in as `01-chapter-01.md`; the source Ch 1 "The First Quest" is archived at `book2-revised/archive/01-chapter-01-SOURCE-the-first-quest.md` (untouched, verbatim). See the reconciliation note in the report.
- **Decide:** keep the brief hand-off opening (REVISION-PLAN §4 recommendation) **or** cut Ch 1 entirely and open on Eamon arriving at McCracken Port.
- *Rec: keep the hand-off — it gracefully fixes the Book-1 Archon/Diamond-Dragon duplication and gives the locket blessing an on-page origin.*

## 3. Re-anchoring Eamon's locket blessing (the most entangled item)
The carried-in Ch 1 already re-anchors the locket to the **Book-1** event ("the twin of the one Eamon had once burned to save a wall full of strangers"). But the manuscript body still ties the "Bridge-Born"/Tide-Sworn transformation to **"the Diamond Dragon stirring in the Forest of Shadows"** — the quest that is being cut/relocated. Those references were **left untouched** (re-anchoring them is your call, not a mechanical rename). Inventory in the working copy:
- **"Forest of Shadows":** `02` (L16), `03` (L156, L162), `14` (L27) — plus the archived source Ch 1.
- **"Diamond Dragon" (blessing/origin context):** ~20 references across `02, 03, 05, 08, 09, 10, 13, 14`.
- **Decide:** approve re-anchoring the transformation to the Book-1 Island-C Dragon's Heart event (CANON §7.8.3; REVISION-PLAN §8.5). If yes, a dedicated pass updates the "Forest of Shadows" origin phrasing while keeping the "Diamond Dragon" references that are legitimately about the Book-1 event.
- *Rec: yes — removes the Book-1 duplication and needs no new Sky quest. Blocked on your approval.*

## 4. New/connective chapters vs. renumbering
Expansion to 60–70k adds a Hollow-Tide interiority chapter, a grief/character chapter, and a Riven–Eamon operation (REVISION-PLAN §7C). This collides with the "no-renumber" lock that protects the Ch 6 number.
- **Decide:** insert connective material as **interludes/lettered inserts** (preserves the Ch 6 number) **or** accept a clean renumber now that Ch 6 is confirmed present.
- *Rec: interlude inserts to honor the lock — or a clean renumber if you'd rather. Your policy call before any new chapters are drafted.*

## 5. De-collision naming (needs your picks / Ollama-fleet approval)
Near-identical names hurt readability. Nothing was renamed here (these are not locked). Working-copy inventory:
- **M-cluster:** **Maren** (shipwright — `02,03,06,08,09,11,13`) · **Maris** (merfolk chieftain — `08,09,10,11,14,15`) · **Mara** (Stormcaller's daughter — `10,13,14`) · **Marra** (fisherwoman — `04`). Keep the most-established (Maris); rename the others.
- **Kael** (villain — `04,10`) vs **Kaelen** (harbor master/privateer, kept per CANON §3.2 — 12 files). Rename **Kael**.
- **Bran:** ancestor **Bran McCracken** (correct, keep — `00,01,03,09,10,15`) vs a **crew-member Bran** (Ch 3 collision). Rename the crew member only.
- **"Valerius" antagonist:** the King's High Inquisitor is "**Lord Valerius**" (`12`), which collides with the royal House Valerius. Note: the King is now named **King Rael Valerius** in Ch 12 (locked canon, CANON §7.8.1) — so the two Valeriuses now sit in the **same chapter**, making this collision urgent. Rename the Inquisitor to something register-matched and non-royal.
- **Decide:** approve running Maren/Mara/Marra, Kael, crew-Bran, and the Inquisitor through the **Ollama fleet** for Gaelic/coastal-register replacements before locking (house style, REVISION-PLAN §8.7).

---

## Related contradictions intentionally left in place (consequences of the above, not separate decisions)
These were **not** touched because fixing them requires the decisions above and is a drafting judgment, not a mechanical change:
- **§8.1 — Ch 2 recaps Aodh being "crowned Archon" six weeks prior** (`02` L3), duplicating Book 1's elevation. Resolves with the Ch 1 hand-off (decision #2) and the locket re-anchor (#3).
- **§8.3 — Prince/Elara identity contradiction** (`09` L31: "The Tideborn Prince wasn't a he. It's *Elara*"), which contradicts Ch 15 / CANON (the Prince is **Muirís**, Elara is the bound soul). Needs the arc-smoothing rewrite in REVISION-PLAN §8.3.
- **§8.4 — Eamon's age** ("sixteen" in Ch 2) vs. adult Baronnet (~26) per CANON §2. Left for the expansion/continuity pass.
