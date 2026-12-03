/**
 * ProofPM v2.1 — Zero-Cost Client-Side PM Problem Diagnoser & Prompt Engine
 * Strict relevance gating (clean "No strong match" on nonsense queries),
 * rich everyday PM symptom matching (retention, onboarding, pricing, evals, discovery, career),
 * and consistent Build Prompt + Strategy Prompt assembly (< 10ms, zero API key).
 */

(function (global) {
  const PAIN_RULES = [
    {
      label: "Onboarding & Form Drop-Off Friction",
      stage: "growth-plg",
      triggers: [
        "form", "fill up", "fill-up", "signup", "sign up", "sign-up", "onboard", "onboarding",
        "last steps", "last two steps", "last 2 steps", "drop off", "drop-off", "dropoff", "abandon",
        "activation", "first time", "first-time", "friction", "wizard", "checkout", "registration", "setup"
      ],
      boostTerms: ["onboarding", "straight-line", "eureka", "bowling alley", "activation", "friction", "funnel", "drop-off", "plg", "simplification"],
      boostIds: ["eureka-plg-onboarding", "product-led-growth-system", "quantitative-growth-models", "b2b-plg-simplification"],
    },
    {
      label: "Week-1 Retention, Churn & Habit Loops",
      stage: "growth-plg",
      triggers: [
        "stop using", "stopped using", "after week 1", "after week one", "week 1", "week one",
        "don't come back", "do not come back", "not coming back", "never return", "churn", "churning",
        "retention", "retain", "returning", "coming back", "low engagement", "sticky", "habit",
        "viral", "referral", "growth", "acquisition", "cac", "funnel", "a/b test", "experiment", "metrics"
      ],
      boostTerms: ["onboarding", "activation", "retention", "delight", "first-time", "churn", "funnel", "plg"],
      boostIds: ["product-led-growth-system", "eureka-plg-onboarding", "product-delight-model", "b2b-plg-simplification", "reforge-growth-loops"],
    },
    {
      label: "AI Evals, Hallucinations & Production Reliability",
      stage: "ai-building-evals",
      triggers: [
        "hallucinat", "eval", "evals", "production", "in prod", "fails in prod", "demo works", "unreliable",
        "agent fails", "llm", "accuracy", "prompt fails", "traces", "error", "rubric", "quality", "guardrail",
        "non-deterministic", "benchmark", "model output"
      ],
      boostTerms: ["eval", "error analysis", "production", "traces", "observability", "rubric", "context engineering"],
      boostIds: ["practical-production-evals", "ai-evals-error-analysis", "evals-are-the-new-prd", "evals-in-claude-code", "frontier-lab-quality-evals"],
    },
    {
      label: "AI Prototyping, Anti-Slop Specs & Vibe-Coding Workflows",
      stage: "ai-building-evals",
      triggers: [
        "vibe code", "vibe-code", "prototype", "prototyping", "claude code", "cursor", "lovable", "bolt",
        "mcp", "context", "agent", "workflow", "automate", "company os", "pm os", "codex",
        "ai-slop", "ai slop", "bloated", "prd", "prds", "spec", "specs"
      ],
      boostTerms: ["anti-slop", "slop", "prd", "claude code", "prototyp", "mcp", "context engineering", "operating system"],
      boostIds: ["anti-slop-ai-workflow", "evals-are-the-new-prd", "advanced-ai-prototyping", "claude-code-pm-os", "context-engineering"],
    },
    {
      label: "Pricing, Packaging & AI Monetization",
      stage: "pricing-monetization",
      triggers: [
        "price", "pricing", "reprice", "charge", "monetiz", "paywall", "free to paid", "free-to-paid",
        "upgrade", "conversion", "tier", "tiers", "package", "packaging", "seat", "seats",
        "usage", "credit", "credits", "margin", "revenue", "willingness to pay", "saas pricing"
      ],
      boostTerms: ["pricing", "value metric", "paywall", "monetiz", "packaging", "upgrade", "subscription", "saas"],
      boostIds: ["saas-ai-pricing-masterclass", "plg-monetization-paywalls", "saas-survival-ai-pricing", "rapid-saas-monetization"],
    },
    {
      label: "Stakeholder Pushback, 'Just Add AI' & Strategy Alignment",
      stage: "strategy-positioning",
      triggers: [
        "stakeholder", "ceo", "hippo", "exec", "execs", "executive", "unvalidated", "just add ai",
        "feature factory", "roadmap", "prioritiz", "rice", "ice", "strategy", "say no", "saying no",
        "trade-off", "tradeoff", "alignment", "build trap", "leadership", "pushback", "backlog"
      ],
      boostTerms: ["confidence meter", "build trap", "strategy stack", "playing to win", "empowered", "evidence", "outcome", "gist"],
      boostIds: ["confidence-meter-gist", "escaping-the-build-trap", "empowered-product-teams", "product-strategy-stack", "playing-to-win-strategy"],
    },
    {
      label: "Positioning, Homepage Messaging & Go-to-Market",
      stage: "strategy-positioning",
      triggers: [
        "position", "positioning", "homepage", "landing page", "messaging", "copy", "gtm", "go-to-market",
        "launch", "icp", "early adopter", "pmf", "product-market fit", "differentiator", "value prop", "competitor"
      ],
      boostTerms: ["positioning", "homepage", "gtm", "go-to-market", "early adopter", "icp", "product-market fit", "value proposition"],
      boostIds: ["b2b-positioning-framework", "gtm-motions-icp", "lean-product-playbook", "playing-to-win-strategy"],
    },
    {
      label: "User Discovery, Interviews & Customer Research",
      stage: "discovery-users",
      triggers: [
        "discover", "discovery", "user interview", "customer interview", "research", "empathy", "pain point",
        "assumption", "delight", "design", "ux", "feedback", "tickets", "synthesis", "talk to users", "customer call"
      ],
      boostTerms: ["opportunity solution tree", "discovery", "user", "interview", "research", "delight", "design-led", "assumption"],
      boostIds: ["opportunity-solution-tree", "ai-powered-discovery", "continuous-product-discovery", "knowing-your-users", "product-delight-model"],
    },
    {
      label: "PM Interviews, Job Search, Promotion & Leadership",
      stage: "career-interviews",
      triggers: [
        "interview", "job search", "job", "resume", "hiring", "offer", "promot", "promotion", "manager",
        "salary", "career", "product sense", "circles", "laid off", "fluency", "lead", "coaching", "negotiate"
      ],
      boostTerms: ["interview", "circles", "magic loop", "job search", "candidate-market fit", "promoted", "fluency", "manager"],
      boostIds: ["circles-interview-method", "cracking-pm-interview", "magic-loop-promotion", "never-search-alone-cmf", "zapier-ai-fluency-rubric"],
    },
  ];

  const SUGGESTED_TOPICS = [
    { label: "Signup drop-off", query: "Users drop off on the last 2 steps of our signup form" },
    { label: "Week-1 retention", query: "Users stop using our app after week 1" },
    { label: "Pricing an AI feature", query: "How should I price a new AI feature without losing margin?" },
    { label: "AI fails in prod", query: "Our AI agent looks great in demo but hallucinates and fails in production" },
    { label: "\"Just add AI\" requests", query: "Execs pressure us to 'just add AI' without a clear user problem" },
  ];

  const STOP_WORDS = new Set([
    "a", "an", "the", "is", "are", "was", "were", "in", "on", "at", "to", "for", "of", "and", "or",
    "my", "our", "we", "i", "it", "this", "that", "with", "from", "by", "as", "be", "do", "how",
    "can", "should", "there", "have", "has", "not", "no", "but", "into", "about", "what", "when",
    "why", "get", "make", "need", "want", "help", "me", "us", "users", "user", "product", "app",
    "after", "best", "good", "very", "more", "most", "some", "their", "they", "them", "keep", "keeps",
    "under", "over", "above", "below", "between", "perfectly", "tomorrow", "today"
  ]);

  const MIN_MATCH_SCORE = 18;

  function tokenize(text) {
    return String(text || "")
      .toLowerCase()
      .replace(/[^a-z0-9\-\/\s]+/g, " ")
      .split(/\s+/)
      .filter((w) => w.length > 2 && !/^\d+$/.test(w) && !STOP_WORDS.has(w));
  }

  function diagnoseProblem(query, frameworks) {
    const cleanQuery = String(query || "").trim();
    if (!cleanQuery || !Array.isArray(frameworks) || frameworks.length === 0) {
      return null;
    }
    const qLower = cleanQuery.toLowerCase();
    const tokens = tokenize(cleanQuery);

    // 1. Score pain rules with strict word-boundary matching
    const ruleMatches = PAIN_RULES.map((rule) => {
      let hits = 0;
      for (const trig of rule.triggers) {
        const re = new RegExp(`\\b${trig.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`, "i");
        if (re.test(qLower)) {
          hits += trig.includes(" ") || trig.includes("-") ? 4 : 2;
        }
      }
      return { rule, hits };
    }).filter((r) => r.hits > 0);

    ruleMatches.sort((a, b) => b.hits - a.hits);
    const topRule = ruleMatches.length > 0 ? ruleMatches[0] : null;

    const expandedTerms = new Set(tokens);
    const boostedIds = new Map();
    const boostedStages = new Map();

    if (topRule) {
      for (const term of topRule.rule.boostTerms) expandedTerms.add(term);
      topRule.rule.boostIds.forEach((id, rankIdx) => {
        const bonus = (topRule.hits * 16) + (14 - rankIdx * 2);
        boostedIds.set(id, (boostedIds.get(id) || 0) + bonus);
      });
      boostedStages.set(topRule.rule.stage, topRule.hits * 6);
    }

    // 2. Score all 148 verified playbooks (NO unconditional featured bonus when relevance is 0!)
    const scored = frameworks.map((fw) => {
      let directScore = 0;
      const nameL = (fw.name || "").toLowerCase();
      const tagsL = (fw.framework_tags || []).join(" ").toLowerCase();
      const whenL = (fw.when_to_use || "").toLowerCase();
      const tagL = (fw.tagline || "").toLowerCase();
      const stepsL = (fw.steps || []).join(" ").toLowerCase();
      const quoteL = (fw.verbatim_quote || "").toLowerCase();
      const guestL = (fw.guest || "").toLowerCase();

      if (boostedIds.has(fw.id)) directScore += boostedIds.get(fw.id);
      if (boostedStages.has(fw.stage)) directScore += boostedStages.get(fw.stage);

      for (const tok of tokens) {
        const tokRe = new RegExp(`\\b${tok.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`, "i");
        if (tokRe.test(nameL)) directScore += 14;
        if (tokRe.test(tagsL)) directScore += 12;
        if (tokRe.test(guestL)) directScore += 14;
        if (tokRe.test(whenL)) directScore += 9;
        if (tokRe.test(tagL)) directScore += 7;
        if (tokRe.test(stepsL)) directScore += 5;
        if (tokRe.test(quoteL)) directScore += 2;
      }

      for (const term of expandedTerms) {
        if (tokens.includes(term)) continue;
        if (nameL.includes(term)) directScore += 7;
        if (tagsL.includes(term)) directScore += 6;
        if (whenL.includes(term)) directScore += 5;
        if (stepsL.includes(term)) directScore += 3;
      }

      // Only apply subtle flagship tie-breaker when item already has genuine signal
      const finalScore = directScore >= MIN_MATCH_SCORE && fw.featured ? directScore + 4 : directScore;
      return { fw, score: finalScore };
    });

    scored.sort((a, b) => b.score - a.score);

    // 3. Strict relevance gate — return honest "No strong match" for nonsense/unrelated queries
    if (!scored[0] || scored[0].score < MIN_MATCH_SCORE) {
      return {
        noMatch: true,
        query: cleanQuery,
        matches: [],
        suggestedTopics: SUGGESTED_TOPICS,
      };
    }

    const top3 = [];
    const seenGuests = new Set();
    for (const item of scored) {
      if (item.score < MIN_MATCH_SCORE) break;
      if (seenGuests.has(item.fw.guest)) continue;
      seenGuests.add(item.fw.guest);
      top3.push(item.fw);
      if (top3.length === 3) break;
    }

    const bottleneckLabel = topRule
      ? topRule.rule.label
      : "Matched Product Management Playbooks";
    const detectedStage = topRule ? topRule.rule.stage : top3[0].stage;

    return {
      noMatch: false,
      query: cleanQuery,
      bottleneckLabel,
      detectedStage,
      matches: top3,
      buildPrompt: buildBuildPrompt(cleanQuery, bottleneckLabel, top3),
      strategyPrompt: buildStrategyPrompt(cleanQuery, bottleneckLabel, top3),
    };
  }

  function buildBuildPrompt(problem, bottleneckLabel, matches) {
    const fwBlocks = matches
      .map((fw, i) => {
        const stepsLabel = fw.steps_source === "general" ? "General Stage Checklist" : "Episode Action Steps";
        return (
          `${i + 1}. **${fw.name}** (${fw.guest} — ${fw.guest_role})\n` +
          `   - ${stepsLabel}: ${fw.steps.join(" | ")}\n` +
          `   - Transcript Quote: "${fw.verbatim_quote.slice(0, 180)}${fw.verbatim_quote.length > 180 ? "…" : ""}"`
        );
      })
      .join("\n");

    return (
      `You are a Staff Product Engineer & AI-Native Product Builder.\n` +
      `I need to solve this exact live product problem:\n` +
      `> "${problem}"\n\n` +
      `Detected Area: ${bottleneckLabel}\n\n` +
      `Skip generic LLM advice. Ground your UX diagnosis, redesign, and code changes in these playbooks sourced from The Growth Podcast (via ProofPM):\n` +
      `${fwBlocks}\n\n` +
      `Deliver in this exact order:\n` +
      `1. **Root-Cause Audit (3 bullets):** What friction or failure mode in my current UX/code is causing "${problem}"?\n` +
      `2. **High-Impact Fix Plan:** Applying the frameworks above, list the top 3 concrete UI/UX or workflow changes to ship today (state what to DELETE, DELAY, or SIMPLIFY).\n` +
      `3. **Ready-to-Ship Code / Prototype:** Write clean, production-ready code (or component diff) implementing Fix #1 + instrumentation events to measure the lift.`
    );
  }

  function buildStrategyPrompt(problem, bottleneckLabel, matches) {
    const fwBlocks = matches
      .map((fw, i) => {
        const kind = fw.steps_source === "general" ? "general stage checklist" : "episode action steps";
        return `${i + 1}. **${fw.name}** (${fw.guest}, ${kind}): ${fw.steps.join(" → ")}`;
      })
      .join("\n");

    return (
      `Act as a Principal Product Manager coaching me through this real bottleneck:\n` +
      `> "${problem}"\n\n` +
      `Apply these Growth Podcast playbooks (skip generic textbook advice):\n` +
      `${fwBlocks}\n\n` +
      `Step 1: Ask me 3 sharp diagnostic questions about my current funnel/product data.\n` +
      `Step 2: Once I reply, write a crisp 1-page Monday-morning action plan with hypothesis, experiment design, primary metric, and guardrails.`
    );
  }

  const api = { diagnoseProblem, buildBuildPrompt, buildStrategyPrompt, SUGGESTED_TOPICS };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    global.ProofPMDiagnoser = api;
  }
})(typeof window !== "undefined" ? window : globalThis);
