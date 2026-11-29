/**
 * ProofPM v2.0 — Zero-Cost Client-Side PM Problem Diagnoser & Vibe-Code Prompt Engine
 * Maps plain-English PM bottlenecks (< 20ms, zero API key) to top 3 verified operator playbooks
 * and assembles custom Vibe-Code (Claude Code / Cursor / Lovable) & PM Strategy prompts.
 */

(function (global) {
  const PAIN_RULES = [
    {
      label: "Onboarding & Form Drop-Off Friction",
      stage: "growth-plg",
      triggers: [
        "form", "fill up", "fill-up", "signup", "sign up", "onboard", "onboarding",
        "last steps", "last two steps", "drop", "drop-off", "dropoff", "abandon",
        "activation", "first time", "friction", "wizard", "checkout", "step"
      ],
      boostTerms: ["onboarding", "straight-line", "eureka", "bowling alley", "activation", "friction", "funnel", "drop-off", "plg", "simplification"],
      boostIds: ["product-led-growth-system", "eureka-plg-onboarding", "quantitative-growth-models", "b2b-plg-simplification"],
    },
    {
      label: "Retention, Churn & Growth Loops",
      stage: "growth-plg",
      triggers: [
        "churn", "retention", "retain", "returning", "coming back", "viral", "referral",
        "growth", "acquisition", "cac", "funnel", "a/b test", "experiment", "metrics"
      ],
      boostTerms: ["growth loop", "retention", "four fits", "experiment", "funnel", "referral", "localization", "plg"],
      boostIds: ["reforge-growth-loops", "meta-product-growth-system", "quantitative-growth-models", "ai-experimentation-ab-testing"],
    },
    {
      label: "AI Evals, Hallucinations & Production Reliability",
      stage: "ai-building-evals",
      triggers: [
        "hallucinat", "eval", "evals", "production", "in prod", "demo works", "unreliable", "agent fails",
        "llm", "accuracy", "prompt fails", "traces", "error", "slop", "rubric", "quality", "guardrail"
      ],
      boostTerms: ["eval", "error analysis", "production", "traces", "observability", "rubric", "context engineering", "slop"],
      boostIds: ["ai-evals-error-analysis", "practical-production-evals", "evals-are-the-new-prd", "evals-in-claude-code", "frontier-lab-quality-evals"],
    },
    {
      label: "AI Prototyping, Anti-Slop Specs & Vibe-Coding Workflows",
      stage: "ai-building-evals",
      triggers: [
        "vibe code", "vibe-code", "prototype", "claude code", "cursor", "lovable", "bolt",
        "mcp", "context", "agent", "workflow", "automate", "company os", "pm os", "codex",
        "ai-slop", "ai slop", "bloated", "prd", "prds"
      ],
      boostTerms: ["anti-slop", "slop", "prd", "claude code", "prototyp", "mcp", "context engineering", "operating system"],
      boostIds: ["anti-slop-ai-workflow", "evals-are-the-new-prd", "advanced-ai-prototyping", "claude-code-pm-os", "context-engineering"],
    },
    {
      label: "Pricing, Packaging & AI Monetization",
      stage: "pricing-monetization",
      triggers: [
        "price", "pricing", "charge", "monetiz", "paywall", "free to paid", "free-to-paid",
        "upgrade", "conversion", "tier", "package", "packaging", "seat", "usage", "credit", "margin", "revenue", "saas"
      ],
      boostTerms: ["pricing", "value metric", "paywall", "monetiz", "packaging", "upgrade", "subscription", "saas"],
      boostIds: ["saas-ai-pricing-masterclass", "plg-monetization-paywalls", "saas-survival-ai-pricing", "rapid-saas-monetization"],
    },
    {
      label: "Stakeholder Pushback, 'Just Add AI' & Strategy Alignment",
      stage: "strategy-positioning",
      triggers: [
        "stakeholder", "ceo", "hippo", "exec", "execs", "executive", "unvalidated", "just add ai",
        "feature factory", "roadmap", "prioritiz", "rice", "ice", "strategy", "say no", "trade-off", "alignment", "build trap"
      ],
      boostTerms: ["confidence meter", "build trap", "strategy stack", "playing to win", "empowered", "evidence", "outcome", "gist"],
      boostIds: ["confidence-meter-gist", "escaping-the-build-trap", "product-strategy-stack", "playing-to-win-strategy", "empowered-product-teams"],
    },
    {
      label: "Positioning, Homepage Messaging & Go-to-Market",
      stage: "strategy-positioning",
      triggers: [
        "position", "homepage", "landing page", "messaging", "copy", "gtm", "go-to-market",
        "launch", "icp", "early adopter", "pmf", "product-market fit", "differentiator"
      ],
      boostTerms: ["positioning", "homepage", "gtm", "go-to-market", "early adopter", "icp", "product-market fit", "value proposition"],
      boostIds: ["b2b-positioning-framework", "gtm-motions-icp", "lean-product-playbook", "playing-to-win-strategy"],
    },
    {
      label: "User Discovery, Interviews & Customer Research",
      stage: "discovery-users",
      triggers: [
        "discover", "user interview", "customer interview", "research", "empathy", "pain point",
        "assumption", "delight", "design", "ux", "feedback", "tickets", "synthesis"
      ],
      boostTerms: ["opportunity solution tree", "discovery", "user", "interview", "research", "delight", "design-led", "assumption"],
      boostIds: ["opportunity-solution-tree", "continuous-product-discovery", "knowing-your-users", "product-delight-model", "ai-powered-discovery"],
    },
    {
      label: "PM Interviews, Job Search, Promotion & Leadership",
      stage: "career-interviews",
      triggers: [
        "interview", "job", "resume", "hiring", "offer", "promot", "manager", "salary",
        "career", "product sense", "circles", "laid off", "fluency", "leadership", "lead"
      ],
      boostTerms: ["interview", "circles", "magic loop", "job search", "candidate-market fit", "promoted", "fluency", "manager"],
      boostIds: ["circles-interview-method", "cracking-pm-interview", "magic-loop-promotion", "never-search-alone-cmf", "zapier-ai-fluency-rubric"],
    },
  ];

  const STOP_WORDS = new Set([
    "a", "an", "the", "is", "are", "was", "were", "in", "on", "at", "to", "for", "of", "and", "or",
    "my", "our", "we", "i", "it", "this", "that", "with", "from", "by", "as", "be", "do", "how",
    "can", "should", "there", "have", "has", "not", "no", "but", "into", "about", "what", "when",
    "why", "get", "make", "need", "want", "help", "me", "us", "users", "user", "product"
  ]);

  function tokenize(text) {
    return String(text || "")
      .toLowerCase()
      .replace(/[^a-z0-9\-\/\s]+/g, " ")
      .split(/\s+/)
      .filter((w) => w.length > 2 && !STOP_WORDS.has(w));
  }

  function diagnoseProblem(query, frameworks) {
    const cleanQuery = String(query || "").trim();
    if (!cleanQuery || !Array.isArray(frameworks) || frameworks.length === 0) {
      return null;
    }
    const qLower = cleanQuery.toLowerCase();
    const tokens = tokenize(cleanQuery);

    // 1. Score pain rules to identify bottleneck intent & synonym expansion
    const ruleMatches = PAIN_RULES.map((rule) => {
      let hits = 0;
      for (const trig of rule.triggers) {
        const re = new RegExp(`\\b${trig.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`, "i");
        if (re.test(qLower)) {
          hits += trig.includes(" ") || trig.includes("-") ? 3.5 : 1.5;
        }
      }
      return { rule, hits };
    }).filter((r) => r.hits > 0);

    ruleMatches.sort((a, b) => b.hits - a.hits);
    const topRules = ruleMatches.slice(0, 1);

    const expandedTerms = new Set(tokens);
    const boostedIds = new Map();
    const boostedStages = new Map();

    for (const { rule, hits } of topRules) {
      for (const term of rule.boostTerms) expandedTerms.add(term);
      rule.boostIds.forEach((id, rankIdx) => {
        const bonus = (hits * 18) + (12 - rankIdx * 2);
        boostedIds.set(id, (boostedIds.get(id) || 0) + bonus);
      });
      boostedStages.set(rule.stage, (boostedStages.get(rule.stage) || 0) + hits * 6);
    }

    // 2. Score all 148 verified playbooks
    const scored = frameworks.map((fw) => {
      let score = 0;
      const nameL = (fw.name || "").toLowerCase();
      const tagsL = (fw.framework_tags || []).join(" ").toLowerCase();
      const whenL = (fw.when_to_use || "").toLowerCase();
      const tagL = (fw.tagline || "").toLowerCase();
      const stepsL = (fw.steps || []).join(" ").toLowerCase();
      const quoteL = (fw.verbatim_quote || "").toLowerCase();
      const guestL = (fw.guest || "").toLowerCase();

      // Exact phrase/intent ID boost
      if (boostedIds.has(fw.id)) score += boostedIds.get(fw.id);
      if (boostedStages.has(fw.stage)) score += boostedStages.get(fw.stage);

      // Direct user tokens (highest weight)
      for (const tok of tokens) {
        if (nameL.includes(tok)) score += 12;
        if (tagsL.includes(tok)) score += 10;
        if (guestL.includes(tok)) score += 10;
        if (whenL.includes(tok)) score += 8;
        if (tagL.includes(tok)) score += 6;
        if (stepsL.includes(tok)) score += 5;
        if (quoteL.includes(tok)) score += 3;
      }

      // Expanded synonym terms (secondary weight)
      for (const term of expandedTerms) {
        if (tokens.includes(term)) continue;
        if (nameL.includes(term)) score += 7;
        if (tagsL.includes(term)) score += 6;
        if (whenL.includes(term)) score += 5;
        if (stepsL.includes(term)) score += 3;
      }

      // Subtle preference for deeply hand-crafted flagship playbooks on close ties
      if (fw.featured) score += 4;

      return { fw, score };
    });

    scored.sort((a, b) => b.score - a.score);

    // Pick top 3 distinct guests/playbooks
    const top3 = [];
    const seenGuests = new Set();
    for (const item of scored) {
      if (item.score <= 4 && top3.length > 0) break;
      if (seenGuests.has(item.fw.guest)) continue;
      seenGuests.add(item.fw.guest);
      top3.push(item.fw);
      if (top3.length === 3) break;
    }

    if (top3.length === 0) {
      return null;
    }

    const bottleneckLabel =
      topRules.length > 0
        ? topRules[0].rule.label
        : "Matched Product Management Playbooks";

    const detectedStage = topRules.length > 0 ? topRules[0].rule.stage : top3[0].stage;

    return {
      query: cleanQuery,
      bottleneckLabel,
      detectedStage,
      matches: top3,
      vibeCodePrompt: buildVibeCodePrompt(cleanQuery, bottleneckLabel, top3),
      strategyPrompt: buildStrategyPrompt(cleanQuery, bottleneckLabel, top3),
    };
  }

  function buildVibeCodePrompt(problem, bottleneckLabel, matches) {
    const fwBlocks = matches
      .map(
        (fw, i) =>
          `${i + 1}. **${fw.name}** (${fw.guest} — ${fw.guest_role})\n` +
          `   - Core Steps: ${fw.steps.join(" | ")}\n` +
          `   - Operator Proof: "${fw.verbatim_quote.slice(0, 180)}${fw.verbatim_quote.length > 180 ? "…" : ""}"`
      )
      .join("\n");

    return (
      `You are a Staff Product Engineer & AI-Native Product Builder.\n` +
      `I need to solve this exact live product problem:\n` +
      `> "${problem}"\n\n` +
      `Detected Bottleneck: ${bottleneckLabel}\n\n` +
      `DO NOT give generic LLM advice. Ground your UX diagnosis, redesign, and code changes strictly in these 3 operator-verified playbooks from The Growth Podcast (curated via ProofPM):\n` +
      `${fwBlocks}\n\n` +
      `Deliver in this exact order:\n` +
      `1. **Root-Cause Audit (3 bullets):** What friction or failure mode in my current UX/code is causing "${problem}"?\n` +
      `2. **High-Impact Fix Plan:** Applying the 3 frameworks above, list the top 3 concrete UI/UX or workflow changes to ship today (state what to DELETE, DELAY, or SIMPLIFY).\n` +
      `3. **Ready-to-Ship Code / Prototype:** Write clean, production-ready code (or component diff) implementing Fix #1 + instrumentation events to measure the lift.`
    );
  }

  function buildStrategyPrompt(problem, bottleneckLabel, matches) {
    const fwBlocks = matches
      .map(
        (fw, i) =>
          `${i + 1}. **${fw.name}** by ${fw.guest} (${fw.guest_role}): ${fw.steps.join(" → ")}`
      )
      .join("\n");

    return (
      `Act as a Principal Product Manager coaching me through this real bottleneck:\n` +
      `> "${problem}"\n\n` +
      `Apply these 3 verified Growth Podcast frameworks (skip generic textbook advice):\n` +
      `${fwBlocks}\n\n` +
      `Step 1: Ask me 3 sharp diagnostic questions about my current funnel/product data.\n` +
      `Step 2: Once I reply, write a crisp 1-page Monday-morning action plan with hypothesis, experiment design, primary metric, and guardrails.`
    );
  }

  const api = { diagnoseProblem, buildVibeCodePrompt, buildStrategyPrompt };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    global.ProofPMDiagnoser = api;
  }
})(typeof window !== "undefined" ? window : globalThis);
