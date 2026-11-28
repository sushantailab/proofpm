# Mini-PRD (v1.2): Above-the-Fold Prompts & Framework Tags

**Owner:** Sushant Mahapatra (Product Manager)  
**Release:** v1.2 (Post-Dogfooding UX Upgrade)  
**Parent Doc:** [PRD.md](./PRD.md)

---

## 1. Problem Statement (Observed During Live Dogfooding)
While reviewing v1.1 on `http://localhost:8080`, two friction points surfaced immediately:
1. **Buried Utility:** The *"Copy Notion Template / AI Prompt"* button sat halfway down the slide-over drawer, forcing users to scroll to discover a core "Aha!" feature.
2. **Low Framework Scannability on Home Screen:** With 148 episodes on the 6-column Kanban board, PMs looking for a specific named framework (e.g., **RICE**, **JTBD**, **North Star**, **CIRCLES**, **OST**, **AI Evals**) couldn't spot it at a glance on the home-screen cards.

## 2. Goals & Success Metrics
- **Prompt Discovery Time:** < 3 seconds after opening any drawer (visible above the fold, zero scroll).
- **Framework Findability:** Any PM can locate all episodes teaching **RICE**, **JTBD**, **North Star**, **CIRCLES**, or **AI Evals** in **1 click** or 1 search query.
- **Anti-Clutter Guardrail:** Adding tags to home-screen Kanban cards must NOT increase card height noticeably (max **2 tiny `10px` tags** per card).

## 3. Proposed Solution (3 Scoped Features)

### F1 — Above-the-Fold Dual Copy Bar (Top of Slide-Over Drawer)
Place two clean action buttons right below the Guest Name & LinkedIn link at the top of the drawer:
- **`📋 Copy Notion Template`** — Copies the structured Markdown checklist ready to paste into Notion/Docs.
- **`✨ Copy AI Prompt`** — Copies a ready-to-paste coaching prompt for ChatGPT/Claude (*"Act as a PM coach using [Guest]'s [Framework] from The Growth Podcast. Ask me 3 questions about my product, then apply the 4 steps..."*).

### F2 — Small Framework Tags on Every Kanban Card (All 6 Stages)
Add a `framework_tags` array (1–2 concise tags per episode) to `data/frameworks.json` and render them as subtle small text (`10px` Notion pills) on every card across all 6 Kanban columns:
- **Transcript-Verified Classic & Modern Tags:** `RICE`, `ICE`, `North Star`, `JTBD`, `MoSCoW`, `CIRCLES`, `OST`, `Playing to Win`, `Confidence Meter`, `Product Kata`, `Strategy Stack`, `Magic Loop`, `EUREKA`, `Growth Loops`, `PLG`, `AI Evals`, `MCP`, `Context Eng`, `Claude Code`, `Vibe Coding`, `Pricing`, `Positioning`, `GTM`, `Discovery`.
- **Accuracy Rule:** Classic tags (`RICE`, `JTBD`, `North Star`, `CIRCLES`, `MoSCoW`, `OST`, etc.) are ONLY attached if actually verified inside that episode's sponsor-cleaned transcript.

### F3 — Quick Framework Pill Strip + Search Indexing
- Add a single slim horizontal strip of top frameworks right above the Kanban board (`All` · `RICE` · `JTBD` · `North Star` · `OST` · `Playing to Win` · `CIRCLES` · `AI Evals` · `Growth Loops` · `MCP` · `Pricing`).
- Index `framework_tags` inside the `/` instant search bar.

## 4. Explicit Non-Goals (Scope Cuts)
- ❌ No 5–10 tag "tag clouds" on cards (strictly capped at **2 tiny tags per card** on the home screen; full tag list shown inside the drawer).
- ❌ No invented frameworks not grounded in the episode transcript.

## 5. Verification Plan (QA)
1. Update `scripts/verify_dataset.py` to assert every episode has `ai_prompt`, `copy_template`, and `1–2+` valid `framework_tags`.
2. Visual QA on `http://localhost:8080`: confirm cards stay compact, clicking `RICE` filters cleanly to the 5 verified RICE episodes, and both Copy buttons work above the fold in the drawer.
