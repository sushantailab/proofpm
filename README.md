<p align="left">
  <img src="assets/proofpm-logo.png" alt="ProofPM — Operator-Verified PM Playbooks" height="44" />
</p>

# ProofPM — Product Playbooks With Source Clips

**Solve real product problems with playbooks you can verify.**

ProofPM is an independent project built from public transcripts of [*The Growth Podcast with Aakash Gupta*](https://www.news.aakashg.com). Describe a product problem (e.g., *"Users drop off on the last 2 steps of our signup form"* or *"Our teachers stop using the app after week 1"*) to get up to 3 matched playbooks with 4 action steps, **1-click Build & Strategy AI Prompts**, Notion checklists, **verbatim quotes checked against aired transcripts**, and embedded YouTube clips cued to the exact minute.

> **Live Demo:** **[https://proofpm.netlify.app](https://proofpm.netlify.app)** *(zero login, zero API keys)*

## Preview

### 1. Instant Problem Diagnoser & 1-Click Build/Strategy Prompts (v2.1)
![ProofPM v2.1 Problem Diagnoser & Hero](assets/screenshot-hero.jpg)

### 2. 6-Column Notion Kanban Board (148 Playbooks by Product Stage)
![ProofPM 6-Column Notion Kanban Board](assets/screenshot-kanban.jpg)

### 3. Playbook Drawer — Action Steps, Verbatim Quote, Notion Checklist & YouTube Clip
![ProofPM Slide-Over Playbook Drawer](assets/screenshot-drawer.jpg)

---

## Why I Built ProofPM
1. **Describe the problem:** Type what's stuck in plain English (with strict relevance gating so off-topic queries return an honest *"No strong match"* state instead of fake matches).
2. **Check the proof:** Every playbook includes 4 action steps synthesized from the episode, a verbatim quote verified character-for-character against the transcript, and an embedded YouTube clip cued `-15s` before the quote.
3. **Put it to work:** Copy a **Build Prompt** (for Claude Code / Cursor / Lovable), **Strategy Prompt**, or **Notion Checklist** in 1 click.

---

## Data Integrity & Automated Verification
During my repository audit, I caught that `<!-- sponsor -->` blocks and the `bundle.akashg.com` pre-roll read can pollute naive keyword scans. To guarantee trust:
- `scripts/mine_passages.py` & `scripts/expand_catalog.py` strip YAML frontmatter, sponsor blocks, bundle promos, and `<90s` teasers, deduplicating overlapping episodes (`166 → 148` unique playbooks).
- `scripts/enrich_v1_2.py` enforces frequency thresholds so framework tags (`#RICE`, `#JTBD`, `#OST`, `#Playing to Win`, `#AI Evals`, `#PLG`, `#MCP`) reflect primary episode topics rather than passing mentions.
- `scripts/verify_dataset.py` verifies **148/148 quotes character-for-character verbatim** with **0% sponsor contamination**.
- `scripts/test_diagnoser.js` runs a **25-scenario eval suite** (21 real PM problems + 4 nonsense rejection checks) passing **25/25** in `< 20ms`.

```bash
python3 scripts/verify_dataset.py
node scripts/test_diagnoser.js
```

---

## Run Locally (Zero Dependencies)
No build step, no `node_modules`, no API keys required:

```bash
python3 -m http.server 8080
# Open http://localhost:8080
```

---

## Attribution & License Compliance
Grounded in **The Growth Podcast with Aakash Gupta** ([news.aakashg.com](https://www.news.aakashg.com)). Source transcripts from [aakashg/growth-podcast-transcripts](https://github.com/aakashg/growth-podcast-transcripts). Raw transcript files are not re-hosted; every quote links back to its original YouTube timestamp and Substack episode.

---

## Built By
**Sushant Mahapatra** — EdTech Product Lead & AI-Native Builder  
10+ years co-founding and building K–12 learning systems, now turning real user problems into live AI-native prototypes and products.  
🔗 [Connect on LinkedIn →](https://www.linkedin.com/in/sushant-mahapatra-53953258/)
