# AGENTS — McCracken Saga Coordinator Fleet

*Library index for quick lookup. All agents installed in `.claude/agents/`. Dispatch by name to execute tasks.*

---

## Quick Reference (11 agents)

| Agent | Role | Task | Status |
|-------|------|------|--------|
| **anime-coordinator** | Schedules scripts, storyboards, assets; coordinates audio/video | Orchestrate anime Ep1-8 production | ✅ Ready |
| **video-producer** | Renders Routes C→B→A to EXR; composits FX layer | Render Ep1 frames + upscale/interpolate | 🔄 Live |
| **audio-producer** | Composes music, scores, VO scripts, audio stems, roster voices | Music generation + VO extraction + F5-TTS samples | 🔄 Live |
| **comfyui-fixer** | Diagnoses/fixes ComfyUI port 8188 issues | Start service, validate GPU/VRAM | 🔄 Live |
| **comfyui-diagnostic-agent** | Monitors GPU/VRAM; detects/recovers from crashes | Health check + performance monitoring | ✅ Ready |
| **narrative-synthesizer** | Line edits prose; fixes collisions; expands chapters | Book 2 names + expand 80–100k; Book 3 expand | 🔄 Live |
| **book-builder** | Runs build scripts; validates .docx output | Rebuild Books 1–3; validate integrity | ⏳ Ready |
| **book-review-agent** | Line-edits for clarity, voice, dialogue, pacing | Style pass + copyedit Books 1–3 | ⏳ Ready |
| **continuity-checker** | Scans for timeline gaps, name collisions, plot holes | Full series audit vs. CANON.md | ⏳ Ready |
| **story-canon-keeper** | Audits against CANON.md; flags violations | Ongoing canon audit + decision ledger | 🔄 Live |
| **market-researcher-agent** | Analyzes market positioning, audience fit, competitive landscape | Kindle guidelines research + KDP prep | 🔄 Live |

---

## How to Use

**Dispatch by agent name:**
```
narrative-synthesizer: Apply Book 2 names (Liamhán, Sìne, Eoin, Cathal)
book-review-agent: Line-edit Book 3 Ch 2 for dialogue clarity
continuity-checker: Scan Books 1–3 for timeline gaps
```

**Each agent has a `.md` file in `.claude/agents/` with full prompt + tools access.**

---

## Agent Tools Access

| Agent | Tools |
|-------|-------|
| anime-coordinator | Read, Write, Edit, Bash, Glob, Grep |
| video-producer | Read, Write, Edit, Bash, Grep |
| audio-producer | Read, Write, Edit, Bash, Grep |
| comfyui-fixer | Bash, Read, Write |
| comfyui-diagnostic-agent | Bash, Read, Write |
| narrative-synthesizer | Read, Write, Edit, Grep |
| book-builder | Read, Bash, Grep |
| book-review-agent | Read, Edit, Grep |
| continuity-checker | Read, Grep, Write |
| story-canon-keeper | Read, Write, Edit, Grep |
| market-researcher-agent | Read, Write, Grep, WebSearch |

---

## Task Assignment Quick Links

| Phase | Primary Agent | Support |
|-------|---|---|
| **Anime Ep1** | anime-coordinator, video-producer, audio-producer | comfyui-fixer, comfyui-diagnostic-agent |
| **Books Expand** | narrative-synthesizer | book-review-agent, continuity-checker |
| **Books Build** | book-builder | story-canon-keeper |
| **KDP Publishing** | market-researcher-agent | book-review-agent |
| **Canon Audit** | story-canon-keeper | continuity-checker |

---

## Agent Deployment Status (2026-07-03)

- ✅ All 11 agents active
- ✅ All agents have assigned tasks
- ✅ Critical path (Ep1) staffed
- ⏳ Parallel tracks (Books 2–3) queued

Next: Monitor checkpoints per HANDOFF.md timeline.
