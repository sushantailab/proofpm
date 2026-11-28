# 1-Page PRD: GrowthPod Atlas (v1)

**Owner:** Sushant Mahapatra (Product Manager)  
**Target Launch:** Before December 31, 2026 *(Soft Milestone: Dec 8, 2026 for The Growth Podcast Challenge submission)*  
**Data Source:** [The Growth Podcast with Aakash Gupta](https://www.news.aakashg.com) (166 episodes, 24,391 speaker turns, Aug 2024 – Nov 2026)

---

## 1. Problem Statement
*The Growth Podcast* contains 218 hours (2.3M words) of actionable product frameworks from 151 world-class PM leaders, CPOs, and AI builders. However, **long-form podcasts have terrible discoverability at the moment of need**:
- An **aspiring PM** doesn't know which episode teaches discovery vs. strategy vs. interviews.
- A **practicing AI PM** stuck on pricing or AI evals doesn't have 2 hours to scrub through transcripts.

## 2. Target Personas (Primary & Secondary)
- **Mode 1 — "New to PM" (Aspiring / Junior PM):** Learning core fundamentals (Discovery, Strategy, Metrics, Job Search & Interviews).
- **Mode 2 — "Building with AI" (Practicing / AI PM):** Solving modern product challenges (AI Evals, Prototyping/Vibe-Coding, AI Pricing, PLG, Agentic Workflows).
- *Design constraint:* Default to **"All PM Stages"** with a clean 1-click audience toggle (`All` | `New to PM` | `Building with AI`) so neither persona feels overwhelmed.

## 3. The "Aha!" Moment (Target Time-to-Value: < 15 Seconds)
A visitor lands on an interactive **Visual PM Lifecycle Map** (zero login, zero blank search box). Clicking any node (e.g., *Pricing* or *AI Evals*) immediately opens curated, battle-tested frameworks with:
1. **Step-by-step playbook** (how to apply it on Monday morning).
2. **100% verbatim guest quote** (sponsor-cleaned, never invented).
3. **Embedded YouTube player** cued to the exact timestamp where the guest teaches it.
4. **1-Click PM Playbook Copy** — Copy the framework directly as a ready-to-use Notion/Markdown checklist or AI prompt.

## 4. Success Metrics (North Star & Guardrails)
- **North Star (Challenge Goal):** Top-5 winner in Aakash Gupta's Show & Tell Challenge (Dec 8, 2026).
- **Product Activation Metric:** % of visitors who click a lifecycle node and play at least one timestamped YouTube clip within 60 seconds.
- **Data Quality Guardrail:** 0% sponsor/bundle-promo contamination; 100% verbatim quotes verified against source `.md` transcripts.

## 5. V1 Scope (Ruthless Prioritization)

### IN SCOPE (Must-Have for v1)
- Interactive **6-Stage Visual PM Lifecycle Map** (`Discovery & Users` → `Strategy & Positioning` → `AI Building & Evals` → `Growth & PLG` → `Pricing & Monetization` → `Career & Interviews`).
- **40–60 Curated, High-Signal Frameworks** extracted and verified from the 166 transcripts.
- Audience toggle (`All` | `New to PM` | `Building with AI`) + instant keyword filter.
- Framework Detail Drawer with step-by-step breakdown, verbatim quote, guest bio/role, Substack link, **1-Click Copy as Notion Template / AI Prompt**, and **timestamped YouTube embed** (with `-30s` buffer note for audio-to-video offset).
- Full **License Compliance**: Prominent credit to *The Growth Podcast with Aakash Gupta* linking to `https://www.news.aakashg.com` and source GitHub repo.
- **Live Hosted URL** (static build, zero API keys, instant load).

### OUT OF SCOPE (Explicitly Cut from v1 → V2 Backlog)
- ❌ User accounts, authentication, or backend database.
- ❌ Indexing all 166 episodes equally (quality > quantity; low-signal banter excluded).
- ❌ AI chatbot / RAG wrapper (already covered by `ask-the-pod` and Discussion #1).
- ❌ **v2 Backlog:** *The PM Debate & Contrarian Arena* ("Where Guests Disagree" + Decision Simulator), `⚡ Contrarian Take` badges, and `10-Minute Learning Path` study playlists — architecture will reserve clean extension points so v2 plugs right in.
