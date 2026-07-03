# EP1 "Power: Five" — VO / VOICE LINE LIST (local ComfyUI TTS batch)

*Planning pass — NON-GPU. Every spoken line in teleplay order, tagged by character + voice profile, for the local-TTS batch render. **Engine switched: ElevenLabs → local ComfyUI TTS. NO ElevenLabs.***

**Source:** `anime/src/ep01-script.md`. Voice targets from `anime/audio/VOICES.md` (which is BLOCKED for ElevenLabs — all IDs PENDING; we carry the **profile/target descriptions** forward as the spec the local TTS voice must match/clone). Names LOCKED per CANON.

---

## 1. VOICE PROFILES (map to a local TTS voice/clone — no locked IDs exist)

| Profile token | Character | Target (from VOICES.md / bible) | Registered in VOICES.md? |
|---|---|---|---|
| `VP-AODH-NARR` | Aodh (adult narrator, retrospective V.O.) | warm mid-tenor, dry-witted, reflective | yes (Aodh) |
| `VP-AODH-BOY` | Aodh age 10 (in-scene) | Aodh voice pitched up for a boy | yes (pitch-up variant) |
| `VP-AODH-YOUTH` | Aodh age 17–19 (in-scene) | Aodh voice, near-adult | yes |
| `VP-CIAN` | Cian (father, 40s) | precise controlled baritone; soldier's economy | yes |
| `VP-BLUE` | Master Blue | low, resonant female; stern, formidable, fair | yes |
| `VP-SORLEY` | Master Sorley | wiry, warm, rough; forge-dancer's ease | yes |
| `VP-HIGH-CLERIC` | High Cleric | aged, grave, ceremonial authority | ⚠ **NOT registered — cast/clone needed** |
| `VP-WOMAN-DREAM` | Woman in Glowing Robes (unnamed, faceless) | ethereal female, whispered/layered, reverb; alien-yet-warm | ⚠ **NOT registered** — keep UNNAMED; do not tie to a canon character |
| `VP-GATE-GUARD` | Gate Guard | warm, professional male, working-class | ⚠ **NOT registered** (minor) |
| `VP-APPRENTICE` | Apprentice (street) | young male, hurried | ⚠ **NOT registered** (minor, 1 line) |
| `VP-SORCHA` | Sorcha (tag only) | warm mature female, healer | ⚠ casting proposal only (VOICES.md) |
| `VP-REALTAN` | Réaltán (tag only) | cool, cropped, battle-mage restraint | ⚠ **NOT registered** (tag) |
| `VP-CIARA` | Ciara (tag only) | guarded, soft-spoken for her size; scarred | proposal only (VOICES.md) |

**Rule (from VOICES.md):** never render a character with an unregistered voice for final — the ⚠ profiles need a locked local-TTS voice/clone before final renders. For this pass the batch below is the **line manifest**; lock the ⚠ voices first, then batch.

**Delivery convention:** all `AODH (V.O.)` narration = `VP-AODH-NARR` (adult, retrospective). In-scene diegetic Aodh lines use the age voice (`VP-AODH-BOY` at 10, `VP-AODH-YOUTH` at 17–19).

---

## 2. ORDERED LINE LIST (batch manifest)

Format per line: `[ID] char | profile | delivery | sc/sh` then the text on its own line (render one clip per ID; repeated "Lux" motes = separate takes as noted).

### COLD OPEN
```
[VO-001] CIAN | VP-CIAN | hushed, that morning | sc1/sh7
Remember your breathing. The sphere responds to calm, focused will. Not to fear.

[VO-002] HIGH CLERIC | VP-HIGH-CLERIC | proclaim | sc2/sh7
Step forward, Baron McCracken.

[VO-003] AODH | VP-AODH-NARR | reflective | sc2/sh8
Grandfather earned two titles. Knight, for his service. Baron of the Floating Isles, for saving the crown prince's life. When he died last year, the King split them. The Knight title went to Father.

[VO-004] AODH | VP-AODH-NARR | reflective | sc2/sh8
The Baron title came to me. Not by tradition — by royal charter. Because only Grandfather's direct bloodline can break the Barrier of Oath around the islands.

[VO-005] AODH | VP-AODH-NARR | reflective, weight | sc2/sh8
And I have until my twenty-eighth birthday to claim them.

[VO-006] HIGH CLERIC | VP-HIGH-CLERIC | instruct, grave | sc2/sh9
Place your right hand upon the sphere. Recall the Light cantrip you practiced. Cast it with all your focus.

[VO-007] AODH | VP-AODH-BOY | whisper | sc2/sh10
Lux.

[VO-008] HIGH CLERIC | VP-HIGH-CLERIC | pronouncement | sc2/sh15
Magical Capacity: Legendary.

[VO-009] HIGH CLERIC | VP-HIGH-CLERIC | pronouncement, louder | sc2/sh15
Aptitude: triple-S.

[VO-010] HIGH CLERIC | VP-HIGH-CLERIC | pronouncement | sc2/sh15
Stamina: Infinite.

[VO-011] HIGH CLERIC | VP-HIGH-CLERIC | beat then the word, flat | sc2/sh16
Power… Five.

[VO-012] AODH | VP-AODH-NARR | quiet disbelief | sc2/sh16-17
Most apprentices begin at Power eight. Battle mages wield thirty or more. Five.

[VO-013] AODH | VP-AODH-NARR | dawning | sc2/sh18
A contradiction. A paradox. A future of limitations —

[VO-014] AODH | VP-AODH-NARR | turn, resolve | sc2/sh18
— wrapped in impossible potential.
```

### ACT ONE
```
[VO-015] AODH | VP-AODH-BOY | to himself | sc4/sh23
Power five. But… infinite stamina.

[VO-016a] AODH | VP-AODH-BOY | whisper, feeble | sc4/sh24
Lux.
[VO-016b] AODH | VP-AODH-BOY | whisper, feeble | sc4/sh24
Lux.
[VO-016c] AODH | VP-AODH-BOY | whisper x3, tiring-but-not | sc4/sh24
Lux. Lux. Lux.

[VO-017] AODH | VP-AODH-BOY | slow, the thought arriving | sc4/sh25
I can't hurl fireballs. But I could cast a small spell a thousand times. Ten thousand. Without ever tiring.

[VO-018] WOMAN IN GLOWING ROBES | VP-WOMAN-DREAM | ethereal, whispered | sc5/sh28
The Gemstone Core is not just a vessel — it's a battery. Store your will. Let the runes carry your voice.

[VO-019] WOMAN IN GLOWING ROBES | VP-WOMAN-DREAM | ethereal | sc5/sh29
Within the device lies a sacred lattice, where the dance of elemental spirits flows between two runes — guided by threads of ley-line resonance.

[VO-020] WOMAN IN GLOWING ROBES | VP-WOMAN-DREAM | ethereal, teaching | sc5/sh29
A mage measures a gem's might in Arcane Ampere-Hours — how much force it can release before fading. The voltage is the willpower behind the spell. The higher the voltage…

[VO-021] WOMAN IN GLOWING ROBES | VP-WOMAN-DREAM | close, fading | sc5/sh30
…the greater the command.

[VO-022a] AODH | VP-AODH-BOY | work montage, patient | sc7/sh33
Lux.
[VO-022b] AODH | VP-AODH-BOY | drop by drop | sc7/sh35
Lux. Lux. Lux.

[VO-023] AODH | VP-AODH-BOY | soft, naming it | sc8/sh37
A gem battery.

[VO-024] CIAN | VP-CIAN | measured, warm | sc8/sh39
Your grandfather once told me that limitations are just opportunities in disguise. It seems you've found yours.

[VO-025] AODH | VP-AODH-BOY | hope and doubt at war | sc8/sh39
I can't cast like other mages, Father. But through these… I think I can do something even better.

[VO-026] CIAN | VP-CIAN | quiet conviction | sc8/sh39
Then we'll find you teachers who understand not just magic, but invention. Not just power — but purpose.

[VO-027] AODH | VP-AODH-NARR | reflective | sc9/sh41
Eighteen years remained before my twenty-eighth birthday. Before the royal charter expired and the islands returned to the Crown forever.

[VO-028] AODH | VP-AODH-NARR | the creed forming | sc9/sh42
I would be clever where I could not be powerful. Prepared, where I could not be spontaneous.

[VO-029] AODH | VP-AODH-NARR | seven years on | sc10/sh45
Seven years of fundamentals at my father's estate. And now — the teachers Father promised.

[VO-030] GATE GUARD | VP-GATE-GUARD | professional, not unkind | sc11/sh47
First time in a guild city, lad?

[VO-031] AODH | VP-AODH-YOUTH | shoulders back | sc11/sh48
My first visit, yes. I'm here to study under Masters Blue and Sorley.

[VO-032] GATE GUARD | VP-GATE-GUARD | recognition, welcoming | sc11/sh48
The enchanters, eh? They've been expecting you. Welcome to Kung Key, Master McCracken. May your runes be true and your steel sharp.

[VO-033] AODH | VP-AODH-NARR | wary | sc11/sh48
He knows who I am.

[VO-034] AODH | VP-AODH-NARR | senses tingling | sc12/sh51
Arcane residue. Not the clean energy of formal spellcasting — the wild kind. Magic that clings to objects made with purpose.

[VO-035] APPRENTICE | VP-APPRENTICE | quick, hurrying on | sc12/sh52
Third floor. The Enchanter's Wing. They'll be expecting you.

[VO-036] MASTER BLUE | VP-BLUE | O.S., level | sc14/sh55
Baron McCracken.

[VO-037] MASTER BLUE | VP-BLUE | introduces | sc14/sh55
I am Blue. And this is my brother. Sorley.

[VO-038] SORLEY | VP-SORLEY | rough, warm; a slight bow | sc14/sh56
We've been expecting you. Your father's letters spoke highly of your progress. And your grandfather… Knight Caelan McCracken saved my life at the Battle of Silver Pass. It's an honor to train his grandson.

[VO-039] AODH | VP-AODH-YOUTH | earnest | sc14/sh56
I'm honored to be here, Masters. I hope to make you proud.

[VO-040] MASTER BLUE | VP-BLUE | testing | sc14/sh57
We'll see. First — show me what you've brought. Every master has their own way of testing apprentices.

[VO-041] MASTER BLUE | VP-BLUE | command | sc15/sh57
Your best work.

[VO-042] MASTER BLUE | VP-BLUE | appraising | sc15/sh59
Balance is good. Edge is sharp. The runes… practical but uninspired. A standard sharpness enchantment. Competent. Nothing exceptional.

[VO-043] MASTER BLUE | VP-BLUE | approving | sc15/sh59
Self-sustaining luminescence. Captured sunlight, stored in crystal prisms. Efficient design. You understand energy conservation. Good.

[VO-044] MASTER BLUE | VP-BLUE | murmur, gone still | sc15/sh60
This is different. Not a simple power store… there's a circuit here. Two runes working in tandem. Explain this to me.

[VO-045] AODH | VP-AODH-YOUTH | a breath, then steady | sc15/sh61
It's what I call a gem battery, Master. Most enchanters build a core — a lattice that holds magic. But by inscribing two specific runes on opposite faces…

[VO-046] AODH | VP-AODH-YOUTH | explaining | sc15/sh61
…these runes create a magical circuit. One draws power in. The other releases it. The crystal is both conductor and storage.

[VO-047] MASTER BLUE | VP-BLUE | probing | sc15/sh62
And the capacity?

[VO-048] AODH | VP-AODH-YOUTH | precise | sc15/sh62
Arcane Ampere-Hours. This one holds about fifty milliampere-hours. Three casts of a minor spell — or one moderate one.

[VO-049] MASTER BLUE | VP-BLUE | command | sc15/sh62
Show me.

[VO-050] AODH | VP-AODH-YOUTH | incantation, controlled | sc15/sh63
Lux Aeterna.

[VO-051] MASTER BLUE | VP-BLUE | reading him cold | sc15/sh64
Your power level is low. Five, if I'm not mistaken.

[VO-052] MASTER BLUE | VP-BLUE | the smallest nod | sc15/sh64
But your stamina — infinite. You can't cast directly. But through these batteries… you can achieve what others cannot.

[VO-053] AODH | VP-AODH-YOUTH | quiet, his creed | sc15/sh64
My grandfather always said limitations are just opportunities in disguise.

[VO-054] MASTER BLUE | VP-BLUE | firm, fair | sc15/sh65
You may have skill, Baron McCracken — but titles mean little in this workshop. Here you're an apprentice like any other. You start at the beginning. Regardless of bloodline or birthright.

[VO-055] AODH | VP-AODH-YOUTH | relief flooding | sc15/sh65
I understand.

[VO-056] MASTER BLUE | VP-BLUE | decided | sc15/sh65
Good. Sorley will handle your smithing. I'll teach you enchanting and combat. And we'll see if that clever mind of yours survives our regimen.

[VO-057] MASTER BLUE | VP-BLUE | act-out, weight | sc16/sh69
This is where you'll spend your waking hours. Kung Key runs on craftsmanship, Baron — and here, we craft more than objects. We craft power. Your grandfather chose well when he sent you to us.
```

### ACT TWO
```
[VO-058] MASTER BLUE | VP-BLUE | zero mercy | sc17/sh70
Again.

[VO-059] MASTER BLUE | VP-BLUE | hauls him up | sc17/sh71
Magic is a tool. But when the tool fails — and it will — you fall back on steel and skill. Your grandfather understood this. That's why he was both Knight and Baron.

[VO-060] AODH | VP-AODH-YOUTH | winded, from the dirt | sc17/sh72
Again.

[VO-061] SORLEY | VP-SORLEY | teaching over the anvil | sc18/sh73
Every piece of steel has a voice. When you strike it, it tells you if it's ready. Too cold, it cracks. Too hot, it loses its edge. Magic is the same. Learn to hear what the material is telling you — before you inscribe a single rune.

[VO-062] SORLEY | VP-SORLEY | without looking up | sc18/sh74
There. That one you heard.

[VO-063] MASTER BLUE | VP-BLUE | critical | sc19/sh75
Your runes are perfect. Technically flawless. And they lack purpose. Why this pattern? Why these symbols? You're copying what you've been taught, rather than understanding what you're creating.

[VO-064] AODH | VP-AODH-YOUTH | frustration rising | sc19/sh75
I thought precision was the point of enchanting.

[VO-065] MASTER BLUE | VP-BLUE | doctrine | sc19/sh76
Precision is the foundation. Purpose is the structure. A perfectly inscribed rune that doesn't serve the object's function is worse than no rune at all. This shield deflects attacks — and nothing else. What about absorbing impact? Distributing force? Reinforcing the wearer's stamina? A shield that stops a sword but shatters on impact is no shield at all.

[VO-066] MASTER BLUE | VP-BLUE | landing it | sc19/sh76
This is purpose. Every rune serves the shield's one goal: to protect its bearer. Completely.

[VO-067] MASTER BLUE | VP-BLUE | montage V.O. | sc20/sh77
Your weakness is your strength. Other mages are limited by their own power. You are limited only by your preparation — and your creativity.

[VO-068] AODH | VP-AODH-NARR | reflective | sc20/sh80
In Kung Key there was no separation between the crafts. Smithing informed enchanting. Enchanting enhanced combat. And combat taught you what actually worked.

[VO-069] SORLEY | VP-SORLEY | letting silence sit first | sc21/sh84
Your grandfather came to me once with a similar problem. Armor that could withstand both physical and magical attack — for the royal guard. We failed seven times before we succeeded.

[VO-070] AODH | VP-AODH-YOUTH | looking up | sc21/sh84
What changed on the eighth try?

[VO-071] SORLEY | VP-SORLEY | the key | sc21/sh84
We stopped trying to make one perfect piece… and started making a system.

[VO-072] AODH | VP-AODH-YOUTH | seeing it | sc21/sh85
It's part of a larger enchantment. The power isn't in each scale — it's distributed across the whole armor.

[VO-073] SORLEY | VP-SORLEY | sly look | sc21/sh85
Exactly. Sometimes the answer isn't making one thing stronger. It's a network — where each part supports the others. Your gem batteries could work the same way. Instead of one powerful crystal… many small ones, working together. A network of power, rather than a single source.

[VO-074] MASTER BLUE | VP-BLUE | simply, then deadpan | sc23/sh90
You're learning. But remember — innovation without purpose is just novelty.

[VO-075] SORLEY | VP-SORLEY | quiet reverence | sc24/sh92
Your grandfather was like you. Not in power or skill — in temperament. He saw connections where others saw boundaries. They remember the warrior. The hero who saved the prince. But Caelan McCracken was a craftsman of peace as much as war.

[VO-076] SORLEY | VP-SORLEY | into the memory | sc24/sh93
When he surrendered your ancestral lands for the Triple Floating Islands, it wasn't just the reward. The King wanted to give him an Earldom to match his deeds. Caelan refused. He said—

[VO-077] SORLEY | VP-SORLEY | quoting Caelan | sc24/sh93
Let my house rise above the earth, so no king may ever fear us — and no enemy ever touch us.

[VO-078] AODH | VP-AODH-YOUTH | quiet | sc24/sh93
I never thought of him that way.

[VO-079] SORLEY | VP-SORLEY | gentle | sc24/sh94
Few do. He understood that sometimes the greatest power comes from stepping outside the established order.

[VO-080] AODH | VP-AODH-NARR | realization | sc24/sh94
Kung Key existed outside that order too. A city run by craftsmen, where skill mattered more than bloodline. Was that why he sent me here? Not just to learn enchanting and smithing —

[VO-081] AODH | VP-AODH-NARR | landing | sc24/sh94
— but to learn a different way of wielding power.

[VO-082] MASTER BLUE | VP-BLUE | plain | sc25/sh96
You're ready.

[VO-083] AODH | VP-AODH-YOUTH | blinking | sc25/sh96
Ready for what?

[VO-084] MASTER BLUE | VP-BLUE | recognition | sc25/sh96
Your journeyman trial. We've watched you these months. You've mastered the technical skills. More importantly — you think like a craftsman. Connections between disciplines. Purpose before perfection. That piece was in none of your father's letters. You designed it yourself — Sorley's metallurgy, your enchanting. That's the mark of a master craftsman, not a skilled apprentice.

[VO-085] AODH | VP-AODH-YOUTH | pride, then apprehension | sc25/sh96
I still have so much to learn.

[VO-086] MASTER BLUE | VP-BLUE | over her shoulder | sc25/sh96
You always will. That's the nature of mastery. The guilds have approved your journeyman status. You'll be sworn in tomorrow.

[VO-087] MASTER BLUE | VP-BLUE | ceremonial | sc26/sh98
By the fire that tempers steel, and the runes that give it purpose — we recognize Aodh McCracken as a journeyman of the crafts.

[VO-088] SORLEY | VP-SORLEY | blessing | sc26/sh98
May his hands create what his mind envisions. And may his creations serve the greater good.

[VO-089] AODH | VP-AODH-NARR | weight of legacy | sc27/sh100
My grandfather gave everything for the islands. My father surrendered his own title to make sure I could claim them.

[VO-090] AODH | VP-AODH-NARR | resolve | sc27/sh101
I am that heir. Eleven years, until my twenty-eighth birthday. Eleven years to stand before the Barrier of Oath and claim my birthright. But first — I prove myself worthy of it.

[VO-091] AODH | VP-AODH-NARR | naming himself | sc27/sh102
No longer just a noble heir. A craftsman of power. A weaver of steel and spell.

[VO-092] AODH | VP-AODH-NARR | third-person creed | sc28/sh104
The Clever Baron would claim his birthright.

[VO-093] AODH | VP-AODH-NARR | button | sc28/sh104
But first — he would prove himself worthy of the name.
```

### NEXT-EPISODE TAG (Ep2 tease)
```
[VO-094] SORCHA | VP-SORCHA | V.O., skeptical | sc29/sh106
A Baron who can't cast proper magic?

[VO-095] RÉALTÁN | VP-REALTAN | V.O., flat fact | sc29/sh107
The guild says he tested at Power five.

[VO-096] CIARA | VP-CIARA | V.O., guarded demand | sc29/sh107
Then I want to see it. I need to know what I'm counting on.

[VO-097] AODH | VP-AODH-NARR | trailer tag | sc29/sh108
Next time, on The Clever Baron — "The Red Fox Inn."

[VO-098] AODH | VP-AODH-NARR | tag line | sc29/sh109
Trust isn't given on the road. It's earned.
```

---

## 3. COUNTS (for TTS batch sizing)

- **Total VO line entries:** **98** (VO-001…VO-098; note VO-016 = 3 takes, VO-022 = 2 takes → **101 discrete TTS clips**).
- **By character:** Aodh **43** (NARR 21 / BOY 9 / YOUTH 15 — includes mote takes) · Master Blue **25** · Sorley **11** · High Cleric **6** · Cian **3** · Woman in Glowing Robes **4** · Gate Guard **2** · Apprentice **1** · Sorcha **1** · Réaltán **1** · Ciara **1**.
- **Voice profiles needed:** **13** (3 Aodh variants + Cian, Blue, Sorley, High Cleric, Woman-Dream, Gate Guard, Apprentice, Sorcha, Réaltán, Ciara).
- **⚠ Profiles NOT yet registered — LOCK a local-TTS voice/clone before final render:** High Cleric, Woman-Dream, Gate Guard, Apprentice, Réaltán (Sorcha/Ciara are casting-proposals only). The 6 lead/master voices (Aodh×3, Cian, Blue, Sorley) have VOICES.md targets to clone against.
- **Processing:** none required for Ep1 (no antagonists present). Woman-Dream gets a light reverb/layer pass in edit (not a different voice) — logged in CUES.md.
