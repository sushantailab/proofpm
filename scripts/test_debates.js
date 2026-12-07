#!/usr/bin/env node
const fs = require("fs");
const path = require("path");
const assert = require("assert");
const { matchDebate, buildDevilsAdvocatePrompt } = require("../debates.js");

const debates = JSON.parse(
  fs.readFileSync(path.join(__dirname, "..", "data", "debates.json"), "utf-8")
);

const REAL_CASES = [
  ["Should we write a detailed PRD first or skip the PRD and build an AI prototype?", "prd-vs-prototype"],
  ["Should we bundle our AI feature into a free plan or gate it behind usage-based paid credits?", "free-vs-value-gate"],
  ["Should we ship an 80% MVP fast next week or wait until craft and quality are high?", "ship-fast-vs-craft"],
  ["Should we run pre-launch user interviews or ship an A/B test first?", "discovery-vs-ab-test"],
  ["Should teachers onboard fully self-serve or require a guided onboarding demo call?", "plg-vs-sales-led"],
  ["Big schools keep asking for custom features — should we build them or say no?", "listen-users-vs-say-no"],
  ["Should PMs learn to code in Cursor or focus on UX taste and strategy?", "pm-builds-vs-pm-taste"],
  ["Should our early-stage startup adopt RICE prioritization frameworks or skip frameworks?", "frameworks-vs-first-principles"],
  ["Is freemium giving away too much value before paywall upgrades?", "free-vs-value-gate"],
  ["Should we cut scope to protect product quality and polish?", "ship-fast-vs-craft"]
];

const OFF_TOPIC_CASES = [
  "banana pancake recipe",
  "React vs Vue frontend framework choice",
  "weather in tokyo tomorrow",
  "best cricket bat under 5000",
  "how to fix a leaking kitchen tap"
];

let passed = 0;

for (const [query, expectedId] of REAL_CASES) {
  const res = matchDebate(query, debates);
  assert.strictEqual(res.matched, true, `Expected match for: "${query}"`);
  assert.strictEqual(
    res.debate.id,
    expectedId,
    `Expected "${expectedId}" for "${query}", got "${res.debate.id}"`
  );
  assert.ok(res.prompt.includes(res.debate.side_a.quote), "Prompt must include Side A verbatim quote");
  assert.ok(res.prompt.includes(res.debate.side_b.quote), "Prompt must include Side B verbatim quote");
  assert.ok(res.prompt.includes(query), "Prompt must include user dilemma");
  passed++;
}

for (const query of OFF_TOPIC_CASES) {
  const res = matchDebate(query, debates);
  assert.strictEqual(res.matched, false, `Expected NO match for off-topic query: "${query}", got "${res.debate?.id}" (score=${res.score})`);
  assert.ok(res.suggestions.length >= 3, "Off-topic fallback must offer suggested clashes");
  passed++;
}

// Verify standalone prompt generation for all 8 curated clashes
for (const d of debates) {
  const p = buildDevilsAdvocatePrompt(d, "");
  assert.ok(p.includes(d.side_a.guest), `Prompt missing ${d.side_a.guest}`);
  assert.ok(p.includes(d.side_b.guest), `Prompt missing ${d.side_b.guest}`);
  assert.ok(p.includes("guardrail metric"), "Prompt should ask for success & guardrail metric");
}

console.log(`PASSED ${passed}/${REAL_CASES.length + OFF_TOPIC_CASES.length} Debate Arena tests (+ all 8 prompt builders verified).`);
