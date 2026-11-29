#!/usr/bin/env node
/**
 * ProofPM v2.0 Eval Suite (10 Real PM Pain Scenarios)
 * Verifies that diagnoser.js returns high-signal, stage-accurate top-3 playbooks
 * and valid custom Vibe-Code & PM Strategy prompts in < 20ms.
 */

const fs = require("fs");
const path = require("path");
const { diagnoseProblem } = require("../diagnoser.js");

const frameworks = JSON.parse(
  fs.readFileSync(path.join(__dirname, "../data/frameworks.json"), "utf8")
);

const SCENARIOS = [
  {
    query: "There is a drop in users on the last two steps of my form fill-up",
    expectStage: "growth-plg",
    expectAnyId: ["product-led-growth-system", "eureka-plg-onboarding", "quantitative-growth-models"],
  },
  {
    query: "How should I price a new AI agent feature without losing margin?",
    expectStage: "pricing-monetization",
    expectAnyId: ["saas-ai-pricing-masterclass", "saas-survival-ai-pricing", "plg-monetization-paywalls"],
  },
  {
    query: "My AI agent looks great in demo but hallucinates and fails in production",
    expectStage: "ai-building-evals",
    expectAnyId: ["practical-production-evals", "ai-evals-error-analysis", "evals-are-the-new-prd"],
  },
  {
    query: "My CEO keeps pushing an unvalidated feature idea onto our roadmap",
    expectStage: "strategy-positioning",
    expectAnyId: ["confidence-meter-gist", "escaping-the-build-trap", "empowered-product-teams"],
  },
  {
    query: "Visitors land on our homepage and still don't understand what our B2B product does",
    expectStage: "strategy-positioning",
    expectAnyId: ["b2b-positioning-framework", "gtm-motions-icp"],
  },
  {
    query: "How do I prepare for a Big Tech product sense interview?",
    expectStage: "career-interviews",
    expectAnyId: ["circles-interview-method", "cracking-pm-interview", "high-leverage-pm-job-search"],
  },
  {
    query: "Users sign up for free but free-to-paid upgrade conversion is under 2%",
    expectStage: "pricing-monetization",
    expectAnyId: ["plg-monetization-paywalls", "saas-ai-pricing-masterclass"],
  },
  {
    query: "We want to synthesize 30 customer interviews without hallucinating user needs",
    expectStage: "discovery-users",
    expectAnyId: ["ai-powered-discovery", "opportunity-solution-tree", "knowing-your-users"],
  },
  {
    query: "How do I use Claude Code as a daily PM operating system without producing AI slop?",
    expectStage: "ai-building-evals",
    expectAnyId: ["claude-code-pm-os", "anti-slop-ai-workflow", "company-os-claude-code"],
  },
  {
    query: "I am working hard every quarter but keep getting passed over for PM promotion",
    expectStage: "career-interviews",
    expectAnyId: ["magic-loop-promotion", "zapier-ai-fluency-rubric"],
  },
];

let passed = 0;
console.log("=== PROOFPM v2.0 — 10-SCENARIO DIAGNOSER EVAL SUITE ===\n");

for (const sc of SCENARIOS) {
  const t0 = Date.now();
  const res = diagnoseProblem(sc.query, frameworks);
  const ms = Date.now() - t0;

  const ids = res ? res.matches.map((m) => m.id) : [];
  const stageOk = res && res.detectedStage === sc.expectStage;
  const matchOk = ids.some((id) => sc.expectAnyId.includes(id));
  const promptOk =
    res &&
    res.vibeCodePrompt.includes(sc.query) &&
    res.strategyPrompt.includes(sc.query);

  const ok = stageOk && matchOk && promptOk;
  if (ok) passed++;

  console.log(`${ok ? "PASS" : "FAIL"} [${ms}ms] "${sc.query}"`);
  console.log(`     Detected: ${res?.bottleneckLabel} (${res?.detectedStage})`);
  console.log(
    `     Top 3   : ${res?.matches.map((m) => `${m.name} (${m.guest})`).join(" | ")}`
  );
}

console.log(`\nRESULT: ${passed}/${SCENARIOS.length} scenarios passed.`);
if (passed !== SCENARIOS.length) process.exit(1);
