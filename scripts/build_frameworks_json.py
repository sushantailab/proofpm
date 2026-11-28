#!/usr/bin/env python3
"""
Step 3 Dataset Builder:
Combines our curated 55 PM framework playbooks (with 1-Click Copy Notion/Prompt templates)
with 100% verbatim quotes & timestamps mined from sponsor-cleaned transcripts.
Outputs: data/frameworks.json
"""

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
MINED_PATH = BASE / "scripts" / "mined_candidates.json"
OUT_PATH = BASE / "data" / "frameworks.json"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# Curated playbook metadata for all 55 frameworks:
# id -> (name, guest_clean, guest_role, tagline, when_to_use, steps, copy_template)
PLAYBOOKS = {
    # ── 1. DISCOVERY & USERS (8) ───────────────────────────────────────────
    "opportunity-solution-tree": (
        "Opportunity Solution Tree (OST)",
        "Teresa Torres",
        "Author of Continuous Discovery Habits",
        "Map outcomes to customer opportunities, solutions, and assumption tests visually.",
        "When your team is shipping features without knowing which customer pain actually moves the business outcome.",
        [
            "Start at the top with one clear, measurable Product Outcome (not an output).",
            "Interview customers weekly to uncover unmet needs, pain points, and desires — map them as Opportunities.",
            "Select one target opportunity and brainstorm 3+ competing Solutions (never fall in love with the first idea).",
            "Identify the riskiest underlying assumptions and run fast, small Assumption Tests before writing production code."
        ],
        "## Opportunity Solution Tree (Teresa Torres)\n- **Target Outcome:** [Metric to move]\n- **Top Customer Opportunities:**\n  1. [Pain point from recent user interview]\n  2. [Unmet need]\n- **3 Candidate Solutions:**\n  - Idea A:\n  - Idea B:\n  - Idea C:\n- **Riskiest Assumption to Test This Week:** [Hypothesis + 2-day test]"
    ),
    "continuous-product-discovery": (
        "Continuous Product Discovery Loop",
        "Pawel Huryn",
        "Senior PM, Author & Product Compass Creator",
        "De-risk product ideas continuously before engineering commits to delivery.",
        "When discovery happens only once a quarter (or never) and teams build features nobody adopts.",
        [
            "Separate Discovery (deciding what to build) from Delivery (building it reliably), but run both every week.",
            "Evaluate every idea across the 4 product risks: Value, Usability, Viability, and Feasibility.",
            "Replace heavy upfront specs with lightweight prototypes and rapid customer validation loops.",
            "Kill or pivot weak ideas early — celebrate invalidated assumptions as money saved."
        ],
        "## Continuous Discovery Risk Check (Pawel Huryn)\n- **Idea:** [Feature / Initiative]\n- **Value Risk (Will users want it?):** [Evidence]\n- **Usability Risk (Can they figure it out?):** [Prototype test]\n- **Viability Risk (Does it work for our business?):** [Pricing/GTM check]\n- **Feasibility Risk (Can we build it?):** [Eng sign-off]"
    ),
    "knowing-your-users": (
        "Deep User Empathy & Insight Mining",
        "George Harter",
        "20+ Year Product Leader & User Research Veteran",
        "Go beyond surface feature requests to uncover the real behavioral truth behind user actions.",
        "When users tell you they want feature X, but usage data tells a completely different story.",
        [
            "Anchor interviews in past behavior ('Walk me through the last time you...') instead of hypothetical futures.",
            "Combine qualitative 'why' (user interviews, support tickets) with quantitative 'what' (product analytics).",
            "Listen for workarounds (spreadsheets, sticky notes, manual copy-paste) — those reveal high-willingness-to-pay pain.",
            "Share raw 60-second user clips with engineers and designers so the whole triad feels the pain."
        ],
        "## User Interview Script (George Harter)\n1. Walk me through the **last time** you tried to [job-to-be-done].\n2. What was the hardest or most frustrating part?\n3. What workaround or tool are you using today to patch it?\n4. How much time/money does this cost you each week?"
    ),
    "design-led-product-building": (
        "Design-Led Craft & Research Repository",
        "Benjamin Humphrey",
        "CEO & Co-Founder of Dovetail, Ex-Atlassian",
        "Turn customer research and visual craft into a durable competitive moat.",
        "When your product feels clunky or engineered-by-committee compared to modern consumer-grade tools.",
        [
            "Centralize customer interviews, calls, and feedback into one searchable repository accessible to the whole company.",
            "Elevate design craft from a 'final polish step' to a core product differentiator from Day 1.",
            "Tighten the loop between raw customer insights and design iterations — review real user clips weekly.",
            "Sweat the micro-interactions and defaults that make first-time users feel immediate delight."
        ],
        "## Design-Led Quality Review (Benjamin Humphrey)\n- **Customer Evidence Linked:** [Link to 3+ user quotes/clips]\n- **First-Impression Craft Check:** Is the empty state, copy, and visual hierarchy intuitive without a tutorial?\n- **Friction Audit:** Which 2 clicks can we eliminate before launch?"
    ),
    "ai-product-discovery-course": (
        "AI-Accelerated Product Discovery",
        "Tanguy Crusson",
        "Head of Product, Jira Product Discovery (Atlassian)",
        "Use AI to synthesize feedback faster and prototype ideas before prioritizing the roadmap.",
        "When you have hundreds of customer tickets and ideas scattered across Slack, Gong, and Jira.",
        [
            "Aggregate raw customer signals (support tickets, sales calls, NPS comments) into a structured discovery backlog.",
            "Use AI to cluster recurring themes and surface blind spots — never to replace talking directly to users.",
            "Build quick interactive AI prototypes to test comprehension before scoring ideas for engineering.",
            "Communicate roadmap decisions transparently with linked customer evidence so stakeholders see the 'why'."
        ],
        "## AI Discovery Synthesis Prompt (Tanguy Crusson)\nAnalyze these [N] customer feedback snippets. Group them into the top 5 underlying user problems (not requested solutions), rank by frequency and severity, and attach 2 verbatim customer quotes per problem."
    ),
    "ai-powered-discovery": (
        "AI-Powered Discovery & Synthesis Workflow",
        "Caitlin Sullivan",
        "Product Discovery & AI Research Leader",
        "Automate interview synthesis without losing nuance or hallucinating customer needs.",
        "When you run 8–10 customer interviews a month and spend more time tagging notes than acting on insights.",
        [
            "Define your 3 core learning objectives *before* running interviews so AI knows what signal to extract.",
            "Feed raw transcripts into a structured prompt that requires verbatim quote citations for every theme.",
            "Cross-check AI-generated themes against your own interview notes to catch emotional nuance AI misses.",
            "Convert validated insights directly into opportunity statements and test hypotheses."
        ],
        "## AI Interview Synthesis Prompt (Caitlin Sullivan)\nRead this user interview transcript. Extract:\n1. Top 3 unmet needs (with exact verbatim quotes)\n2. Current workarounds mentioned\n3. Contradictions between what the user says and what they actually did\nDo NOT invent insights not grounded in the text."
    ),
    "ai-customer-research-agent": (
        "AI Customer Research Agent in Claude Code",
        "Greg Greiner",
        "AI Product Builder & Customer Research Specialist",
        "Build a repeatable local research agent that mines customer calls into structured product briefs.",
        "When you want continuous, automated synthesis of customer interviews right inside your PM workspace.",
        [
            "Store interview transcripts and customer notes in a clean local folder with consistent markdown metadata.",
            "Give your AI agent explicit instructions (context file) on your ICP, product goals, and output schema.",
            "Run structured extraction passes to surface pain clusters, feature friction, and verbatim quotes.",
            "Pipe verified insights directly into PRD drafts or roadmap prioritization reviews."
        ],
        "## Customer Research Agent Spec (Greg Greiner)\n- **Input Folder:** `/transcripts/*.md`\n- **Context:** Target ICP = [Describe ICP]; Current Goal = [Goal]\n- **Output:** Markdown report listing Top 5 Pain Points, Frequency Count, and Exact Quote + Speaker per pain."
    ),
    "product-delight-model": (
        "The Product Delight Model (Deep vs. Surface Delight)",
        "Nesrine Changuel",
        "Ex-Spotify & Google Product Leader, Author of Product Delight",
        "Engineer emotional resonance by combining functional excellence with deep user motivators.",
        "When your product works functionally, yet users feel indifferent and churn to more lovable competitors.",
        [
            "Identify both Functional Motivators (what users need to accomplish) and Emotional Motivators (how they want to feel).",
            "Distinguish Surface Delight (fun animations, confetti) from Deep Delight (solving an unspoken emotional anxiety).",
            "Pick 2–3 high-leverage moments in the user journey (e.g., onboarding, first win) to inject Deep Delight.",
            "Measure delight through retention, organic referrals, and qualitative user sentiment."
        ],
        "## Product Delight Canvas (Nesrine Changuel)\n- **User Journey Moment:** [e.g., First completed task]\n- **Functional Job:** [What must work flawlessly]\n- **Emotional Motivator:** [e.g., Feel confident / look smart to boss]\n- **Deep Delight Feature:** [How we exceed expectations emotionally]"
    ),

    # ── 2. STRATEGY & POSITIONING (10) ─────────────────────────────────────
    "playing-to-win-strategy": (
        "Playing to Win (5-Question Strategy Cascade)",
        "Roger Martin",
        "Global Strategy Authority & Co-Author of Playing to Win",
        "Turn vague wishes into an integrated set of choices about where to play and how to win.",
        "When your company's 'strategy' is really just a wish list of revenue goals and disconnected projects.",
        [
            "Define your Winning Aspiration: what winning looks like for customers and the business.",
            "Choose Where to Play: which geographies, customer segments, channels, and product categories you will focus on (and say NO to).",
            "Choose How to Win: your unique value proposition and defensible advantage in that chosen arena.",
            "Align Capabilities and Management Systems required to reinforce those choices — iterate until all 5 reinforce each other."
        ],
        "## Playing to Win Cascade (Roger Martin)\n1. **Winning Aspiration:** [What does winning look like?]\n2. **Where to Play:** [Exact ICP, segment, channel — and what we say NO to]\n3. **How to Win:** [Our unfair advantage / differentiation]\n4. **Must-Have Capabilities:** [Top 3 capabilities needed]\n5. **Management Systems:** [Metrics & rituals to sustain it]"
    ),
    "product-strategy-stack": (
        "The Product Strategy Stack",
        "Ravi Mehta",
        "Former CPO at Tinder, Product Director at Meta & VP at TripAdvisor",
        "Connect company mission cleanly down to product strategy, roadmap, and quarterly goals.",
        "When your roadmap feels disconnected from executive priorities or teams argue endlessly over features.",
        [
            "Audit all 5 layers in order: Company Mission → Company Strategy → Product Strategy → Product Roadmap → Product Goals.",
            "Never start with Goals or Roadmap before Product Strategy is written and aligned.",
            "Define Product Strategy around 4 pillars: Target Audience, Value Proposition, Competitive Advantage, and Growth Model.",
            "Use the stack to diagnose misalignment: if Roadmap is chaotic, fix the Product Strategy layer above it."
        ],
        "## Product Strategy Stack Audit (Ravi Mehta)\n1. **Company Mission:** [Why we exist]\n2. **Company Strategy:** [How the business wins]\n3. **Product Strategy:** [Target user + Value prop + Advantage]\n4. **Product Roadmap:** [Sequenced big bets]\n5. **Product Goals:** [Quarterly KPIs]"
    ),
    "escaping-the-build-trap": (
        "Escaping the Build Trap & Product Kata",
        "Melissa Perri",
        "Author of Escaping the Build Trap & CEO of Produx Labs",
        "Shift your organization from measuring feature output to delivering measurable customer outcomes.",
        "When leadership treats Product like a 'feature factory' and success is measured by how much ships.",
        [
            "Diagnose the Build Trap: check if teams celebrate shipping features without measuring post-launch behavior change.",
            "Align leadership on Strategic Intents (business outcomes) before teams propose solutions.",
            "Run the Product Kata loop: Goal → Current State → Biggest Obstacle → Next Experiment → Learn.",
            "Empower PMs to own problem spaces and outcomes rather than acting as backlog ticket-takers."
        ],
        "## Product Kata Check-In (Melissa Perri)\n- **Target Outcome:** [Business & customer behavior change]\n- **Current State:** [Baseline metric]\n- **Biggest Obstacle Right Now:** [What's blocking the outcome?]\n- **Next Small Experiment:** [What will we learn this week?]"
    ),
    "b2b-positioning-framework": (
        "B2B Positioning & Homepage Messaging Framework",
        "Anthony Pierri",
        "Co-Founder of Fletch PMM & B2B Positioning Expert",
        "Craft crystal-clear homepage positioning that tells buyers what you do and why you're better in 5 seconds.",
        "When visitors land on your homepage and still can't tell what your product actually is or who it's for.",
        [
            "Anchor your positioning in a clear Product Category + Specific Use Case (avoid vague buzzwords like 'AI-powered platform').",
            "Identify the exact Status Quo alternative your buyer uses today (e.g., spreadsheets, agencies, legacy tool).",
            "Highlight the #1 Capability gap in that status quo that your product solves uniquely.",
            "Write your above-the-fold Hero H1 + Subheadline directly from those 3 elements and test with 5 target buyers."
        ],
        "## Homepage Positioning Blueprint (Anthony Pierri)\n- **Target Persona:** [Exact role]\n- **Product Category:** [What it literally is]\n- **Status Quo Pain:** [What they hate about their current tool/workflow]\n- **Hero H1 Draft:** [Clear capability + outcome in < 10 words]\n- **Subheadline:** [How it works + who it's for]"
    ),
    "confidence-meter-gist": (
        "The Confidence Meter & Evidence-Guided GIST",
        "Itamar Gilad",
        "Ex-Google PM & Author of Evidence-Guided",
        "Replace opinions and HiPPO debates with an objective 0–10 evidence confidence scale.",
        "When executives or teammates insist their pet feature is a 'sure thing' with zero user proof.",
        [
            "Score every product idea on the Confidence Meter: Opinions/Thematic Support (<1) → Estimates/Plans (1–3) → User Research/Prototypes (3–5) → Live Experiments/Launch Data (5–10).",
            "Use ICE (Impact × Confidence × Ease) where Confidence is strictly grounded in real evidence, not gut feel.",
            "For high-impact, low-confidence ideas, invest in cheap validation steps first instead of full builds.",
            "Organize execution with GIST: Goals → Ideas → Steps (small validation milestones) → Tasks."
        ],
        "## Confidence Meter Score (Itamar Gilad)\n- **Idea:** [Feature / Bet]\n- **Current Evidence Level:** [Self-conviction 0.1 | Pitch deck 0.5 | User interviews 2.0 | Prototype test 4.0 | Live A/B test 8.0]\n- **Next Cheapest Step to Raise Confidence:** [Experiment design]"
    ),
    "google-product-strategy": (
        "Kernel of Good Product Strategy (Diagnosis → Policy → Action)",
        "Satyajeet Salgar",
        "Director of Product Management at Google",
        "Build crisp, falsifiable product strategies grounded in a sharp diagnosis of the core bottleneck.",
        "When your strategy doc reads like marketing fluff and everyone agrees with it because it makes no hard choices.",
        [
            "Write a brutally honest Diagnosis: what is the single biggest challenge or market shift we face?",
            "Define a Guiding Policy: what specific approach (and explicit trade-offs) will we take to overcome it?",
            "Specify Coherent Actions: 3–5 mutually reinforcing bets that execute the policy.",
            "Apply the 'Opposite Test': if the opposite of your strategy sounds stupid, it's a platitude, not a strategy."
        ],
        "## Product Strategy Kernel (Satyajeet Salgar)\n1. **Diagnosis:** [Core problem & market reality]\n2. **Guiding Policy (Explicit Trade-off):** We will choose [X] over [Y].\n3. **Opposite Test Check:** Could a smart competitor plausibly choose [Y]? [Yes/No]\n4. **Coherent Actions:** [3 reinforcing bets]"
    ),
    "empowered-product-teams": (
        "Empowered Product Teams (The Product Operating Model)",
        "Marty Cagan",
        "Founder of SVPG & Author of Inspired / Transformed",
        "Transform feature factories into empowered teams accountable for business outcomes.",
        "When PMs feel like project managers taking orders from sales or executives instead of solving customer problems.",
        [
            "Staff durable, cross-functional teams (PM, Designer, Engineers) given problems to solve rather than feature lists.",
            "Hold PMs accountable for Value & Viability, Designers for Usability, and Engineers for Feasibility — collaborating daily.",
            "Push product discovery upstream so bad ideas are killed in days, not after 3 months of engineering.",
            "Measure leaders on coaching and clear strategic context rather than micromanaging roadmaps."
        ],
        "## Feature Team vs. Empowered Team Audit (Marty Cagan)\n- **How work arrives:** [Feature request from exec vs. Customer problem/outcome]\n- **Triad collaboration:** Are PM, Design, and Eng talking to users together weekly?\n- **Success definition:** [Shipped on time vs. Moved target business metric]"
    ),
    "lean-product-playbook": (
        "The Product-Market Fit Pyramid (Lean Product Process)",
        "Dan Olsen",
        "Author of The Lean Product Playbook",
        "Systematically iterate from target customer and underserved needs up to MVP and UX.",
        "When you're building a 0-to-1 product or new AI feature and need a disciplined path to Product-Market Fit.",
        [
            "Build from the bottom of the pyramid up: (1) Target Customer → (2) Underserved Needs → (3) Value Proposition → (4) Feature Set → (5) UX.",
            "Map customer needs on an Importance vs. Satisfaction matrix to find the highest-opportunity underserved gaps.",
            "Define your MVP as the smallest slice across Value, Usability, Reliability, and Delight — not a broken functional shell.",
            "Test your MVP prototype with target customers and iterate until retention and qualitative pull click."
        ],
        "## PMF Pyramid Canvas (Dan Olsen)\n1. **Target Customer:** [Exact segment]\n2. **Top Underserved Need (High Importance, Low Satisfaction):** [Need]\n3. **Value Proposition:** [How we win on that need]\n4. **MVP Feature Set:** [Smallest lovable slice]\n5. **UX Test Plan:** [5 target user sessions]"
    ),
    "gtm-motions-icp": (
        "GTM Motions & Early Adopter ICP Matrix",
        "Maja Voje",
        "Author of GTM Strategist & Advisor to Google/Bayer",
        "Pick the right Go-to-Market motion and laser-focused Early Customer Profile before scaling spend.",
        "When you've built a great product or AI tool, but growth is flat because you don't know how to acquire early users.",
        [
            "Narrow from broad ICP to an Early Customer Profile (ECP) — the specific subgroup feeling urgent pain today.",
            "Choose 1–2 primary GTM Motions (PLG, Inbound/Content, Outbound, Community, Partnerships, Paid, or Ecosystem).",
            "Match your GTM motion to your ACV (low ACV → PLG/Content; high ACV → Outbound/Enterprise sales).",
            "Validate traction with 10–20 paying customers in your beachhead segment before expanding channels."
        ],
        "## Go-to-Market Launch Plan (Maja Voje)\n- **Early Customer Profile (ECP):** [Hyper-specific beachhead buyer]\n- **Urgent Trigger Event:** [Why they buy NOW]\n- **Primary GTM Motion:** [PLG / Content / Outbound / Community]\n- **First 20 Customers Plan:** [Exact weekly outreach/launch actions]"
    ),
    "ai-era-product-strategy": (
        "Evidence-Backed Product Strategy in the Age of AI",
        "Tim Herbig",
        "Product Strategy Coach & Author of Real Progress",
        "Keep product strategy sharp and human-owned even when AI makes building features 10x cheaper.",
        "When AI lets your team ship prototypes every day, yet you're drowning in unfocused experiments that don't compound.",
        [
            "Recognize that cheaper code increases the cost of bad strategy — choosing *what not to build* matters more than ever.",
            "Connect strategy choices explicitly to verifiable evidence rather than AI-generated generic strategy docs.",
            "Define clear strategic guardrails so teams using AI coding tools stay aligned on the same customer outcome.",
            "Review strategy quarterly against real market shifts, not weekly feature noise."
        ],
        "## AI-Era Strategy Guardrails (Tim Herbig)\n- **Strategic Choice:** We are betting on [X] and deliberately ignoring [Y].\n- **Evidence Backing This Bet:** [Real user/market data]\n- **Kill Criteria:** What signal in 90 days would prove this bet wrong?"
    ),

    # ── 3. AI BUILDING & EVALS (14) ────────────────────────────────────────
    "ai-evals-error-analysis": (
        "Error Analysis & Open Coding for AI Evals",
        "Hamel Husain & Shreya Shankar",
        "Leading AI Evals Educators & Researchers",
        "Stop guessing with generic LLM benchmarks — look at your real traces and build domain-specific evals.",
        "When your AI feature fails unpredictably in production and you don't know what to fix first.",
        [
            "Collect 50–100 real production traces (inputs + LLM outputs) and read them manually as a PM/domain expert.",
            "Perform Open Coding: write short, honest notes on every failure mode you spot without preconceived categories.",
            "Perform Axial Coding: cluster your notes into 5–8 clear, binary (Pass/Fail) failure taxonomies.",
            "Build automated LLM-as-a-Judge or code-based assertions ONLY for your top failure modes — and validate the judge against human labels."
        ],
        "## AI Error Analysis Log (Hamel Husain & Shreya Shankar)\n- **Sample Size:** 50 real production traces\n- **Open Coding Notes:** [List raw failures observed]\n- **Top Failure Modes (Binary Pass/Fail):**\n  1. [Failure Mode A — % of traces]\n  2. [Failure Mode B — % of traces]\n- **Automated Eval to Build First:** [Code check or calibrated LLM-as-a-Judge]"
    ),
    "evals-are-the-new-prd": (
        "Evals Are the New PRD",
        "Ankur Goyal",
        "Founder & CEO of Braintrust",
        "Replace vague natural-language AI specs with executable eval datasets that define 'good' objectively.",
        "When PMs and engineers argue over whether a new prompt or model upgrade is actually better.",
        [
            "Treat your Eval Dataset (golden inputs + expected criteria) as the living PRD for every AI feature.",
            "Capture real user edge cases and bad production outputs directly into your eval dataset every week.",
            "Run every prompt, model, or retrieval change against the eval suite automatically in CI before shipping.",
            "Align PMs and Engineers around a single score dashboard so quality regressions are caught before users see them."
        ],
        "## Eval-Driven PRD Template (Ankur Goyal)\n- **AI Feature:** [Name]\n- **Golden Dataset Size:** [e.g., 50 representative + 20 adversarial cases]\n- **Pass Criteria (Scorers):**\n  1. Accuracy / Groundedness (Pass/Fail)\n  2. Format / Latency (< 3s)\n  3. Tone / Safety\n- **Ship Gate:** Must score >= [90%] with zero regressions on P0 cases."
    ),
    "practical-production-evals": (
        "FAANG Practical Production AI Evals Playbook",
        "Mahesh Yadav",
        "Ex-AI PM at Google, Amazon, Meta & Microsoft",
        "Bridge the 85% prototype-to-production gap by building layered offline and online AI evaluations.",
        "When your AI agent looks great in a demo, but leadership won't sign off on shipping it to real customers.",
        [
            "Define clear business-aligned quality metrics before choosing a model or agent framework.",
            "Layer 3 evaluation stages: Deterministic Code Checks (format/JSON) → Offline LLM Judges → Online Guardrails & User Feedback.",
            "Test adversarial, ambiguous, and out-of-domain inputs — production users never behave like demo scripts.",
            "Track production drift continuously so silent model or prompt degradation triggers alerts."
        ],
        "## Production AI Eval Checklist (Mahesh Yadav)\n- **Layer 1 (Deterministic):** Schema valid? Latency < [X]s? Tool calls valid?\n- **Layer 2 (Offline Quality):** Golden dataset pass rate >= [X]%\n- **Layer 3 (Online Guardrails):** Hallucination/PII checks + thumbs up/down telemetry\n- **Go-Live Sign-Off:** PM + Eng + Safety"
    ),
    "evals-in-claude-code": (
        "Trace-Driven Evals & Observability in Claude Code",
        "Aparna Dhinakaran",
        "Co-Founder & CPO of Arize AI",
        "Turn production agent traces directly into evals and prompt fixes inside your AI coding workflow.",
        "When multi-step AI agents fail mid-chain and you can't tell which tool call or prompt broke.",
        [
            "Instrument full tracing across every LLM call, retrieval step, and tool invocation in your agent.",
            "Inspect failing traces to pinpoint the exact span (retrieval vs. reasoning vs. tool formatting) causing the bug.",
            "Use Claude Code to analyze failing traces, propose prompt/code fixes, and verify them against your eval suite.",
            "Close the loop: every production bug becomes a permanent regression test in your eval set."
        ],
        "## Agent Trace Debugging Workflow (Aparna Dhinakaran)\n1. Pull top 10 failing traces from observability tool.\n2. Identify failing span: [Retrieval | Prompt | Tool Call | Output].\n3. Add failing trace to regression eval set.\n4. Fix prompt/code and re-run eval suite until 100% pass."
    ),
    "frontier-lab-quality-evals": (
        "Frontier-Lab Quality Eval Design",
        "Daniel McKinnon",
        "Ex-PM at Meta & Google, Frontier AI Evals Specialist",
        "Design crisp, unambiguous rubrics that reliably measure complex open-ended AI tasks.",
        "When your AI generates long-form or creative outputs where simple exact-match tests don't work.",
        [
            "Decompose subjective quality ('is this a good answer?') into 3–5 concrete, independently gradable rubric criteria.",
            "Write crystal-clear Pass/Fail definitions with positive and negative few-shot examples for each criterion.",
            "Calibrate human raters first — if two humans disagree on your rubric, an LLM judge will fail too.",
            "Avoid 1–5 Likert scales where possible; binary or 3-tier anchored rubrics yield far higher consistency."
        ],
        "## Rubric-Based Eval Prompt (Daniel McKinnon)\nGrade the AI response strictly on these binary criteria:\n1. **Factually Grounded:** Every claim matches the source context (PASS / FAIL)\n2. **Actionable:** Includes concrete next steps (PASS / FAIL)\n3. **Concise:** Under 200 words without filler (PASS / FAIL)\nReturn JSON with `pass` boolean and 1-sentence justification per criterion."
    ),
    "ai-pm-loop-prototype-eval": (
        "The AI PM Core Loop: Prototype → Observe → Eval",
        "Aman Khan",
        "AI Product Leader & Instructor (Ex-Spotify, Arize)",
        "Master the three-stage engineering loop that separates real AI PMs from traditional feature PMs.",
        "When you're transitioning from traditional SaaS PM to AI PM and want a repeatable workflow for shipping AI features.",
        [
            "Prototype fast: test prompts and real user inputs yourself before writing a 10-page spec.",
            "Instrument Observability early: log inputs, outputs, latency, and user edits from Day 1 of beta.",
            "Build Evals from real failure patterns: turn messy observed errors into systematic automated checks.",
            "Iterate tightly across all three stages — AI products are never 'ship and forget.'"
        ],
        "## AI PM Weekly Loop (Aman Khan)\n- **1. Prototype:** What prompt/model/UX variation are we testing this week?\n- **2. Observe:** What did real users actually type, edit, or abandon?\n- **3. Eval:** Which new failure cases did we add to our test suite?"
    ),
    "mcp-for-product-managers": (
        "Model Context Protocol (MCP) for Product Managers",
        "Bryan Helmig",
        "Co-Founder & CTO of Zapier",
        "Connect LLMs safely to real company tools and workflows using the open MCP standard.",
        "When you want AI agents to take real actions (Slack, CRM, Email, Jira) instead of just chatting.",
        [
            "Understand MCP as the 'USB-C port for AI': one standard protocol connecting any AI model to any external tool/data source.",
            "Start with high-frequency, low-risk read/draft actions (e.g., drafting emails, summarizing tickets) before autonomous writes.",
            "Design clear tool descriptions and strict parameter schemas — LLMs rely on them to pick the right tool.",
            "Add human-in-the-loop approval gates for irreversible actions (sending external emails, modifying billing)."
        ],
        "## MCP Integration Spec (Bryan Helmig)\n- **Target Workflow:** [e.g., Triage support ticket -> Draft reply]\n- **MCP Tools Needed:** [Read Ticket, Search Docs, Create Draft]\n- **Guardrail / Approval Gate:** Require human click before [External Send / Delete]\n- **Success Metric:** Minutes saved per workflow"
    ),
    "context-engineering": (
        "Context Engineering Playbook",
        "Xiankun Wu",
        "Founder of Kuse ($10M ARR in 60 Days)",
        "Win on AI output quality by curating the exact right context, memory, and workspace state.",
        "When prompt tweaking hits a ceiling and your AI still feels generic or forgetful.",
        [
            "Shift focus from 'magic prompt wording' to Context Engineering: supplying structured files, user history, and examples.",
            "Design your product UX so users effortlessly accumulate reusable context (docs, brand voice, past decisions).",
            "Keep context clean and relevant — stuffing irrelevant tokens degrades reasoning and increases hallucinations.",
            "Make context transparent and editable by the user so they trust and improve the AI over time."
        ],
        "## Context Engineering Checklist (Xiankun Wu)\n- **System Context:** Role, rules, and output format\n- **Domain Context:** Relevant docs/data retrieved dynamically\n- **User Context:** Preferences, past examples, and tone\n- **Noise Audit:** Remove any stale or irrelevant context before sending to LLM"
    ),
    "advanced-ai-prototyping": (
        "Advanced AI Prototyping Workflow (Replace Static PRDs)",
        "Sachin Rekhi",
        "Founder & CEO of Notejoy, Reforge Partner",
        "Use interactive AI prototypes to align stakeholders and test with users 10x faster than wireframes.",
        "When a static PRD or Figma mockup fails to convey how an interactive or AI-powered feature actually feels.",
        [
            "Start with a crisp 1-page problem brief + user flow before opening your AI prototyping tool.",
            "Generate a working interactive prototype using real/realistic data (never 'Lorem Ipsum') so edge cases surface immediately.",
            "Put the live clickable prototype in front of 5 target users and executives to gather visceral reactions.",
            "Treat the prototype as a disposable learning artifact — hand engineering clear specs + lessons learned, not messy prototype code."
        ],
        "## AI Prototyping Prompt Brief (Sachin Rekhi)\nBuild an interactive single-page prototype for **[Feature]**.\n- **Target User:** [Persona]\n- **Core Action:** [What happens in 15 seconds]\n- **Realistic Sample Data:** [Include 5 real examples, no Lorem Ipsum]\n- **Constraints:** Clean modern UI, desktop-first, zero backend required."
    ),
    "wix-ai-prototyping": (
        "High-Craft AI Prototyping & Rapid Iteration",
        "Nadav Abrahami",
        "Co-Founder of Wix ($5.5B+ Public Company)",
        "Combine founder-level product taste with rapid AI prototyping to explore 5x more design directions.",
        "When your team gets stuck debating one design direction in meetings instead of seeing real options side-by-side.",
        [
            "Use AI prototyping to generate 3 radically different UX approaches to the same problem in one afternoon.",
            "Critique prototypes ruthlessly as a real first-time user — notice confusion, latency, and visual clutter immediately.",
            "Iterate in tiny, focused steps rather than asking the AI to rewrite the entire app at once.",
            "Keep human judgment on aesthetics, simplicity, and user delight — AI generates options, PMs/designers choose."
        ],
        "## 3-Variant Prototype Challenge (Nadav Abrahami)\n- **Problem:** [User friction to solve]\n- **Variant A (Minimalist):** Fewest clicks possible\n- **Variant B (Guided Wizard):** Step-by-step hand-holding\n- **Variant C (Power-User):** Dense, keyboard-friendly view\n- **Decision Criteria:** Test all 3 with 5 users; pick the fastest Time-to-Value."
    ),
    "claude-code-pm-os": (
        "Claude Code as a PM Operating System",
        "Carl Vellotti",
        "AI PM Educator & Product Leader",
        "Turn a local folder of markdown files + Claude Code into a persistent, context-rich PM workspace.",
        "When you waste hours repeating company context to web chatbots across dozens of disconnected threads.",
        [
            "Organize your PM knowledge (PRDs, strategy, user interviews, metrics) as clean local markdown files in one repo.",
            "Create a master `CLAUDE.md` / `AGENTS.md` file explaining your product, ICP, tone, and folder structure.",
            "Build reusable slash commands / skills for recurring PM tasks (PRD review, interview synthesis, launch comms).",
            "Version-control your PM workspace with Git so every strategy iteration and decision is tracked."
        ],
        "## PM Operating System Folder Structure (Carl Vellotti)\n```\n/pm-os\n  ├── CLAUDE.md          # Product context, ICP, writing style\n  ├── /strategy          # Vision, OKRs, roadmap\n  ├── /research          # Customer interview transcripts\n  ├── /prds              # Active feature specs\n  └── /skills            # Reusable PM workflows\n```"
    ),
    "company-os-claude-code": (
        "Building a Shared Company OS in Claude Code",
        "Jiaona Zhang",
        "CPO at Laurel, Ex-Webflow, Airbnb & Dropbox",
        "Scale AI workflows from solo PM hacks to a shared, high-leverage Company Operating System.",
        "When every PM on your team uses AI differently and organizational knowledge stays siloed.",
        [
            "Centralize shared company context (strategy, customer personas, voice guidelines, metrics definitions) in a shared repo.",
            "Standardize high-frequency team rituals (weekly business reviews, PRD critiques, exec updates) as shared AI skills.",
            "Onboard new PMs with the Company OS on Day 1 so they absorb institutional knowledge in hours instead of months.",
            "Keep the context fresh — assign clear owners to update strategy and metric docs monthly."
        ],
        "## Company OS Rollout Plan (Jiaona Zhang)\n1. **Core Context Files:** Strategy, ICP, Metrics Glossary, Brand Voice\n2. **Top 3 Shared Rituals to Automate:** [WBR prep, PRD critique, Customer synthesis]\n3. **Context Owner:** [PM Lead] updates monthly\n4. **Adoption Metric:** % of team running >= 3 shared workflows/week"
    ),
    "anti-slop-ai-workflow": (
        "Using AI Without Producing 'AI Slop'",
        "Matthew Wensing",
        "VP of Product at Customer.io",
        "Keep your writing, strategy, and specs sharp, opinionated, and human—never generic LLM filler.",
        "When AI-written PRDs and Slack updates start sounding verbose, repetitive, and devoid of real product judgment.",
        [
            "Never delegate the core thinking or opinion to AI — start with your own messy bullet points and raw convictions.",
            "Feed AI concrete, proprietary evidence (real customer quotes, real numbers) so it can't fall back on generic clichés.",
            "Use AI as a ruthless *critic* (red-teaming your logic) rather than a verbose *ghostwriter*.",
            "Edit ruthlessly: cut 40% of AI output and remove corporate buzzwords before sharing with your team."
        ],
        "## Anti-Slop AI Critic Prompt (Matthew Wensing)\nRead my draft PRD below. Do NOT rewrite it in corporate fluff. Instead:\n1. Point out the 3 weakest logical assumptions.\n2. Highlight any vague sentences lacking concrete evidence.\n3. Tell me what a skeptical Staff Engineer or CFO would challenge first."
    ),
    "claude-code-product-loops": (
        "Building Effective Product Loops in Claude Code",
        "Tyler Folkman",
        "Chief AI & Product Officer",
        "Close the loop between customer feedback, analytics, prototyping, and shipping inside an agentic workflow.",
        "When your AI usage stops at one-off prompts instead of compounding into faster product iteration cycles.",
        [
            "Map your end-to-end product loop: Signal Collection → Diagnosis → Hypothesis → Prototype/Ship → Measure.",
            "Automate the highest-friction handoff in that loop first using structured scripts + agent skills.",
            "Keep humans at the high-judgment gates (problem selection, taste, final ship approval).",
            "Measure cycle time from customer insight to validated fix — aim to compress weeks into days."
        ],
        "## Agentic Product Loop Map (Tyler Folkman)\n- **1. Signal In:** [Support / Analytics / Interviews]\n- **2. Agent Analysis:** [Cluster top 3 friction points]\n- **3. Human Gate:** PM picks #1 highest-leverage bet\n- **4. Fast Build & Verify:** Prototype + Eval check -> Ship"
    ),

    # ── 4. GROWTH & PLG (9) ────────────────────────────────────────────────
    "reforge-growth-loops": (
        "Growth Loops & The Four Fits (Reforge)",
        "Brian Balfour",
        "Founder & CEO of Reforge, Ex-VP Growth at HubSpot",
        "Replace linear AARRR funnels with self-compounding Growth Loops aligned across Four Fits.",
        "When paid ads are getting more expensive and you need sustainable, compounding product-led acquisition.",
        [
            "Design a closed Growth Loop: New User → Core Action → Output/Artifact → Reinvested to acquire the Next User (Viral, Content, or Paid).",
            "Validate all Four Fits together: Market-Product Fit, Product-Channel Fit, Channel-Model Fit, and Model-Market Fit.",
            "Remember that Retention is the foundation of every growth loop — pouring users into a leaky bucket kills compounding.",
            "Identify your primary loop's biggest bottleneck and focus 80% of growth experiments there."
        ],
        "## Growth Loop Blueprint (Brian Balfour)\n- **Loop Type:** [Viral / UGC Content / Paid / Sales]\n- **Step 1 (Input):** How does a new user enter?\n- **Step 2 (Action):** What core value action do they take?\n- **Step 3 (Output):** What shareable/indexable output does that create?\n- **Step 4 (Reinvestment):** How does that output bring the next user?"
    ),
    "product-led-growth-system": (
        "The Bowling Alley & Product-Led Growth System",
        "Wes Bush",
        "Author of Product-Led Growth & CEO of ProductLed",
        "Guide new signups straight to their first 'Aha!' win with zero friction and clear bumpers.",
        "When 70%+ of free signups never return after Day 1 because onboarding is confusing or slow.",
        [
            "Map every single step between Signup and First Value ('Straight-Line Onboarding') and eliminate at least 30% of steps.",
            "Add Product Bumpers (checklists, tooltips, empty-state templates) to keep users in the lane.",
            "Add Conversational Bumpers (behavior-triggered emails/messages) to pull stalled users back.",
            "Give away a genuine self-serve win for free before asking for a credit card or sales call."
        ],
        "## Straight-Line Onboarding Audit (Wes Bush)\n- **First Value Milestone:** [Exact action proving value]\n- **Current Steps from Signup to Value:** [Count]\n- **Steps to Delete (Red):** [Remove now]\n- **Steps to Delay (Yellow):** [Ask later]\n- **Must-Keep Steps (Green):** [Core path]"
    ),
    "eureka-plg-onboarding": (
        "The EUREKA Product-Led Onboarding Framework",
        "Ramli John",
        "Author of Product-Led Onboarding",
        "Engineer a repeatable onboarding sequence that turns first-time signups into lifelong active users.",
        "When your activation rate is stuck below 25% and users drop off before experiencing your core feature.",
        [
            "Establish an Onboarding Team (PM, Growth, Design, CS) — onboarding is too critical to be nobody's owner.",
            "Understand your user's desired outcome and identify the exact 'Aha!' Moment correlation in your data.",
            "Refine onboarding by cutting friction (forms, verifications, blank canvases) and guiding users to a Quick Win.",
            "Keep iterating with cohort retention tracking — measure Day-1, Day-7, and Day-30 activation lift."
        ],
        "## EUREKA Onboarding Checklist (Ramli John)\n- **E**stablish cross-functional owner\n- **U**nderstand user's #1 desired outcome\n- **R**efine signup-to-value path (cut friction)\n- **E**valuate activation drop-off by step\n- **K**eep users engaged with triggered nudges\n- **A**pply weekly A/B experiments"
    ),
    "quantitative-growth-models": (
        "Quantitative Growth Modeling",
        "Hila Qu",
        "Former VP of Growth at GitLab & Acorns",
        "Build a spreadsheet growth model that reveals which single lever moves revenue the most.",
        "When your growth team runs random A/B tests without knowing whether Acquisition, Activation, or Monetization has the highest ROI.",
        [
            "Map your end-to-end user math in a spreadsheet: Traffic → Signup → Activated → Retained → Paid → Expanded.",
            "Plug in real baseline conversion rates for every step.",
            "Run sensitivity analysis: simulate a +10% lift at each step to see which single lever creates the biggest 12-month impact.",
            "Focus your quarterly growth roadmap strictly on the top 1–2 highest-leverage bottlenecks."
        ],
        "## Quantitative Growth Model Inputs (Hila Qu)\n1. Monthly Visitors: [N]\n2. Visitor -> Signup %: [X%]\n3. Signup -> Activated %: [X%]\n4. Activated -> Retained (D30) %: [X%]\n5. Retained -> Paid %: [X%]\n6. **Highest-ROI Bottleneck (+10% simulation):** [Step]"
    ),
    "meta-product-growth-system": (
        "Meta's Understand → Identify → Execute Growth System",
        "Andre Nader",
        "9+ Years Product Growth Leader at Meta (Facebook)",
        "Run disciplined, high-velocity growth execution using Meta's battle-tested 3-step loop.",
        "When your team ships experiments slowly or jumps straight to solutions before diagnosing root causes.",
        [
            "Understand: dive deeply into instrumentation, user segments, and funnel drop-offs until you know *why* a metric moves.",
            "Identify: generate a broad backlog of hypotheses and size each opportunity by Reach × Expected Lift.",
            "Execute: ship clean, well-powered experiments rapidly — optimize for learning velocity per quarter.",
            "Maintain strict guardrail metrics (latency, spam, retention) so short-term growth hacks never hurt long-term trust."
        ],
        "## Meta Growth Experiment Spec (Andre Nader)\n- **Understand (Data Insight):** [What exact drop-off did we observe?]\n- **Identify (Hypothesis):** If we [change], then [segment] will [action], lifting [metric] by [X%].\n- **Execute (Test Design):** Target sample size + Primary Metric + Guardrail Metrics."
    ),
    "plg-iceberg-8-layers": (
        "The 8 Layers of the PLG Iceberg",
        "Jaryd Hermann",
        "Product Growth Leader & Author of How They Grow",
        "Look beneath surface-level free trials to align all 8 hidden operational layers required for true PLG.",
        "When your company slapped a 'Start Free Trial' button on a sales-led product and wondered why PLG failed.",
        [
            "Verify the visible tip: Self-Serve Signup, Fast Time-to-Value, and Intuitive UX.",
            "Build the hidden foundation beneath the waterline: Usage Telemetry, Product-Qualified Leads (PQLs), Transparent Pricing, Lifecycle Messaging, and Self-Serve Billing.",
            "Align Sales and Product so reps reach out *only* when PQL usage signals show real team expansion intent.",
            "Audit which of the 8 layers is weakest before spending more money on top-of-funnel acquisition."
        ],
        "## 8-Layer PLG Iceberg Audit (Jaryd Hermann)\nScore each 1–5:\n1. Acquisition Loop | 2. Self-Serve Onboarding | 3. Activation/Aha | 4. Habit/Retention | 5. Usage Telemetry | 6. PQL Scoring | 7. Self-Serve Pricing/Billing | 8. Product-Led Sales Handoff"
    ),
    "b2b-plg-simplification": (
        "B2B Product-Led Growth & Radical Simplification",
        "Ben Williams",
        "2x VP of Product at Snyk & CloudBees",
        "Win bottom-up B2B adoption by removing enterprise complexity for individual practitioners first.",
        "When B2B users love the idea of your product, but setup requires IT tickets, procurement, or complex configuration.",
        [
            "Design for the End-User Practitioner (e.g., developer, PM, analyst) to get solo value in under 5 minutes.",
            "Ruthlessly simplify setup — offer 1-click OAuth, sample datasets, or instant sandbox environments.",
            "Create natural team-collaboration triggers (sharing a report, inviting a reviewer) that drive bottom-up expansion.",
            "Layer enterprise governance (SSO, RBAC, audit logs) on the paid/enterprise tier without cluttering the free experience."
        ],
        "## B2B Simplification Audit (Ben Williams)\n- **Solo User First Win (< 5 mins):** [What can 1 person accomplish without IT?]\n- **Setup Friction to Kill:** [Remove manual config / sales gate]\n- **Team Expansion Trigger:** [Natural sharing/collaboration hook]"
    ),
    "airbnb-growth-localization": (
        "Airbnb's Growth, Referrals & Localization Playbook",
        "Mona Gandhi",
        "Early Growth Team Leader at Airbnb ($0 → $85B)",
        "Scale global growth by pairing localized market understanding with high-trust referral loops.",
        "When expanding your product into new regions or trying to turn happy users into an organic acquisition channel.",
        [
            "Treat localization as product-market adaptation (payments, trust signals, local norms), not just text translation.",
            "Design double-sided referral loops where both sender and receiver get meaningful, product-native value.",
            "Instrument granular regional funnels to spot hidden local friction (e.g., missing local payment methods).",
            "Pair aggressive experimentation with obsessive focus on user trust and brand quality."
        ],
        "## Localization & Referral Checklist (Mona Gandhi)\n- **Target Market:** [Country/Region]\n- **Local Friction Check:** Language, currency, local payment methods, trust cues\n- **Double-Sided Referral Offer:** Sender gets [X], Receiver gets [Y] upon [Activation Event]"
    ),
    "ai-experimentation-ab-testing": (
        "AI Experimentation & A/B Testing Framework",
        "Frederic de Todaro",
        "Chief Product & Technology Leader, Experimentation Expert",
        "Run rigorous controlled experiments on non-deterministic AI features without fooling yourself.",
        "When you launch a new AI feature or prompt and need statistically valid proof that it improved business outcomes.",
        [
            "Define one crisp Primary Success Metric (OEC — Overall Evaluation Criterion) and 2–3 Guardrail Metrics (latency, cost per query, error rate).",
            "Pair offline LLM evals (quality) with online A/B tests (real user retention, task completion, revenue).",
            "Check sample size and novelty effects — users click shiny AI buttons on Day 1, so measure Day-14+ repeat usage.",
            "Document every experiment's hypothesis and outcome (wins AND losses) in a shared learning log."
        ],
        "## AI A/B Test Plan (Frederic de Todaro)\n- **Hypothesis:** [Change] will lift [Primary Metric] by [X%]\n- **Offline Eval Gate Passed?** [Yes/No]\n- **Guardrails:** Latency < [X]s, Cost/User < $[X], Retention neutral/positive\n- **Test Duration:** Minimum 14 days to filter out AI novelty effect"
    ),

    # ── 5. PRICING & MONETIZATION (6) ──────────────────────────────────────
    "saas-ai-pricing-masterclass": (
        "SaaS & AI Pricing Masterclass (Value Metrics & Packaging)",
        "Kyle Poyar",
        "Co-Founder of Tremendous / Growth Unhinged & Ex-OpenView Partner",
        "Align pricing directly with customer value using hybrid seat + usage/outcome metrics.",
        "When you're pricing a new AI feature or rethinking SaaS tiers and don't know whether to charge per seat or per usage.",
        [
            "Pick the right Value Metric first — what unit scales naturally as the customer gets more value (seats, credits, tasks, outcomes)?",
            "Design 3–4 clean Good / Better / Best packages mapped to distinct buyer personas, not random feature splits.",
            "For AI products, consider Hybrid Pricing (predictable base platform fee + flexible usage/credit pool) to protect margins.",
            "Test willingness-to-pay directly with customers and revisit pricing every 6–12 months as value grows."
        ],
        "## AI & SaaS Pricing Blueprint (Kyle Poyar)\n- **Value Metric:** [e.g., Active seats + AI credits / resolved tickets]\n- **Free / Starter:** Solo practitioner quick win\n- **Pro / Growth:** Team collaboration + higher usage limits\n- **Enterprise:** Security (SSO/RBAC), custom limits, SLA\n- **Margin Check:** Ensure AI token cost stays < 20% of tier price."
    ),
    "plg-monetization-paywalls": (
        "PLG Monetization & Contextual Paywall Playbook",
        "Andrew Capland",
        "2x Head of Growth at Wistia & Postscript",
        "Convert free users into paying customers by placing upgrade prompts at moments of peak value.",
        "When you have lots of active free users, yet free-to-paid conversion is stuck under 2%.",
        [
            "Audit what you give away for free vs. behind the paywall — keep core activation free, gate scale, collaboration, or advanced automation.",
            "Replace generic 'Upgrade Now' banners with Contextual Paywalls triggered right when a user hits a natural limit.",
            "Show a clear preview of the locked value (what they unlock in 1 click) right inside the upgrade modal.",
            "Track Free-to-Paid conversion rate by trigger point to double down on the highest-converting upgrade moments."
        ],
        "## Contextual Paywall Audit (Andrew Capland)\n- **Free Value (Activation):** [What users must experience free]\n- **Natural Scale Limit (Paywall Trigger):** [e.g., 3rd project, team invite, export]\n- **Upgrade Modal Copy:** Highlight exact outcome unlocked + transparent price."
    ),
    "rapid-saas-monetization": (
        "Rapid SaaS Distribution & Monetization Engine",
        "Thibault Louis-Lucas",
        "Founder who built & sold $10M+ in SaaS (TweetHunter, Taplio)",
        "Validate willingness-to-pay fast through audience-led launches, simple pricing, and relentless shipping.",
        "When you're launching a lean 0-to-1 SaaS or AI tool and want fast revenue validation without VC burn.",
        [
            "Build distribution alongside the product (building in public, free mini-tools, creator partnerships) from Week 1.",
            "Launch with dead-simple, transparent pricing (1–2 paid plans) and charge from Day 1 to validate real demand.",
            "Watch churn and customer support chats obsessively — fix the #1 reason people cancel before scaling acquisition.",
            "Ship weekly visible improvements and announce them publicly to keep momentum and word-of-mouth compounding."
        ],
        "## Rapid SaaS Launch Checklist (Thibault Louis-Lucas)\n- **1 Free Distribution Magnet:** [Mini-tool / template to attract ICP]\n- **Simple Pricing:** 2 clear monthly/annual tiers (charge Day 1)\n- **Weekly Shipping Cadence:** 1 user-facing improvement + 1 public update/week"
    ),
    "bootstrapped-saas-engine": (
        "Bootstrapped B2B SaaS Growth & Pricing Engine",
        "Guillaume Moubeche",
        "Founder & CEO of Lempire ($150M+ Valuation Bootstrapped)",
        "Scale a profitable B2B SaaS from $1,000 to $150M+ by combining community, multi-product expansion, and disciplined pricing.",
        "When you want to grow sustainably on customer revenue rather than burning investor cash on paid ads.",
        [
            "Talk to your first 100 paying customers personally to nail positioning and uncover expansion use cases.",
            "Turn your brand and founder story into a community moat that lowers Customer Acquisition Cost (CAC) dramatically.",
            "Raise prices and introduce higher-tier plans as your product's proven ROI increases.",
            "Expand LTV by launching adjacent products for the exact same ICP once your flagship product has strong retention."
        ],
        "## Bootstrapped Profitability Check (Guillaume Moubeche)\n- **CAC Payback Target:** < 3 months\n- **Community / Content Flywheel:** [Where our ICP hangs out daily]\n- **Expansion Path:** How can an existing customer pay 2x more in 12 months?"
    ),
    "productized-subscription-pricing": (
        "Productized Subscription Pricing Model",
        "Brett Williams",
        "Founder of Designjoy ($2M/Yr One-Person Subscription Business)",
        "Package recurring expertise or workflows into a flat, async, pause-anytime subscription.",
        "When traditional hourly billing or complex custom enterprise quotes slow down deals and cap your leverage.",
        [
            "Eliminate custom proposals and endless scoping calls — offer one crystal-clear flat monthly price.",
            "Define explicit operating boundaries (e.g., async queue, one active request at a time, 48-hour turnaround).",
            "De-risk the buyer's decision with a 'Pause or Cancel Anytime' guarantee.",
            "Standardize your delivery workflow so quality stays consistently high at scale."
        ],
        "## Productized Offer Sheet (Brett Williams)\n- **Flat Monthly Price:** $[X]/mo (no hidden fees)\n- **Delivery Cadence:** [e.g., 48-hour async turnaround]\n- **Scope Guardrail:** [1 active request at a time]\n- **Risk Reversal:** Pause or cancel anytime with 1 click"
    ),
    "saas-survival-ai-pricing": (
        "Surviving AI as a SaaS Company (Defensibility & Value Pricing)",
        "Linda Tong",
        "CEO of Webflow, Ex-Google & AppDynamics Product Leader",
        "Evolve legacy seat-based SaaS into an AI-native platform with durable workflow moats and value-aligned pricing.",
        "When AI agents threaten to reduce your customers' headcount and erode your traditional per-seat SaaS revenue.",
        [
            "Audit whether your product is a 'thin UI wrapper' or a deep System of Record + Workflow Orchestration layer.",
            "Embed AI directly into the core customer workflow where proprietary context and permissions live.",
            "Transition gradually from pure per-seat pricing toward value/usage-aligned tiers so AI efficiency grows your revenue instead of shrinking it.",
            "Invest in ecosystem, templates, and enterprise trust — the moats standalone AI models cannot easily copy."
        ],
        "## AI-Era SaaS Defensibility Audit (Linda Tong)\n1. **Proprietary Data / Context Moat:** What data lives in our system that an LLM lacks?\n2. **Seat-Compression Risk:** If AI makes 1 user do the work of 5, how does our pricing adapt?\n3. **AI-Native Workflow Upgrade:** Where does AI remove 80% of manual toil inside our core loop?"
    ),

    # ── 6. CAREER & INTERVIEWS (8) ─────────────────────────────────────────
    "magic-loop-promotion": (
        "The Magic Loop Framework for Getting Promoted",
        "Ethan Evans",
        "Retired Amazon VP & Executive Career Coach",
        "Accelerate promotions by proactively aligning your work with your manager's top priorities.",
        "When you're working hard and delivering great work, yet still getting passed over for promotion.",
        [
            "Step 1: Do your current job exceptionally well to earn baseline trust.",
            "Step 2: Ask your manager directly: 'How can I help you with your biggest priority right now?'",
            "Step 3: Deliver on what they ask (not just what you find fun) to make their life measurably easier.",
            "Step 4: Ask what skills or scope you need to demonstrate next for promotion — repeat the loop until promoted."
        ],
        "## The Magic Loop 1:1 Script (Ethan Evans)\n1. Confirm current deliverables are 100% green.\n2. Ask: *\"What is the #1 headache on your plate this quarter that I could take off your hands?\"*\n3. Deliver it cleanly and communicate impact concisely.\n4. Ask: *\"What specific next-level scope do I need to demonstrate over the next 2 quarters to be ready for [Target Level]?\"*"
    ),
    "cracking-pm-interview": (
        "Cracking the PM Interview System",
        "Gayle Laakmann McDowell",
        "Author of Cracking the PM Interview & Ex-Google",
        "Structure product, behavioral, and analytical interview answers clearly so interviewers can score every signal.",
        "When preparing for Big Tech or top-tier startup PM interview loops.",
        [
            "Master the 4 core interview types: Product Design, Metrics/Execution, Strategy, and Behavioral (STAR/Nugget-First).",
            "Lead behavioral answers with a 1-sentence 'Nugget' (headline) before diving into Situation, Action, and quantified Result.",
            "In Product Design, resist jumping to solutions — clarify the goal, segment users deeply, and prioritize one pain point.",
            "Demonstrate product judgment by explicitly discussing trade-offs, risks, and how you would measure success."
        ],
        "## Nugget-First STAR Answer Template (Gayle Laakmann McDowell)\n- **Nugget (1-line headline):** \"I led the launch of [X], which increased [metric] by [Y%].\"\n- **Situation:** Context & stakes\n- **Task:** My specific PM ownership\n- **Action:** 3 concrete decisions + trade-offs I made\n- **Result:** Quantified impact + what I learned"
    ),
    "circles-interview-method": (
        "The CIRCLES Method for Product Sense Interviews",
        "Lewis C. Lin",
        "Author of Decode and Conquer (500K+ Readers)",
        "Navigate any open-ended Product Design interview question with calm, structured rigor.",
        "When an interviewer asks 'Design an alarm clock for the blind' or 'Build an AI feature for Airbnb.'",
        [
            "C — Comprehend the situation (clarify goal, constraints, platform); I — Identify the target customer persona.",
            "R — Report customer needs / pain points (use JTBD user stories); C — Cut through prioritization to pick 1–2 top pains.",
            "L — List 3 creative solutions (include 1 moonshot + 1 pragmatic MVP).",
            "E — Evaluate trade-offs (impact, effort, risks); S — Summarize your final recommendation and key success metric."
        ],
        "## CIRCLES Interview Cheat Sheet (Lewis C. Lin)\n- **C**omprehend the situation & goal\n- **I**dentify target user segments (pick 1)\n- **R**eport user pain points\n- **C**ut / Prioritize the #1 pain\n- **L**ist 3 solutions (pick 1)\n- **E**valuate trade-offs & risks\n- **S**ummarize recommendation + North Star metric"
    ),
    "never-search-alone-cmf": (
        "Never Search Alone (Candidate-Market Fit & Job Search Councils)",
        "Phyl Terry",
        "Author of Never Search Alone & Product Leader",
        "Treat your job search like a Product Discovery project with peer support and real market feedback.",
        "When you're sending 100+ cold applications into a black hole and feeling isolated or burned out.",
        [
            "Join or form a 6-person Job Search Council (JSC) that meets weekly for accountability and honest feedback.",
            "Run a 'Listening Tour': talk to 15–20 peers and hiring managers to discover what the market actually values right now.",
            "Define your Candidate-Market Fit (CMF) statement — the exact overlap of your superpowers and market demand.",
            "Create a Mnookin Two-Pager before negotiating so you evaluate offers on role clarity, support, and growth — not just salary."
        ],
        "## Candidate-Market Fit Statement (Phyl Terry)\n- **Target Role & Level:** [e.g., Senior AI PM]\n- **Target Company Stage:** [e.g., Series B–D B2B SaaS]\n- **My Proven Superpower:** [Specific 0-to-1 or Growth strength]\n- **Listening Tour Goal:** 15 informational chats in 30 days"
    ),
    "google-pm-job-search-system": (
        "The Complete PM Job Search Funnel",
        "Diego Granados",
        "AI PM at Google, Ex-Microsoft & LinkedIn",
        "Optimize every stage of your PM job search funnel from tailored resume to mock-interview mastery.",
        "When you're breaking into PM or targeting FAANG/AI PM roles and need an end-to-end execution system.",
        [
            "Diagnose your personal funnel: Low interviews = fix Resume/Targeting; Failing screens = fix Storytelling; Failing loops = fix Product Sense/Execution.",
            "Rewrite resume bullets using Impact-First framing (Accomplished [X] as measured by [Y] by doing [Z]).",
            "Combine targeted warm referrals with tailored applications instead of spray-and-pray applying.",
            "Practice out loud with real mock partners and record yourself to eliminate rambling."
        ],
        "## PM Job Search Funnel Tracker (Diego Granados)\n- **Stage 1 (Apps -> Recruiter Screen):** Target >= 15% (If low -> rewrite resume impact bullets)\n- **Stage 2 (Screen -> Hiring Manager):** Target >= 50% (If low -> sharpen 'Tell me about yourself')\n- **Stage 3 (Onsite -> Offer):** Target >= 30% (If low -> do 10 timed mock interviews)"
    ),
    "high-leverage-pm-job-search": (
        "High-Leverage PM Job Search Without Burnout",
        "Shobhit Chugh",
        "Ex-Google PM & Career Coach (1,000+ PMs Coached)",
        "Land senior PM offers by focusing on high-signal networking, story banks, and executive communication.",
        "When you're working a full-time job and only have 5–8 hours a week to run a serious PM job search.",
        [
            "Build a reusable 'Story Bank' of 8–10 crisp career stories mapped to common themes (conflict, failure, ambiguity, 0-to-1, data).",
            "Focus 80% of your outreach on hiring managers and high-fit roles rather than applying to 200 random postings.",
            "Communicate like a senior peer in interviews: pause to think, structure top-down, and ask sharp strategic questions.",
            "Negotiate holistically (base, equity, sign-on, level) once you have competing leverage."
        ],
        "## PM Interview Story Bank Matrix (Shobhit Chugh)\nPrepare 1 crisp STAR+L story for each:\n1. Biggest 0-to-1 Launch | 2. Saying NO to a Stakeholder | 3. A Product Failure & Pivot | 4. Data-Driven Trade-Off | 5. Cross-Functional Conflict | 6. Influencing Without Authority"
    ),
    "zapier-ai-fluency-rubric": (
        "Zapier's AI Fluency Rubric for PMs",
        "Wade Foster",
        "Co-Founder & CEO of Zapier",
        "Level up from 'Capable' AI user to 'Transformative' AI Product Builder using Zapier's 4-level hiring rubric.",
        "When you want to benchmark your AI PM skills for promotions, performance reviews, or AI PM interviews.",
        [
            "Level 1 (Unacceptable): Avoids AI tools or ignores how AI changes workflows.",
            "Level 2 (Capable): Uses ChatGPT/Claude for basic drafting, summaries, and one-off Q&A.",
            "Level 3 (Adoptive): Integrates AI daily into core PM workflows (prototyping, synthesis, automated agents).",
            "Level 4 (Transformative): Re-architects entire team systems, builds reusable AI tools/evals, and raises the whole org's bar."
        ],
        "## Personal AI Fluency Self-Assessment (Wade Foster)\n- **Current Level:** [Capable | Adoptive | Transformative]\n- **1 Workflow I Use AI For Daily:** [e.g., Customer synthesis]\n- **1 Reusable Tool/Agent I Built for My Team (Transformative Proof):** [Project + hours saved]"
    ),
    "making-of-a-manager-ai": (
        "The Making of a Manager (People, Purpose, Process in AI)",
        "Julie Zhuo",
        "Author of The Making of a Manager & Ex-VP Design at Meta",
        "Lead high-performing product teams through AI disruption by anchoring on Purpose, People, and Process.",
        "When stepping into product leadership or guiding a team feeling anxious about AI changing their roles.",
        [
            "Anchor every leadership decision on 3 levers: Purpose (shared 'why'), People (skills & motivation), and Process (how work flows).",
            "Give direct, specific, timely feedback — caring personally while challenging directly builds psychological safety.",
            "In the AI era, model curiosity openly: share your own AI experiments and failures so the team feels safe learning.",
            "Measure yourself as a leader by the outcomes and growth of your team, not your solo heroics."
        ],
        "## 3P Leadership Diagnostic (Julie Zhuo)\nWhen a project stalls, diagnose which lever is broken:\n- **Purpose:** Does everyone agree on what winning looks like?\n- **People:** Do we have the right skills, clarity, and motivation?\n- **Process:** Are handoffs, reviews, or decision rights creating friction?"
    ),
}

def main():
    mined = json.loads(MINED_PATH.read_text(encoding="utf-8"))
    frameworks = []
    for item in mined:
        fid = item["id"]
        if fid not in PLAYBOOKS:
            raise ValueError(f"Missing playbook metadata for {fid}")
        name, guest_clean, guest_role, tagline, when_to_use, steps, copy_template = PLAYBOOKS[fid]
        best_q = item["candidate_quotes"][0]
        # Buffer YouTube link by -15s (minimum 0) to account for audio-to-video offset per AGENTS.md
        yt_secs = max(0, best_q["seconds"] - 15)
        frameworks.append({
            "id": fid,
            "stage": item["stage"],
            "audience": item["audience"],
            "name": name,
            "tagline": tagline,
            "when_to_use": when_to_use,
            "steps": steps,
            "copy_template": copy_template,
            "guest": guest_clean,
            "guest_role": guest_role,
            "episode_title": item["title"],
            "episode_date": item["date"],
            "episode_file": item["file"],
            "verbatim_quote": best_q["excerpt"],
            "quote_speaker": best_q["speaker"],
            "timestamp_hhmmss": best_q["timestamp"],
            "timestamp_seconds": best_q["seconds"],
            "youtube_start_seconds": yt_secs,
            "youtube_url": item["youtube_url"],
            "substack_url": item["substack_url"]
        })

    OUT_PATH.write_text(json.dumps(frameworks, indent=2, ensure_ascii=False), encoding="utf-8")
    js_path = OUT_PATH.with_suffix(".js")
    js_path.write_text("window.GROWTHPOD_FRAMEWORKS = " + json.dumps(frameworks, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"Built {len(frameworks)} curated frameworks -> {OUT_PATH} (+ {js_path.name})")

if __name__ == "__main__":
    main()
