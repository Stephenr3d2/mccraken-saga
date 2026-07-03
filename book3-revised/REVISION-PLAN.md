# REVISION / EXPANSION PLAN — Book 3: *The Blade and the Crown* (Crown / Riven + Prince Theo)

*Planning pass only — no full chapters drafted here (the one existing opening chapter is carried in, lightly cleaned; see §5). No edits to CANON.md / CORE.md / book1-revised / book2-revised / anime. Cites CORE.md (invariants), CANON.md (ledger §1–§8, esp. §3.5 / §4 / §5). Written 2026-07-02 from a read-only stdlib extraction of `The Blade and Crown rd.docx`, the existing draft `book3/src/01-chapter-01.md`, and Book 2's Riven-thread finale (`book2-revised/src/` Ch 15, 17, 19).*

*Genre contract (binding, CORE §2): **grounded political-military fantasy** — no stat blocks, no gem-tech focus (that register belongs to Aodh/Sky), tight tactical and moral drama. This is the trilogy **finale**: it must resolve the whole saga and pay off both Book 1 (Aodh/Sky) and Book 2 (Eamon/Sea) while staying Riven-and-Theo's book.*

*Theme (CORE §4): "kings aren't made by crowns — they're forged in the fire of hard choices"; **mercy as strength**, not weakness.*

---

## 0. Headline measurements & the single biggest structural fact

- **Source novelette measured:** `The Blade and Crown rd.docx` = **398 paragraphs, 3,222 words**. **3 chapters**, titled *"The Blade and the Crown: A McCracken Campaign," by Ashley Rayne*. (Encoding note: the docx uses curly quotes/apostrophes that render as `�` in the raw extract — cosmetic only; the prose is intact.)
- **The existing draft `book3/src/01-chapter-01.md` ("The Sword and the Sun," ~1,050 words) is NOT the novelette's Chapter 1.** It is a *newer, better* opening written to pick up Book 2's finale hook. It is clean and plan-consistent (see §5) and is **carried into `book3-revised/src/01-chapter-01.md`**. The novelette's own Ch 1 ("The Prince's First Cut") slots *after* it, folded into the new Ch 2.
- **The single biggest fact:** the source novelette is a **compressed three-campaign skeleton** — it races through an entire arc (Blackcrag → the frame/investigation → Fort Ember) in 3,222 words, and it **stops before the finale**. It never names the mastermind, never stages the sky-sea-crown convergence, and never resolves the trilogy. **So the job here is ~15% cleanup and ~85% net-new construction:** the novelette gives Part I and Part II as dense summary; **all of Part III (the convergence that resolves the saga) must be built from the Book 2 on-ramp.** This is the opposite of the Book 2 job (which was mostly dramatizing existing text). Book 3 needs *invention*, gated by the canon anchors below.

### Source map — what the novelette + existing Ch 1 actually contain

| # | Title | Words | Beats present | Notes / issues |
|---|---|---|---|---|
| (new) | **The Sword and the Sun** *(existing `book3/src` draft, not in novelette)* | ~1,050 | Riven arrives at the capital; finds Theo bookish in the library; the "**I'm here to make you strong, not hard**" thesis scene; seeds sky-sea-crown, Earl Gorim at Blackcrag, and the faceless "groom." | **Clean, plan-consistent, carried in as Ch 1** (§5). Picks up Book 2's finale cleanly (first meeting, *before* training). |
| 1 | The Prince's First Cut | ~1,700 | Obsidian Courtyard sparring (courtly duelist vs. real war; "mercy can be a weapon too"); the **decree** — Earl Gorim seizes the Westerlands Granary, raises the Shattered Crown; King orders Theo to lead the Sun Legion (**capture Gorim alive**); retinue assembled — **Varek** (infantry), **Ilona** (rangers), **Corin** (bodyguard); 5-day march; campfire "do you dream of them"; the **Serpent's Throat** aqueduct infiltration; Theo's first blood + **spares a conscript**; the three-angle assault takes Blackcrag; Theo **spares Gorim** in the granary tower ("justice stronger than vengeance"). | Whole campaign compressed. Theo's sword = "gift on his **sixteenth** name-day" (he's 17 — fine). This is **Part I** (Chs 2–6 in the outline). |
| 2 | The Blood Price of Mercy | ~1,050 | Court whispers ("the boy is weak"); **Gorim murdered in his cell** (Shattered Crown sigil carved; guards vanished); **House Vael framed** (Sea-branch bridge); King orders Theo to investigate; **Lyra Vael's** intercepted kelp-seal letters (the frame); the docks investigation finds the missing guards **turned into Hollow Tide puppets** (Black Bloom, Void Pearl) *inside the capital*; House Vael cleared; King: "**mercy has a price.**" | Part II (Chs 7–10). Confirms Shattered Crown ↔ Hollow Tide seam from the Crown side (CANON §5). |
| 3 | The Edge of the Throne | ~1,100 | **Fort Ember** garrison surrenders without a fight — **trained soldiers, an insider betrays the Crown**; King sends Theo **alone** (isolation test); Riven gives him a **locket keyed to her blade**; at the fort the enemy wants to **convert** Theo, not kill him (order-without-mercy temptation); Theo refuses, offers redemption, disarms the commander ("**mercy is not weakness, it's strength**"); garrison lays down arms; Riven arrives at dawn; "**You're ready. For the throne.**" | Part II close (Chs 11–12). Names "**Lord Harlowe's cousin**" as the fort commander — a Sea→Crown bridge (see §7). **Ends the novelette — no finale exists past this point.** |

**Total novelette ≈ 3,222 words / 3 chapters. Existing Ch 1 ≈ 1,050 words.** Everything from the mastermind reveal onward is unwritten.

---

## 1. The on-ramp from Book 2 (what Part III must honor)

Book 2's Riven thread ends with a hard, specific Book-3 hook (`book2-revised/src/` Ch 15 "The Sword from the Capital," Ch 17 "The Cracked Crown," Ch 19 "The Tideborn Rises"). Locked facts Book 3 inherits:

1. **The seam is real, and it's one weapon, not two cults.** The Shattered Crown (Crown) and the Hollow Tide (Sea) are welded halves of a single design; Aodh's Book-1 war scattered the **Shadow Hand** east, and those leavings became the Shattered Crown's seed (Book 2 Ch 15). "**Sky and sea and crown, all three struck at once, and none of the three thinking to compare notes.**"
2. **The Welder is captured (a "hand, not a head").** In Book 2 Ch 17 Riven takes the Welder — court-trained, smooth, unafraid — alive. He will not name his master, but taunts Riven with the shape of him: *"Look at the men your King trusts most… one of them looked at your family a long time ago and decided you were a weapon he could turn."* He calls the master **"the groom"** and the seam **"a marriage."** **This is the withheld antagonist of Book 3 (§8).**
3. **Riven rides east at dawn**, after Eamon comes up from the sea, bound for the capital, for **Prince Theo**, for "**whatever's waiting close to the throne.**" The grey horse, the twin Sky-Iron blades, the coast road. Book 3's existing Ch 1 lands her arrival.
4. **Riven carries a changed heart.** She witnessed Eamon win the greatest battle of the coast **with no blade at all** (Book 2 Ch 19) — "she would carry the memory of it into every hard choice of the reign she was riding home to shape." This is the seed of Book 3's thesis: mercy/release as strength, imported from the Sea branch into the Crown.
5. **The letters motif.** "Mother was right to make us write letters. It's the only reason we'll win." The three siblings comparing notes across three fronts is the structural weapon that defeats a mastermind whose entire plan is *division*. **Part III's climax must turn on this.**

---

## 2. FULL chapter-by-chapter outline (recommended 22-chapter build)

*Three-part structure inherited from the novelette's three chapters, each expanded into a movement; Part III is net-new, built on the §1 on-ramp. Close-third on Riven throughout (Theo as the deuteragonist she is forging), honoring the Crown genre contract. `[N]` = novelette source chapter; `[B2]` = Book 2 on-ramp; `[NEW]` = net-new to reach the finale.*

### PART I — THE FORGING (arrival + the Blackcrag campaign; mercy tested for the first time)

1. **The Sword and the Sun** — *[carried in, §5]* Riven arrives; the library; "strong, not hard"; sky-sea-crown + Gorim + the groom seeded.
2. **The Obsidian Courtyard** — *[1]* training begins; the courtly-duelist-vs-real-war sparring; "mercy can be a weapon too"; the court's whispers turn on the soft prince ("*the boy is weak*"). Establish Varek/Corin/Ilona as characters, not just names.
3. **The Sun Legion's Charge** — *[1]* the decree: Gorim seizes the Westerlands Granary, raises the Shattered Crown, executes the tax-collector; King Rael orders Theo to lead the legion and **take Gorim alive**; the retinue assembled. The King's real motive: a test of the heir (and of the McCracken sword at his back).
4. **Five Days West** — *[1]* the march; Riven teaches Theo to read ground, birds, dust, river-crossings; the campfire "**do you ever dream of them?**" scene; Theo's dread of his first killing.
5. **The Serpent's Throat** — *[1]* the collapsed-aqueduct infiltration under Blackcrag; the trapped tunnel; the fight in the dark; Theo takes his **first blood** and, at the end of it, **spares the conscript** ("I'm just a farmer, Gorim took my son").
6. **The Mercy of Blackcrag** — *[1]* the three-angle assault (Varek feints, Ilona's fire-arrows, Riven-and-Theo through the Throat); Theo corners Gorim burning the last granary; **refuses to execute him** — "justice is stronger than vengeance"; Blackcrag falls; "for the first time, he sounded like a king." **First campaign won by mercy.**

### PART II — THE BLOOD PRICE (the enemy is already inside; mercy's cost)

7. **Ash in the Mouth** — *[2]* the return; the clemency hailed publicly, rotted privately; **Gorim found murdered in his cell** (Shattered Crown sigil carved, guards vanished); **House Vael framed**; the King orders Theo to run the investigation — "*real* justice, not the kind that lets enemies plot in the dark."
8. **The Kelp-Thread Seal** — *[2] / [B2]* **Lyra Vael's** smuggled letters (the Sea→Crown bridge, CANON §5): House Vael is framed; the Shattered Crown is destabilizing coast and capital *as one design*. **Riven's Book-2 knowledge pays off on-page** — she already saw this seam at McCracken Port; now the court has to believe her.
9. **The Turned** — *[2]* the underbelly hunt (docks, alchemist's quarter, the ruins under the old granary); the missing guards found **hollowed into Hollow Tide puppets** — Black Bloom, Void Pearl dust — *inside the capital*. The sea-cult has reached the throne. Horror-tinged, but grounded (no gem-tech).
10. **The Court of Knives** — *[2]* fallout; House Vael cleared and restored; the King's cold "**mercy has a price**"; the court's factions map out; **Riven's own name is weaponized against her** ("sister to the Archon, sister to the Baronnet — whose realm does she really serve?"); the groom's hand is *felt* moving the pieces, never seen. **First on-page Riven interiority on being a weapon vs. a person.**
11. **The Empty Fort** — *[3]* Fort Ember surrenders without a fight; the attackers are **trained soldiers, not rebels** — an insider betrays the Crown; the King sends Theo **alone** ("prove you can command without your sister's sword"), his suspicion of the McCracken name naked now; Riven gives Theo the **locket keyed to her blade**.
12. **The Recruitment** — *[3]* Theo alone in the silent fort; the garrison wants to **convert** him — the seduction of order-without-mercy, a throne that doesn't ask him to bleed; he **refuses**, offers redemption not slaughter, disarms the commander — "**mercy is not weakness. It's strength.**" Riven arrives at dawn (the locket). "**You're ready. For the throne.**" **The forge is nearly complete — but Theo is being made ready for a test the novelette never staged.**

### PART III — THE CONVERGENCE (net-new; the sky-sea-crown finale that resolves the trilogy)

13. **Three Letters** — *[NEW] / [B2]* Riven assembles the whole pattern: sky/sea/crown attacked at once, by design, to make three siblings fight three wars alone. **Letters arrive from Aodh (Sky) and Eamon (Sea)** — the family compares notes across the realm (the motif, §1.5). The Welder's warning drives Riven's hunt for the head. **The mastermind's whole strategy — division — meets the one thing it can't beat: a family that writes letters.**
14. **The Man the King Trusts** *(THE REVEAL)* — *[NEW]* the groom is unmasked (identity is an **open decision**, §8): court-trained, close to the throne, patient past all patience; his long game to divide the McCrackens and strike three fronts; **his tie back to the Shadow Hand / Áinfean** (Book 1 payoff) and to the deposed pre-Valerius line the Shattered Crown wants restored. Withheld name lands here.
15. **The Dark of the Moon** — *[NEW]* the coordinated strike falls on **all three fronts at once**; the capital front opens (a coup timed to a moment the realm can't answer three ways); King Rael imperiled; Theo and Riven walk into the trap the whole book has been building.
16. **The Sky Comes Down** *(Book 1 payoff)* — *[NEW]* **Aodh's front held by ingenuity** (his signature — gem-battery *networks*, not brute power; the same lesson that won Book 1), freeing him to send aid: Sky-Iron, whale-riders, and a gem-battery gift that turns the capital fight. Seen from **Riven's grounded POV** (awe, not stat-blocks — genre contract). Sky-Crown convergence.
17. **The Sea Comes Up** *(Book 2 payoff)* — *[NEW]* **Eamon's front held** — the freed coast (Book 2's peace) holds against the last Hollow Tide surge; Eamon brings **the Sea's wisdom**, not just its swords: "power is release, not control." His counsel reframes Theo's coming choice. Sea-Crown convergence. The three siblings, for the first time since childhood, on one field.
18. **The Obsidian Courtyard Runs Red** — *[NEW]* the coup breaks open; Riven's **twin-blade mastery** at full (the technique the Sea-cast couldn't counter in Book 2, now against courtly assassins); the King **falls / is gravely struck**; the groom moves to seize the throne "for the true line."
19. **The Weight of the Crown** *(the thesis climax)* — *[NEW]* Theo's climactic **hard choice**: he can win by becoming the monster the groom insists a king must be — or pay the harder price of mercy and win the realm's *heart* instead of its fear. He chooses mercy at a cost that is real (not free). **The mastermind is undone by unity + mercy, not by matched cruelty** — his division-weapon shatters against a family and a prince who refuse to be hardened. Riven's Book-2 memory (a battle won by no blade) pays off directly.
20. **The Blade and the Crown** — *[NEW]* Theo crowned (King Rael's fate is an **open decision**, §8); the **three siblings reunited**; sky-sea-crown balance restored by the *guardians*, not the rulers (saga throughline, CORE §4); **Riven's name-arc resolves** — she stops being a weapon others wield and becomes the person who chooses whose back to guard.
21. **What the War Stole Back** — *[NEW]* falling action; the court remade; mercy institutionalized as policy, not sentiment; the cost tallied (who was lost in the coup); disposition of the loose Book-1 thread (**Áinfean / the Shadow Hand remnant** — cut, or left as a whispered coda).
22. **Epilogue: The Sun and the Three** — *[NEW]* the saga's spine lands — "limitations are just opportunities in disguise"; guardianship over rulership; the generational legacy loop echoed (a crown *forged*, not inherited); the three branches at peace; final image rhyming with the trilogy's open. **End of the saga.**

**One-line beat list (for quick reference):**
1 Arrival/"strong not hard" · 2 Training + court whispers · 3 The decree + retinue · 4 The march · 5 Serpent's Throat / first blood / spares a conscript · 6 Spares Gorim / Blackcrag falls · 7 Gorim murdered / House Vael framed · 8 Lyra's letters / the seam · 9 Turned guards in the capital · 10 Court of knives / Riven weaponized · 11 Fort Ember / sent alone · 12 Conversion refused / "ready for the throne" · 13 Three letters / family compares notes · 14 **The groom unmasked** · 15 Three fronts at once / coup opens · 16 **Sky answers** (Aodh) · 17 **Sea answers** (Eamon) · 18 Courtyard runs red / King falls · 19 **The hard mercy** (thesis climax) · 20 Theo crowned / siblings reunited / Riven's arc · 21 Denouement / loose threads · 22 Epilogue / saga resolves.

---

## 3. LENGTH PLAN THAT SCALES (the length pick just sets chapter count)

The 22-chapter master outline above is the spine. The same beats compress or split cleanly. Pick a target; the map below sets the chapter count.

### Option A — ~50–60k, **16 chapters** (tight; matches the leaner end of Book 2)
Merge these beats:
- **Ch 2+3** → "The Courtyard and the Charge" (training + decree + retinue).
- **Ch 4+5** → "West of the Sun" (march + Serpent's Throat).
- **Ch 8+9** → "The Frame and the Turned" (Lyra's letters + puppets in the capital).
- **Ch 13+14** → "Three Letters, One Hand" (family compares notes + the reveal).
- **Ch 16+17** → "The Siblings Answer" (Sky and Sea payoffs in one chapter).
- **Ch 21+22** → single closing chapter + short epilogue.
Result: **16 chapters × ~3.4k ≈ 54k.** Risk: the Sky/Sea payoffs (merged Ch 16+17) get *cramped* — the two branches you spent two books building each get half a chapter to converge.

### Option B — ~70–90k, **24–28 chapters** (full finale weight; my recommendation lands here)
Keep all 22, lengthen to ~3.3–3.7k, **and** split/add:
- **Split Fort Ember** into two (the empty fort / the recruitment) for dread.
- **Add a court-intrigue chapter** in Part II (the councilors, the factions, the Queen or the regency question) — the Crown genre wants real politics, not just battles.
- **Add a Theo-POV interlude** (one chapter) so the reader feels the forge from the inside before the finale.
- **Give Aodh and Eamon each a fuller arrival** in Part III rather than a single beat apiece.
- Optionally split the finale coup (Ch 18–19) across three chapters.
Result: **24–28 chapters × ~3.2–3.4k ≈ 78–92k.**

### RECOMMENDATION → **~75–80k, 22 chapters (the master outline as written).**
Reasoning:
1. **It's the finale.** It must resolve three branches and pay off Book 1 *and* Book 2 on-page; 54k cannot give Sky and Sea their due (Option A's cramped merge proves it).
2. **The genre contract is "tight."** Grounded political-military fantasy resists 90k bloat; padding the court scenes to hit 90k risks the drift Book 2 was warned about.
3. **Trilogy symmetry.** Book 1 (~revised) and Book 2 (~60–70k target) sit in this band; a ~78k capstone reads as the biggest of the three without ballooning.
So: build the **22 chapters at ~3.5k average**. If the user wants more, take the Option-B splits (add the court-intrigue + Theo-POV chapters first — they add the most value); if less, take the Option-A merges (merge Ch 2+3 and Ch 21+22 first — they cost the least).

---

## 4. Continuity anchors vs. CANON (the guardrails for the net-new Part III)

**Cast (CANON §3.5) — use exactly:** Riven McCracken (~23, youngest sibling, twin Sky-Iron blades, forearm scar, "the McCracken girl"); Prince **Theo Valerius** (17, heir to the Sun Throne); King **Rael Valerius** (§7.8.1); **Captain Varek** (infantry veteran of the Gorlak Wars); **Lady Ilona** (ranger commander); **Sergeant Corin** (bodyguard, ex-gladiator); **Earl Gorim of Blackcrag** (rebel, murdered mid-book); **Lord Ceallach** (King's High Inquisitor, renamed from "Lord Valerius" in Book 2 §3.7 — *note: he is the strongest existing candidate for the groom, §8*); **House Vael / Lyra Vael** (Sea→Crown bridge, §5).

**Geography (CANON §4):** the **Sun Throne** (banner: golden sun on crimson); the **Obsidian Courtyard**; **Blackcrag Keep** (basalt cliff, ravines); the **Westerlands** granary; **Fort Ember**. The **Serpent's Throat** (collapsed aqueduct under Blackcrag) is a novelette coinage — add to CANON §4 on the reconciliation pass.

**Cross-branch tissue (CANON §5, must hold):** Shattered Crown ↔ Hollow Tide are one coordinated design; House Vael appears in both Sea and Crown; the Shadow Hand's Book-1 leavings seeded the Shattered Crown; Áinfean escaped west (Book 1). **These are the threads Part III weaves into the finale.**

**Timeline (CANON §2):** Book 3 ≈ year 30, same era as / shortly after Book 2. Riven ~23, Theo 17. Aodh is **Archon** (not Earl); Eamon is the settled **Baronnet** of a healed coast.

**Magic-system discipline (CORE §2, §5 — CRITICAL):** Book 3 is **grounded** — no four-stat blocks, no AAh/voltage, no on-page gem-crafting. When Aodh's aid arrives in Part III (Ch 16), it is seen from **Riven's outside POV as awe and effect**, never as stat-play. The gem battery is a *gift and a weapon in the story's hands*, not a mechanic on the page. This is the line that keeps the finale in the Crown register while still paying off the Sky branch.

**Theme discipline:** every hard-choice beat must cost something. Book 2 warned that "heal/witness, don't destroy" can read as one puzzle solved repeatedly — Book 3's version ("mercy as strength") must **vary its execution** (Theo spares a conscript / spares Gorim / refuses conversion / makes the final costly mercy) and let at least one mercy **fail or cost innocent life** (Gorim's murder *is* the price of the Blackcrag mercy — lean into that, don't soften it).

### Withheld-information to preserve (like Muirís in Book 2)
1. **The groom's name/identity is WITHHELD until the Ch 14 reveal.** Refer to him only as "the groom," "the head," "the man the King trusts," or an epithet through Chs 1–13. Do not leak the name in front matter or dev-notes in reader builds (Book 2's lesson, §3.7 discipline). This is the book's central mystery.
2. If the groom is a **hidden heir of the deposed line** (§8 option), that is a *double* reveal (identity + bloodline) — stage it as two turns, not one.
3. **The scope of the sky-sea-crown design** (that it's one weapon, not three wars) is known to the *reader* from Book 2 but must be *proven to the court* across Part II — Riven's credibility is a withheld payoff (the court disbelieves her until Ch 14).

---

## 5. Reconciliation of the existing opening chapter

**Two different Chapter 1s exist:**
- **`book3/src/01-chapter-01.md` — "The Sword and the Sun"** (~1,050 words): Riven's *arrival* at the capital, the library first-meeting, the "strong not hard" thesis. Written to pick up Book 2's finale (references Eamon's "sky and sea and crown" letter; Earl Gorim sharpening his knife at Blackcrag; Riven ~23, Theo 17; twin Sky-Iron blades from Aodh). **Clean, on-register, canon-consistent.**
- **The novelette's Ch 1 — "The Prince's First Cut"**: opens *later*, mid-training, with the Blackcrag campaign already announced.

**Decision:** **"The Sword and the Sun" is carried in as `book3-revised/src/01-chapter-01.md`** (done — verified clean, light cleanup only: added a canon-anchor header comment, aligned the chapter heading to the `## **Chapter N: Title**` house style used in `book2-revised/src/`). It is the truer opening — it lands Riven's arrival as the payoff Book 2 set up, and it slots *before* the novelette's content chronologically. **The novelette's "The Prince's First Cut" is folded into the new Ch 2 ("The Obsidian Courtyard").**

**Archive:** the original `book3/src/01-chapter-01.md` and the source novelette `The Blade and Crown rd.docx` are **retained, not deleted** — `book3/src/` becomes the archived drafting layer (parallel to how `book2-revised/archive/` preserves Book 2's source Ch 1). No discrepancy to flag; the carry-in is faithful.

---

## 6. How the work orders when Phase 3 executes (dependencies)

1. **Lock the open decisions (§8) FIRST** — especially the groom's identity, King Rael's fate, and the length target. Part III cannot be drafted until the mastermind is chosen; almost every net-new chapter references him.
2. **Canonize novelette coinages** — the Serpent's Throat, the Westerlands granary specifics, the Fort Ember commander (Harlowe's cousin — §7) — into CANON §4 and cross-check the Harlowe cross-branch tie against Book 2.
3. **Draft Part I (Chs 2–6)** by dramatizing the novelette's Ch 1 to scene level (the same operation Book 1/2's back halves got).
4. **Draft Part II (Chs 7–12)** from the novelette's Chs 2–3, threading Riven's Book-2 credibility.
5. **Build Part III (Chs 13–22)** net-new against the §1 on-ramp and §4 anchors.
6. Front/back matter + a generalized build script (Book 1's `build_book1_docx.py` is Book-1-specific — CANON §8; still needs generalizing before any book auto-builds to `.docx`).

---

## 7. Continuity risk register (Book 3 ↔ CANON / Books 1–2)

**🔴 = must resolve · 🟠 = collision/readability · 🟡 = canonize/verify.**

- **🔴 7.1 — The mastermind does not exist yet.** The novelette stops before the finale; the "groom" is only a Book-2 taunt. **Part III must invent him within the §1/§4 guardrails.** Highest-stakes decision (§8.1).
- **🟠 7.2 — Fort Ember commander = "Lord Harlowe's cousin."** The novelette (Ch 3) ties the traitor commander to **Lord Harlowe** — a Book 2 Sea character (spice-schemer, ended under house arrest, *redeemed*). A treacherous Harlowe *cousin* in the Crown military is a usable Sea→Crown bridge, but verify it doesn't muddy Harlowe's Book-2 redemption. *Rec: keep the cousin as a distinct branch of the family (the traitor is the un-redeemed relation), or rename to avoid dragging Harlowe's arc. Confirm.*
- **🟠 7.3 — "Trained soldiers betraying the Crown" needs a source.** The novelette's insider-betrayal (Fort Ember) implies a defection network inside the royal army. This should tie to **the Shadow Hand remnant / the groom** (Book 1 payoff), not be a free-floating mystery. Fold into §8.1's answer.
- **🟡 7.4 — Serpent's Throat / Westerlands granary / Fort Ember** are novelette coinages consistent with the Crown register — add to CANON §4.
- **🟡 7.5 — Theo's ceremonial sword = "sixteenth name-day" gift** (novelette Ch 1) while he's 17 now — consistent, no fix.
- **🟡 7.6 — Genre-contract drift risk in Part III.** The Sky payoff (gem batteries, whale-riders) and Sea payoff (tide-magic) will *tempt* the prose toward LitRPG/gothic registers. Keep them at **Riven's grounded outside-POV** (§4). This is the single most likely craft failure in execution — flag hard for the drafting agent.
- **🟡 7.7 — Áinfean's disposition.** Book 1's Dark Elf Archmage escaped west to Darkelf Hollow and is the loose Sky thread. Decide whether she is the *power behind the groom* (ties Book 1 → Book 3 tightly) or stays a separate coda (§8.2).
- **🟡 7.8 — Riven–Theo relationship register.** Ages 23 / 17, mentor/guardian dynamic. The "groom / marriage" motif is the *enemy's* metaphor and must not bleed into a Riven–Theo romance. *Rec: keep it strictly mentor/forged-bond, no romance. Confirm (§8.5).*

---

## 8. OPEN DECISIONS for Stephen (lock before Part III drafts)

1. **WHO is "the groom" (the mastermind)?** *[highest priority — Part III depends on it]*
   - **(a) Lord Ceallach, the King's High Inquisitor** — already canon (Book 2 §3.7), court-trained, cold, close to the throne, cross-branch (he appeared at the coast). Cleanest fit for "the men your King trusts most."
   - **(b) A hidden heir of the deposed pre-Valerius line** — the man the King trusts is secretly the blood the Shattered Crown wants restored, playing a two-century-patient game. Strongest thematic irony; a double reveal.
   - **(c) A surviving Shadow Hand spymaster / agent of Áinfean** — ties Book 1 tightest; the war's loose end become the finale's hand.
   - **(d) A fusion (my recommendation):** **Lord Ceallach, revealed to be both** the last hidden heir of the deposed line **and** the Shadow Hand's surviving head — one man who links Book 1 (Shadow Hand/Áinfean), Book 2 (the Inquisitor at the coast), and Book 3 (the throne). Maximum convergence, one villain, no new cast.
   - *Rec: **(d)**.*
2. **Does Áinfean (Book 1 Archmage) appear?** (a) power behind the groom (Sky→Crown tie); (b) separate whispered coda; (c) not at all. *Rec: (a) light — she is the groom's distant patron, off-page, closing the Book-1 loop without a second climax.*
3. **King Rael Valerius's fate.** (a) falls in the coup → Theo crowned king by a hard choice (max "forged" theme); (b) survives, gravely, → Theo proven as heir-regent; (c) abdicates. *Rec: (a) — the crown must cost something; the novelette already points at "ready for the throne."*
4. **Length target** → sets chapter count (§3). *Rec: ~75–80k / 22 chapters.*
5. **Riven–Theo relationship.** Mentor/guardian only, or is there a romantic thread? (Ages 23/17.) *Rec: mentor/forged-bond only, no romance — the "marriage" motif stays the enemy's.*
6. **On-page sibling convergence.** Do Aodh and Eamon appear **on-page** in the finale (Chs 16–17), or pay off via **sent aid + letters** only? *Rec: on-page but brief — the capital is the stage; they arrive for the climax, they don't co-lead it (genre contract keeps it Riven/Theo's book).*
7. **Fort Ember commander** — keep the "Harlowe's cousin" tie (§7.2) or rename to protect Harlowe's Book-2 redemption? *Rec: keep as a distinct, un-redeemed branch of the family — a small, sharp Sea→Crown bridge.*
8. **Numbering/carry-in confirmation** — confirm "The Sword and the Sun" as Ch 1 (done) and the novelette's "The Prince's First Cut" folded into Ch 2 (§5). *Rec: as done.*

---

## 9. Deliverables when Phase 3 executes
1. Revised, ebook-ready Book 3 manuscript as **new files** in `book3-revised/src/NN-chapter.md` (Ch 1 already carried in); source `.docx` and `book3/src/` untouched (archived).
2. All §7 risks resolved; §8 decisions locked; CANON §3.5/§4/§5 updated with Book-3 coinages, the groom's identity, and the finale's convergence facts; CANON §8 change-log entry per lock.
3. Part III built to the §1 on-ramp; word count in the chosen band (§3, rec ~75–80k / 22 chapters).
