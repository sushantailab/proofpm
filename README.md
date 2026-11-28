<p align="left">
  <img src="assets/proofpm-logo.png" alt="ProofPM — Operator-Verified PM Playbooks" height="44" />
</p>

# ProofPM — Operator-Verified PM Playbooks (Zero AI Slop)

**Stuck on a product problem? Grab a battle-tested playbook in 15 seconds.**

ProofPM turns **148 deduplicated episodes** (218 hours) of [*The Growth Podcast with Aakash Gupta*](https://www.news.aakashg.com) into a clean, zero-login **Notion-style 6-Column Kanban Board** — complete with 4-step playbooks, **1-click AI Coaching Prompts & Notion Templates**, guest LinkedIn links, **100% character-for-character verbatim quotes**, and embedded YouTube clips cued to the exact minute.

> **Live Demo:** **[https://proofpm.netlify.app](https://proofpm.netlify.app)** *(zero login, zero API keys)*

## Preview

### 1. 6-Column Notion Kanban Board (148 Deduplicated Playbooks)
![ProofPM 6-Column Notion Kanban Board](assets/screenshot-kanban.jpg)

### 2. Playbook Drawer — 1-Click AI Prompt, Notion Template, Verbatim Quote & YouTube Clip
![ProofPM Slide-Over Playbook Drawer](assets/screenshot-drawer.jpg)

---

## Why I Built ProofPM (Instead of Another AI Chatbot)
On `r/ProductManagement`, the #1 frustration PMs share about ChatGPT and Claude is **"the generic AI output trap" ("AI slop")**—asking an LLM for strategy, pricing, or PRDs from scratch produces bloated, generic advice that engineers ignore. Meanwhile, real operator wisdom from CPOs and Growth leaders at Google, Meta, Airbnb, OpenAI, Linear, Zapier, Spotify, Webflow, and Amazon is buried inside 2-hour podcasts.

**ProofPM bridges both:**
1. **Pick your exact bottleneck** across 6 JTBD PM Lifecycle stages (*Discovery & Users · Strategy & Positioning · AI Building & Evals · Growth & PLG · Pricing & Monetization · Career & Interviews*).
2. **Inspect operator-verified proof** — 4 concrete steps, 100% verbatim quote, transcript-verified framework tags (`#RICE`, `#JTBD`, `#North Star`, `#OST`, `#Playing to Win`, `#CIRCLES`, `#AI Evals`, `#MCP`, `#PLG`), and embedded YouTube video cued `-15s` before the quote.
3. **Copy into Notion or AI in 1 click** — grab a ready-to-paste Notion checklist or a zero-slop AI coaching prompt right above the fold.

---

## Data Integrity & Automated Verification
During my repository audit, I caught that `<!-- sponsor -->` blocks and the `bundle.akashg.com` pre-roll read can contaminate naive keyword/tool scans. To guarantee trust:
- `scripts/mine_passages.py` & `scripts/expand_catalog.py` strip YAML frontmatter, sponsor blocks, bundle promos, and `<90s` teaser clips, and deduplicate overlapping episodes (`166 → 148` unique playbooks).
- `scripts/enrich_v1_2.py` scans cleaned transcripts to attach verified framework tags and generate tailored AI coaching prompts.
- `scripts/verify_dataset.py` enforces **100% character-for-character verbatim quote verification** (`148/148` pass), **0% sponsor contamination**, and **100% valid YouTube, Substack & LinkedIn links**.

```bash
python3 scripts/verify_dataset.py
```

---

## Run Locally (Zero Dependencies)
No build step, no `node_modules`, no API keys required:

```bash
python3 -m http.server 8080
# Open http://localhost:8080
```

---

## Product Management Case Study Docs
- [PRD.md](./PRD.md) — v1 Product Strategy & 1-Page PRD
- [PRD_v1.2.md](./PRD_v1.2.md) — Post-dogfooding Feature Mini-PRD
- [BUILD_JOURNEY.md](./BUILD_JOURNEY.md) — End-to-End 0-to-1 Build Log

---

## Attribution & License Compliance
Grounded in **The Growth Podcast with Aakash Gupta** ([news.aakashg.com](https://www.news.aakashg.com)). Source transcripts from [aakashg/growth-podcast-transcripts](https://github.com/aakashg/growth-podcast-transcripts). Raw transcript files are not re-hosted; every quote links back to its original YouTube timestamp and Substack episode.

---

## Built By
**Sushant Mahapatra** — EdTech Product Lead & AI-Native Builder  
10+ years co-founding K–12 learning systems reaching 3,000+ schools, 12,000+ teachers, and 100K+ app downloads.  
🔗 [Connect on LinkedIn →](https://www.linkedin.com/in/sushant-mahapatra-53953258/)
