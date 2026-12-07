<p align="left">
  <img src="assets/proofpm-logo.png" alt="ProofPM — Product Playbooks With Source Clips" height="44" />
</p>

# ProofPM — Product Playbooks With Source Clips

**Solve real product problems with playbooks you can verify.**

ProofPM is an independent, no-signup web app built from public transcripts of [*The Growth Podcast with Aakash Gupta*](https://www.news.aakashg.com). It includes two zero-API-key tools:
- **Tab 1 — Playbook Board & Problem Diagnoser:** Describe a product problem (e.g., *"Users drop off on the last 2 steps of our signup form"* or *"Our teachers stop using the app after week 1"*) to get up to 3 matched playbooks with action steps, **1-click Build & Strategy AI Prompts**, Notion checklists, verbatim quotes, and embedded YouTube clips.
- **Tab 2 — Debate Arena ([direct link](https://proofpm.netlify.app/#debate)):** Describe a team trade-off (e.g., *"PRDs vs. AI prototypes"*, *"Free AI vs. paid gating"*, *"Ship fast vs. high craft"*) or browse **8 verified operator clashes** showing opposing verbatim guest quotes, inline YouTube clips, *"Pick Side A / Side B if…"* context rules, and a 1-click **Devil's Advocate Prompt**.

> **Live Demo:** **[https://proofpm.netlify.app](https://proofpm.netlify.app)** · **Debate Arena:** **[https://proofpm.netlify.app/#debate](https://proofpm.netlify.app/#debate)** *(zero login, zero API keys)*

## Preview

### 1. Instant Problem Diagnoser & 1-Click Build/Strategy Prompts
![ProofPM Problem Diagnoser & Hero](assets/screenshot-hero.jpg)

### 2. 6-Column Notion Kanban Board (148 Playbooks by Product Stage)
![ProofPM 6-Column Notion Kanban Board](assets/screenshot-kanban.jpg)

### 3. Playbook Drawer — Action Steps, Verbatim Quote, Notion Checklist & YouTube Clip
![ProofPM Slide-Over Playbook Drawer](assets/screenshot-drawer.jpg)

### 4. Debate Arena — Stress-Test Trade-Offs With Opposing Operator Proof
![ProofPM Debate Arena](assets/screenshot-debate.jpg)

---

## What's Checked — And What Isn't (Honest QA)
- **Playbook quote verification (`scripts/verify_dataset.py`):** Confirms all 148 quotes appear character-for-character in the published `.md` transcripts and checks against common sponsor/ad read phrases (including unmarked `"episode sponsor"` reads). It does **not** verify speakers against audio — 8 episodes with generic or unseparated upstream speaker labels are explicitly badged `⚠ Speaker not verified`.
- **Debate Arena verification (`scripts/verify_debates.py`):** Confirms all 16 quotes across the 8 operator clashes match character-for-character inside cleanly diarized named-guest turns (`0` sponsor hits, `0` unseparated YouTube caption transcripts, no simulated/imitated guest voices).
- **Action steps transparency:** 55 flagship playbooks have episode-specific 4-step summaries; 93 expanded playbooks use a general PM-stage checklist and are explicitly labelled **`General Stage Checklist`** in the UI, prompts, and Notion exports.
- **Matching smoke tests (`scripts/test_diagnoser.js` & `scripts/test_debates.js`):** 25 Playbook Diagnoser cases + 15 Debate Arena cases verifying topic routing and off-topic rejection (*"banana pancake recipe"*, *"React vs Vue frontend framework choice"* → honest *"No strong match"*). These test routing and rejection, not subjective answer quality.
- **Video timestamps:** Embedded players start 15s before the transcript timestamp, though per `AGENTS.md`, audio timestamps can still be offset from YouTube by a few minutes.

```bash
python3 scripts/verify_dataset.py
python3 scripts/verify_debates.py
node scripts/test_diagnoser.js
node scripts/test_debates.js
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
