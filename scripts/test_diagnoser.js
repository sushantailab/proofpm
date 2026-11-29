#!/usr/bin/env node
/**
 * ProofPM v2.1 Eval Suite (25 Scenarios: 21 Real Everyday PM Questions + 4 Nonsense Rejections)
 * Specifically tests off-preset phrasing (e.g., "Our teachers stop using the app after week 1")
 * AND strict no-match rejection (e.g., "banana pancake recipe").
 */

const fs = require("fs");
const path = require("path");
const { diagnoseProblem } = require("../diagnoser.js");

const frameworks = JSON.parse(
  fs.readFileSync(path.join(__dirname, "../data/frameworks.json"), "utf8")
);

const REAL_SCENARIOS = [
  { query: "There is a drop in users on the last two steps of my form fill-up", expectStage: "growth-plg" },
  { query: "Our teachers stop using the app after week 1", expectStage: "growth-plg" },
  { query: "New signups don't come back after their first session", expectStage: "growth-plg" },
  { query: "How should I price a new AI agent feature without losing margin?", expectStage: "pricing-monetization" },
  { query: "Users sign up for free but free-to-paid upgrade conversion is under 2%", expectStage: "pricing-monetization" },
  { query: "AI is shrinking our customer headcount and seat-based SaaS pricing is hurting", expectStage: "pricing-monetization" },
  { query: "My AI agent looks great in demo but hallucinates and fails in production", expectStage: "ai-building-evals" },
  { query: "Our LLM outputs are non-deterministic and we need a grading rubric", expectStage: "ai-building-evals" },
  { query: "Stakeholders send bloated 20-page AI-slop PRDs nobody reads", expectStage: "ai-building-evals" },
  { query: "How do I use Claude Code as a daily PM operating system?", expectStage: "ai-building-evals" },
  { query: "How do I connect our AI agent safely to Slack and email with MCP?", expectStage: "ai-building-evals" },
  { query: "My CEO keeps pushing an unvalidated feature idea onto our roadmap", expectStage: "strategy-positioning" },
  { query: "Execs pressure us to 'just add AI' without a clear user problem", expectStage: "strategy-positioning" },
  { query: "Leadership treats our product team like a feature factory", expectStage: "strategy-positioning" },
  { query: "Visitors land on our homepage and still don't understand what our B2B product does", expectStage: "strategy-positioning" },
  { query: "We built an MVP but don't know which go-to-market channel or ICP to target first", expectStage: "strategy-positioning" },
  { query: "We want to synthesize 30 customer interviews without hallucinating user needs", expectStage: "discovery-users" },
  { query: "Users ask for features they never use—how do we run better customer discovery?", expectStage: "discovery-users" },
  { query: "How do I prepare for a Big Tech product sense interview?", expectStage: "career-interviews" },
  { query: "I am working hard every quarter but keep getting passed over for PM promotion", expectStage: "career-interviews" },
  { query: "I'm sending 100 cold PM job applications and getting zero callbacks", expectStage: "career-interviews" },
];

const NONSENSE_SCENARIOS = [
  "banana pancake recipe",
  "weather in tokyo tomorrow",
  "best cricket bat under 5000",
  "how to boil soft eggs perfectly",
];

let passed = 0;
const total = REAL_SCENARIOS.length + NONSENSE_SCENARIOS.length;
console.log("=== PROOFPM v2.1 — 25-SCENARIO EVAL SUITE ===\n");

for (const sc of REAL_SCENARIOS) {
  const t0 = Date.now();
  const res = diagnoseProblem(sc.query, frameworks);
  const ms = Date.now() - t0;
  const ok =
    res &&
    !res.noMatch &&
    res.detectedStage === sc.expectStage &&
    res.matches.length >= 2 &&
    res.buildPrompt.includes(sc.query);
  if (ok) passed++;
  console.log(`${ok ? "PASS" : "FAIL"} [${ms}ms] "${sc.query}"`);
  console.log(`     -> ${res?.noMatch ? "NO_MATCH" : res?.bottleneckLabel} (${res?.detectedStage}) | #1: ${res?.matches?.[0]?.name} (${res?.matches?.[0]?.guest})`);
}

console.log("\n--- Nonsense / Off-Topic Rejection Checks ---");
for (const q of NONSENSE_SCENARIOS) {
  const res = diagnoseProblem(q, frameworks);
  const ok = res && res.noMatch === true && res.matches.length === 0;
  if (ok) passed++;
  console.log(`${ok ? "PASS" : "FAIL"} "${q}" -> noMatch=${res?.noMatch}`);
}

console.log(`\nRESULT: ${passed}/${total} scenarios passed.`);
if (passed !== total) process.exit(1);
