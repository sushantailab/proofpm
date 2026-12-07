/**
 * ProofPM v2.3 — Debate Arena Matching & Devil's Advocate Prompt Engine
 * Zero API keys, zero backend, <10ms in-browser matching with strict off-topic rejection.
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.ProofPMDebates = factory();
  }
})(typeof self !== "undefined" ? self : this, function () {
  const STOPWORDS = new Set([
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "do", "does",
    "for", "from", "get", "have", "how", "i", "if", "in", "into", "is", "it",
    "just", "keep", "like", "make", "my", "no", "not", "of", "on", "or", "our",
    "out", "should", "so", "than", "that", "the", "their", "them", "they", "this",
    "to", "up", "us", "vs", "versus", "we", "what", "when", "which", "who", "why",
    "will", "with", "would", "you", "your", "team", "product", "feature", "company",
    "users", "user", "app", "new", "first", "more", "most", "really", "very", "want"
  ]);

  const DEBATE_RULES = {
    "prd-vs-prototype": {
      phrases: [
        ["write a prd", 18], ["skip the prd", 20], ["prds vs", 20], ["prd vs", 20],
        ["ai prototype", 16], ["clickable prototype", 16], ["prototype first", 18],
        ["shiny object", 16], ["evals are the new prd", 20], ["spec vs", 18],
        ["written spec", 14], ["detailed prd", 16], ["long prd", 14]
      ],
      words: {
        prd: 14, prds: 14, spec: 11, specs: 11, specification: 11,
        prototype: 10, prototyping: 10, eval: 10, evals: 10, requirements: 8
      }
    },
    "free-vs-value-gate": {
      phrases: [
        ["free plan", 18], ["free tier", 18], ["free vs paid", 22], ["paid tier", 16],
        ["usage based", 18], ["usage-based", 18], ["outcome based", 18], ["outcome-based", 18],
        ["value metric", 18], ["free to pay", 18], ["free-to-pay", 18], ["per seat", 16],
        ["seat based", 16], ["credit card", 14], ["ai pricing", 18], ["price ai", 16],
        ["paid add-on", 16], ["paid credits", 16], ["lose margin", 14], ["protect margin", 14]
      ],
      words: {
        pricing: 14, price: 12, monetize: 13, monetization: 13, freemium: 14,
        paywall: 14, credits: 12, margin: 11, margins: 11, gate: 9, gated: 11,
        gating: 11, free: 7, paid: 7, usage: 9, bundle: 8, bundled: 8, upgrade: 9, tier: 8, tiers: 8
      }
    },
    "ship-fast-vs-craft": {
      phrases: [
        ["ship fast", 20], ["move fast", 16], ["high craft", 20], ["cut scope", 18],
        ["quality bar", 18], ["design led", 16], ["design-led", 16], ["first impression", 14],
        ["80% mvp", 20], ["lean mvp", 18], ["launch fast", 16], ["ship an mvp", 18],
        ["hold launch", 16], ["wait until quality", 18], ["broken ai", 12]
      ],
      words: {
        mvp: 14, craft: 15, polish: 14, polished: 13, quality: 11, delight: 12,
        speed: 9, velocity: 10, scope: 8, rough: 9, ugly: 10, perfection: 11, launch: 6
      }
    },
    "discovery-vs-ab-test": {
      phrases: [
        ["a/b test", 20], ["ab test", 20], ["a/b testing", 20], ["user interview", 18],
        ["user interviews", 18], ["customer interview", 18], ["customer interviews", 18],
        ["pre-launch", 16], ["pre launch", 16], ["user testing", 18], ["continuous discovery", 20],
        ["talk to users", 14], ["talk to customers", 14], ["ship an experiment", 16]
      ],
      words: {
        discovery: 13, interviews: 13, interview: 12, interviewing: 12,
        experiment: 12, experiments: 12, qualitative: 13, quantitative: 13,
        validate: 9, validation: 9, research: 8, metrics: 6, data: 5
      }
    },
    "plg-vs-sales-led": {
      phrases: [
        ["self serve", 20], ["self-serve", 20], ["sales led", 20], ["sales-led", 20],
        ["product led", 18], ["product-led", 18], ["guided onboarding", 20], ["guided demo", 18],
        ["onboarding call", 18], ["white glove", 16], ["white-glove", 16], ["enterprise sales", 18],
        ["high touch", 16], ["high-touch", 16], ["complex sale", 16], ["simple sale", 16]
      ],
      words: {
        plg: 15, onboarding: 12, demo: 11, sales: 11, procurement: 14,
        enterprise: 10, guided: 10, concierge: 12, gtm: 10, signup: 7, teachers: 6, schools: 6
      }
    },
    "listen-users-vs-say-no": {
      phrases: [
        ["feature request", 20], ["feature requests", 20], ["customer request", 20],
        ["customer requests", 20], ["say no", 18], ["saying no", 18], ["feature factory", 20],
        ["listen to customers", 18], ["listen to users", 16], ["custom feature", 18],
        ["custom features", 18], ["protect vision", 16], ["product simplicity", 14], ["loud customer", 16]
      ],
      words: {
        requests: 12, request: 10, bloat: 14, bloated: 13, simplicity: 10,
        custom: 9, vision: 9, opinionated: 11, roadmap: 6, customers: 5, listen: 8, listening: 8
      }
    },
    "pm-builds-vs-pm-taste": {
      phrases: [
        ["pms code", 22], ["pm code", 20], ["learn to code", 22], ["should pms code", 24],
        ["vibe code", 16], ["vibe coding", 16], ["claude code", 16], ["product engineer", 18],
        ["hands on", 14], ["hands-on", 14], ["technical pm", 18], ["non-technical pm", 18],
        ["product taste", 18], ["ux taste", 18], ["future of pm", 16], ["pm is dead", 16]
      ],
      words: {
        code: 13, coding: 14, cursor: 14, taste: 14, technical: 11,
        thoughtfulness: 13, engineer: 7, engineers: 6, builder: 9, strategy: 7, ux: 8, career: 7
      }
    },
    "frameworks-vs-first-principles": {
      phrases: [
        ["stop using frameworks", 22], ["use frameworks", 20], ["skip frameworks", 20],
        ["ditch frameworks", 20], ["cost of delay", 20], ["prioritization framework", 22],
        ["first principles", 18], ["product theater", 18], ["blindly follow", 16],
        ["adopt rice", 18], ["rice score", 16], ["rice scoring", 16],
        ["pm framework", 20], ["pm frameworks", 20], ["product framework", 20]
      ],
      words: {
        framework: 11, frameworks: 12, rice: 14, jtbd: 12, okr: 12, okrs: 12,
        prioritize: 12, prioritization: 13, process: 9, methodology: 12, agile: 11, scrum: 11, alignment: 8
      }
    }
  };

  // Pure software-stack comparisons (e.g., "React vs Vue frontend framework") should not falsely match PM debates
  const TECH_STACK_RE = /\b(react|vue|angular|svelte|nextjs|next\.js|django|rails|laravel|postgres|postgresql|mysql|mongodb|kubernetes|docker|aws|gcp|azure|rust|golang|flutter|tailwind|frontend|backend|webpack|vite|graphql|rest api)\b/i;
  const EXPLICIT_PM_SIGNAL_RE = /\b(pm|pms|product manager|prd|prds|pricing|freemium|paywall|plg|onboarding|sales-led|self-serve|mvp|discovery|interview|a\/b test|feature request|customer|rice|jtbd|okr|prioritiz|roadmap|eval|evals|prototype)\b/i;

  const MIN_DEBATE_SCORE = 13;

  function escapeRegex(str) {
    return str.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function hasPhrase(text, phrase) {
    const re = new RegExp(`(?:^|[^a-z0-9])${escapeRegex(phrase)}(?:$|[^a-z0-9])`, "i");
    return re.test(text);
  }

  function tokenize(text) {
    return (text.toLowerCase().match(/[a-z0-9][a-z0-9/-]*/g) || []).filter(
      (t) => t.length >= 2 && !STOPWORDS.has(t) && !/^\d+$/.test(t)
    );
  }

  function scoreDebate(query, debate) {
    const qLower = query.toLowerCase();
    const tokens = tokenize(query);
    const tokenSet = new Set(tokens);
    const rules = DEBATE_RULES[debate.id];
    let score = 0;
    const hits = [];

    if (rules) {
      for (const [phrase, weight] of rules.phrases) {
        if (hasPhrase(qLower, phrase)) {
          score += weight;
          hits.push(phrase);
        }
      }
      for (const [word, weight] of Object.entries(rules.words)) {
        if (tokenSet.has(word)) {
          score += weight;
          hits.push(word);
        }
      }
    }

    // Small bonus for matching debate keywords / guest names directly
    for (const kw of debate.keywords || []) {
      const kwLow = kw.toLowerCase();
      if (kwLow.includes(" ")) {
        if (hasPhrase(qLower, kwLow)) score += 6;
      } else if (tokenSet.has(kwLow) && !(rules && rules.words[kwLow])) {
        score += 5;
      }
    }

    // Direct guest name match
    const guests = [debate.side_a.guest, debate.side_b.guest];
    for (const g of guests) {
      if (hasPhrase(qLower, g.toLowerCase())) {
        score += 18;
        hits.push(g);
      }
    }

    return { score, hits: [...new Set(hits)] };
  }

  function matchDebate(rawInput, debates) {
    const query = String(rawInput || "").trim();
    if (!query || !Array.isArray(debates) || debates.length === 0) {
      return { matched: false, query, debate: null, runnerUp: null, suggestions: (debates || []).slice(0, 4) };
    }

    if (TECH_STACK_RE.test(query) && !EXPLICIT_PM_SIGNAL_RE.test(query)) {
      return {
        matched: false,
        query,
        debate: null,
        runnerUp: null,
        suggestions: debates.slice(0, 4)
      };
    }

    const scored = debates
      .map((debate) => {
        const res = scoreDebate(query, debate);
        return { debate, score: res.score, hits: res.hits };
      })
      .sort((a, b) => b.score - a.score);

    const best = scored[0];
    if (!best || best.score < MIN_DEBATE_SCORE) {
      return {
        matched: false,
        query,
        debate: null,
        runnerUp: null,
        suggestions: debates.slice(0, 4)
      };
    }

    const runnerUp = scored[1] && scored[1].score >= MIN_DEBATE_SCORE ? scored[1].debate : null;
    return {
      matched: true,
      query,
      debate: best.debate,
      score: best.score,
      matchedTerms: best.hits.slice(0, 4),
      runnerUp,
      prompt: buildDevilsAdvocatePrompt(best.debate, query)
    };
  }

  function buildDevilsAdvocatePrompt(debate, userDilemma) {
    const dilemma = (userDilemma && userDilemma.trim()) || debate.dilemma_prompt;
    const a = debate.side_a;
    const b = debate.side_b;

    return [
      `Act as a Principal Product Manager and neutral Devil's Advocate.`,
      ``,
      `## MY PRODUCT TRADE-OFF`,
      `"${dilemma}"`,
      ``,
      `## OPPOSING OPERATOR PROOF (from The Growth Podcast transcripts)`,
      ``,
      `### Side A — ${a.label} (${a.guest}, clip at ${a.timestamp})`,
      `Verbatim quote: "${a.quote}"`,
      `Side A usually wins when:`,
      ...a.when_it_wins.map((w) => `- ${w}`),
      ``,
      `### Side B — ${b.label} (${b.guest}, clip at ${b.timestamp})`,
      `Verbatim quote: "${b.quote}"`,
      `Side B usually wins when:`,
      ...b.when_it_wins.map((w) => `- ${w}`),
      ``,
      `## WHAT I NEED FROM YOU`,
      `1. **Clarify Context First:** Ask me 3 sharp questions about my product stage, team size, target users, and downside risk before locking a recommendation.`,
      `2. **Steelman Both Sides:** Argue the strongest case for Side A and the strongest case for Side B applied specifically to my dilemma—no generic platitudes.`,
      `3. **Expose Blind Spots:** Identify the #1 failure mode if I pick Side A prematurely and the #1 failure mode if I pick Side B prematurely.`,
      `4. **Decision + 1-Week Test:** Recommend which side to lean toward (or a hybrid) and give me 1 concrete, low-risk experiment + success and guardrail metric to validate the choice this week.`
    ].join("\n");
  }

  return {
    MIN_DEBATE_SCORE,
    matchDebate,
    buildDevilsAdvocatePrompt
  };
});
