# Building GrowthPod Atlas: A 0-to-1 PM Build-in-Public Journey

**Author / PM:** Sushant Mahapatra  
**Project:** GrowthPod Atlas — Interactive Visual Framework & Playbook Map for *The Growth Podcast with Aakash Gupta*  
**Goal:** Learn Product Management by shipping a real 0-to-1 AI-powered product before December 31, 2026 *(Soft Milestone: Dec 8 for Aakash's GitHub Show & Tell Challenge)*.

---

## Content Creation Hooks (YouTube / Blog / LinkedIn / Aakash Pitch)
- **YouTube Title Idea:** *"I Built an Interactive PM Knowledge Map from 218 Hours of The Growth Podcast (Step-by-Step 0-to-1 PM Case Study)"*
- **Blog / LinkedIn Hook:** *"Everyone is building AI chatbots on Aakash Gupta's 166 podcast transcripts. Here's why I audited the repo, caught a hidden 98% sponsor-data trap, and designed a Visual PM Lifecycle Map instead."*
- **Key Storytelling Arc:** Audit → Strategy & PRD → JTBD Taxonomy & Data Contract → Clean Data Pipeline → UX & Build → Launch.

---

## Step 0: Market, Competition & Data Audit (Nov 26, 2026)
### What We Did
- Cloned `aakashg/growth-podcast-transcripts` (**166 episodes**, **24,391 timestamped speaker turns**, **2.30M words**, Aug 2024 – Nov 2026).
- Audited GitHub **Show & Tell** submissions: discovered only **1 early submission** (*Growth Pod Studio* — local search + tool radar + episode recommender + interview studio).
- Audited the raw data quality and caught **4 hidden traps** other builders miss:
  1. **Sponsor & Bundle Promo Contamination:** `1,051` `<!-- sponsor -->` blocks *plus* Aakash's `bundle.akashg.com` pre-roll read (naming *Linear, Dovetail, Bolt.new, Airtable*, etc.) caused `Linear` and `Dovetail` to falsely spike to **98%** of 2026 episodes in naive scans.
  2. **Guest Metadata Anomalies:** 6 episodes with missing or mislabeled guest names (e.g., `'Messy Reality'` instead of `Jason Knight`).
  3. **Missing Media / Labels:** 1 episode missing `youtube_url`; 2 episodes without speaker separation.
  4. **Timestamp Offset:** Audio transcript timestamps can differ from YouTube by 1–3 minutes (`AGENTS.md`).

### Key PM Takeaway
> Never build blindly. Auditing the competition and raw data *first* prevented us from duplicating Discussion #1 and saved us from publishing polluted analytics.

---

## Step 1: Product Strategy & 1-Page PRD (Nov 26, 2026)
### Decisions Made by Sushant (PM)
1. **Product Choice:** Selected **Visual PM Lifecycle Framework Map** for v1 (unclaimed space), with **PM Debate Arena** cleanly planned as v2.
2. **Target Personas:** Both **Aspiring / Junior PMs** (`New to PM`) and **Practicing / AI PMs** (`Building with AI`), solved without UI clutter via a 1-click audience toggle.
3. **The "Aha!" Moment (TTV < 15s):** Click any PM lifecycle node → instantly see battle-tested frameworks + verbatim guest quote + embedded YouTube player cued to the exact minute + **1-Click Copy as Notion Template / AI Prompt**.
4. **Ruthless Scope Cuts (V1 Out of Scope):** Cut user accounts/login, cut noisy indexing of all 166 episodes, and parked Contrarian Badges & Study Playlists into the v2 Backlog.

### PM Strategies Applied
- **Competitive Differentiation (Blue Ocean Wedge):** Avoided building another RAG chatbot (already covered by `ask-the-pod`).
- **Zero-Friction Activation (PLG):** Hosted static URL, no login, no API key, visual map instead of a blank search box.
- **Curated Wedge → Platform Expansion:** High-trust curated v1 (~50–55 frameworks) architected so v2 plugs in cleanly.

### Artifact Produced
- [PRD.md](./PRD.md)

---

## Step 2: Information Architecture, JTBD Taxonomy & Data Contract (Nov 26–27, 2026)
### Decisions Made by Sushant (PM)
1. **Challenged Rigid Buckets → Proportional Curation:** Noticed *AI Building & Evals* has 101 candidate episodes while *Pricing* has 11. Replaced artificial "8 per stage" with proportional curation (**~50–55 frameworks** weighted by real depth) using a **4-Point Selection Rubric** (*Monday-Morning Actionable, Operator-Tested, Non-Duplicate, Verbatim Proof*).
2. **Designed a 3-Layer JTBD Taxonomy:**
   - **Layer 1 (Primary Buckets = User Jobs):** `Discovery & Users` → `Strategy & Positioning` → `AI Building & Evals` → `Growth & PLG` → `Pricing & Monetization` → `Career & Interviews`.
   - **Layer 2 (Persona Filter Tags):** `All` | `New to PM` | `Building with AI`.
   - **Layer 3 (Card Schema / Data Contract):** `frameworks.json` separating lightweight metadata + URLs from heavy media (same cloud pattern as AWS S3/GCS + Database API in EdTech apps).

### Key PM Concepts Learned
- **JTBD (Jobs-to-be-Done):** *"When I am [situation], I want to [action], so I can [outcome]."*
- **JTBD Taxonomy:** Naming categories after the *user's job/problem* instead of dates or author names.
- **Data Contract (JSON Schema):** Single source of truth connecting Engineering, PM/QA, and End Users—keeping heavy media (YouTube / AWS S3) separate from lightweight metadata.

---

## PM Interview Prep Bank (Steps 0, 1 & 2)
> Full Senior-PM-grade STAR+L & Strategy sample answers are maintained in [PM_INTERVIEW_PLAYBOOK.md](./PM_INTERVIEW_PLAYBOOK.md).

### Step 1 Interview Questions (Product Strategy, PRD & Prioritization)
1. **"Walk me through a 0-to-1 product you built. How did you decide what to build?"**
   - *Your Story:* Audited 166 transcripts + live competition, saw chatbots were saturated, and built a visual JTBD Framework Map with <15s Time-to-Value.
2. **"How do you define the 'Aha!' moment and North Star metric for a new product?"**
   - *Your Story:* Aha! moment = clicking a lifecycle node and playing a timestamped clip or copying a Notion playbook within 15 seconds. Activation metric = % of visitors who play a clip or copy a template within 60 seconds.
3. **"Tell me about a time you had to say NO to a feature to hit a deadline."**
   - *Your Story:* Cut user authentication, Debate Arena, and Study Playlists from v1 so we could ship 50+ 100%-verified frameworks cleanly first, while keeping the architecture modular for v2.
4. **"How do you design for two different user personas without making the product cluttered?"**
   - *Your Story:* Used a single unified visual map defaulting to `All`, with a lightweight 1-click toggle (`New to PM` vs. `Building with AI`).

### Step 2 Interview Questions (Information Architecture, JTBD & Technical PM)
5. **"How would you organize 200+ hours of messy content (videos, podcasts, or teacher lessons) inside an app?"**
   - *Your Story:* Don't sort chronologically. Design a **JTBD Taxonomy** (categories named after user problems) + 2–3 filterable tag layers (e.g., Persona/Skill Level) + a strict quality curation rubric.
6. **"Why did you choose proportional curation (~50–55 frameworks) instead of equal buckets or indexing everything?"**
   - *Your Story:* Signal-to-noise ratio. Equal buckets would under-represent AI Building (101 eps) and pad Pricing (11 eps). Used a 4-point rubric: *Actionable, Operator-Tested, Non-Duplicate, Verbatim Proof*.
7. **"Explain how a media-heavy app (videos, PDFs, images) should structure its data."**
   - *Your Story:* Separate the **Warehouse** (Object Storage like AWS S3 / GCS / YouTube + CDN) from the **Catalog** (Database / JSON Data Contract storing metadata + URLs + signed URLs for access control).

---

## Step 3: Sponsor-Cleaned Data Pipeline & Automated Verification (Nov 27, 2026)
### What We Built
1. **[scripts/mine_passages.py](./scripts/mine_passages.py):** Automated transcript miner that reads all 55 target episodes, strips YAML frontmatter, `<!-- sponsor -->` blocks, `bundle.akashg.com` pre-roll reads, and 90-second intro teasers, and extracts top verbatim guest quotes with exact timestamps.
2. **[scripts/build_frameworks_json.py](./scripts/build_frameworks_json.py):** Compiles `data/frameworks.json` (**114.9 KB**) combining our 55 curated 4-step playbooks + 1-Click Copy Notion/AI Prompt templates with verified verbatim quotes and `-15s` buffered YouTube links.
3. **[scripts/verify_dataset.py](./scripts/verify_dataset.py):** Automated PM QA Guardrail script.

### Verification Results (100% Pass)
- **55 / 55 frameworks** built (`8` Discovery, `10` Strategy, `14` AI Building & Evals, `9` Growth & PLG, `6` Pricing, `8` Career & Interviews).
- **Audience balance:** `19` New to PM | `21` Building with AI | `15` Both.
- **Data Integrity:** `55/55` quotes verified **character-for-character verbatim** against source `.md` transcripts; **0%** sponsor/bundle contamination; **100%** valid YouTube & Substack URLs.
- **Bonus bug caught during mining:** Fixed `"Live Demo"` guest metadata anomaly (`Caitlin Sullivan`) and fuzzy-match collision on the MCP episode.

### YouTube Video Segment Idea: "Before vs. After" (Manual vs. Python/AI Mining)
*Great visual demo for viewers who work with huge Excel sheets, CSVs, or long documents:*

| Dimension | BEFORE: Manual Workflow (Excel + Cmd+F) | AFTER: Automated Python Pipeline |
| :--- | :--- | :--- |
| **Step 1: Triage** | Open `index.csv` in Excel/Sheets, scan 166 rows manually (~45 mins) | Filter & group 166 rows across 6 JTBD stages in **< 1 second** |
| **Step 2: Clean & Extract** | Open 55 `.md` files in VS Code, `Cmd+F` keywords, skip sponsor reads, copy/paste quotes (~10–12 hrs) | `mine_passages.py` strips sponsors/pre-rolls & extracts top 3 verbatim quotes/timestamps in **3 seconds** |
| **Step 3: Assemble JSON** | Type into Excel + export CSV → JSON (~1–2 hrs, high typo risk) | `build_frameworks_json.py` builds structured `114.9 KB` JSON automatically |
| **Step 4: QA / Verification** | Spot-check 5 quotes manually and hope the other 50 have no typos | `verify_dataset.py` checks **55/55 quotes character-for-character** in **1 second** |
| **Total Time** | **~12–15 hours** (error-prone) | **~5 minutes** (100% verified, repeatable on any large Excel/CSV/doc set) |

---

## Step 4 & Step 5: Anti-AI-Slop Notion B/W UX Design & v1 Build (Nov 27, 2026)
### Design Decisions Made by Sushant (PM)
- **Rejected "AI Slop" Aesthetics:** Deliberately avoided generic purple neon gradients, fake glassmorphism, and bloated marketing heroes.
- **Chose Notion-Style B/W Editorial Minimalism:** Pure white `#FFFFFF` / warm-gray `#F7F7F5` canvas, deep charcoal `#191919` ink, `1px` crisp hairlines, a 1-click **Light / Dark B&W toggle (`◐`)**, and tiny purposeful 8px stage accent dots so any screen screenshots cleanly for Aakash's newsletter.
- **3-Zone Workspace Layout:**
  1. **Compact 54px Notion Topbar:** `Framework Map` | `Debate Arena (v2)` roadmap preview modal | `/` instant search | `◐` Light/Dark toggle.
  2. **Visual 6-Stage PM Lifecycle Map:** Horizontal connected nodes (`01 Discovery` → `06 Career`) with live counts + 1-click Audience Segmented Control (`All` | `New to PM` | `Building with AI`).
  3. **Scannable Card Grid + Notion Slide-Over Drawer:** Clicking any card opens a right-side Notion page with **"When to Use"** callout, **4-Step Monday-Morning Playbook**, **1-Click Copy Notion Template / AI Prompt**, **100% Verbatim Verified Quote**, and **Embedded YouTube Player** cued `-15s` before the quote (plus `←/→` and `Esc` keyboard shortcuts!).

### Engineering & Build Choices
- Built as a **zero-dependency static web app** (`index.html`, `styles.css`, `app.js`, `data/frameworks.json`, `data/frameworks.js`) — zero `node_modules`, loads in < 50ms, works both by double-clicking `index.html` locally (`file://`) AND on GitHub Pages / Vercel / Netlify in 1 click.
- Full **License Compliance** in footer crediting *The Growth Podcast with Aakash Gupta* (`news.aakashg.com` + GitHub repo).

### v1.1 PM Dogfooding Iteration (Nov 28, 2026) — Great YouTube Story!
After reviewing `http://localhost:8080` live, Sushant caught **3 real product improvements** through hands-on dogfooding:
1. **Caught a Production CSS Bug:** `.drawer` had `display: flex` overriding `[hidden]`, showing a blank white panel on initial load. Fixed with explicit `.is-open` state + cache-busting and verified via automated browser visual QA.
2. **Solved Home Page Clutter (Hick's Law → Notion Kanban Board):** Replaced the giant scroll wall + redundant stage buttons with a **6-Column Notion Kanban Board** showing compact 3-line cards, **Progressive Disclosure** (`Top 6 per column + "+ Show N more"`), and a 1-click **`▦ Board | ☰ List`** view switcher.
3. **Expanded Coverage Without Repetition + Added Guest LinkedIn Links:** Expanded from `55` → **`148` deduplicated episodes** (skipping 18 repetitive/meta/missing-YT episodes), verified **148/148 quotes character-for-character verbatim** via [verify_dataset.py](./scripts/verify_dataset.py), and added **1-click Guest LinkedIn links** right on top of the drawer and on every card.

### v1.2 Feature Mini-PRD Shipped ([PRD_v1.2.md](./PRD_v1.2.md)) — Nov 28, 2026
Based on live user testing (*"Where is the prompt to copy?"* & *"Can we tag frameworks like RICE on every card?"*), Sushant wrote a focused Feature Mini-PRD and shipped 3 upgrades:
1. **Above-the-Fold Dual Copy Bar (Top of Drawer):** Placed **`✨ Copy AI Coaching Prompt`** + **`📋 Copy Notion Template`** right below the Guest Name & LinkedIn link (zero scrolling).
2. **Small Framework Tags on Every Kanban Card (All 6 Stages):** Enriched all 148 episodes with transcript-verified framework tags (`RICE`, `JTBD`, `North Star`, `OST`, `Playing to Win`, `CIRCLES`, `AI Evals`, `Growth Loops`, `PLG`, `MCP`, etc.) via [enrich_v1_2.py](./scripts/enrich_v1_2.py), capped at 2 tiny `10px` `#Tag` pills per home-screen card to keep the board uncluttered.
3. **1-Click Quick Framework Filter Strip:** Added a slim horizontal filter bar right above the Kanban board (`All` · `RICE` · `JTBD` · `North Star` · `OST` · `Playing to Win` · `CIRCLES` · `AI Evals` · `Growth Loops` · `PLG` · `MCP` · `Pricing`) + full `/` search indexing.

### v1.3 Positioning Rewrite & Reddit Validation (Nov 28, 2026)
- **The PM Breakthrough:** Realized *"218 hours / 148 episodes"* is a database stat, NOT a user problem. Rewrote the landing page around the **Monday-morning PM problem** + added an **ultra-thin 3-step horizontal mini-flow** (`1. Pick your problem → 2. Open a verified playbook → 3. Copy into Notion or AI`).
- **Reddit Validation (`r/ProductManagement`):** Confirmed that PMs' #1 complaint with ChatGPT/Claude is **"the generic AI output trap" ("AI slop")**—and that mature PMs solve it by grounding prompts in real frameworks (`JTBD`, `RICE`, etc.) instead of open-ended chat.
- **Personal Branding:** Added Sushant's editorial B/W Builder Profile Card (with impact stats + LinkedIn link) right above the footer.
- **Rebrand to `ProofPM`:** Renamed from *GrowthPod Atlas* (too close to Submission #1's *"Growth Pod Studio"*) to **`ProofPM`** — short, unique, and directly communicates *"operator-verified PM playbooks, zero AI slop."* Added monochrome SVG operator logos (Google, Meta, Airbnb, OpenAI, Linear, Zapier, Spotify, Webflow, Amazon) and crisp `favicon.svg`.

---

*Next up: **Step 6 — Live Deployment (GitHub Pages / Vercel) & Show-and-Tell GTM Launch Pitch + v2 (`⚡ Debate Arena`)**.*
