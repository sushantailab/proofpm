#!/usr/bin/env python3
"""
Step 3 Data Miner: Sponsor-Cleaned Transcript Passage Extractor
Reads growth-podcast-transcripts/ and extracts clean, verbatim guest passages
with exact timestamps for our 55 curated PM frameworks.
"""

import json
import os
import re
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parents[2] / "growth-podcast-transcripts"
OUT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "mined_candidates.json"

# Target 55 curated episodes: (id, stage, audience, file_substring, search_keywords)
TARGETS = [
    # 1. Discovery & Users (8)
    ("opportunity-solution-tree", "discovery-users", "both", "2025-08-12-teresa-torres-podcast", ["opportunity solution tree", "continuous discovery", "interview snapshot", "assumption"]),
    ("continuous-product-discovery", "discovery-users", "new-to-pm", "2024-11-21-how-to-do-product-discovery-right", ["discovery", "assumption", "experiment", "opportunity"]),
    ("knowing-your-users", "discovery-users", "new-to-pm", "2024-10-19-know-your-users", ["user", "customer", "research", "insight", "interview"]),
    ("design-led-product-building", "discovery-users", "both", "2024-11-27-what-it-means-to-be-design-led-with", ["design-led", "craft", "customer", "research", "dovetail"]),
    ("ai-product-discovery-course", "discovery-users", "building-with-ai", "2025-07-08-tanguy-crusson", ["discovery", "prototype", "idea", "priorit", "insight"]),
    ("ai-powered-discovery", "discovery-users", "building-with-ai", "2026-02-13-caitlin-sullivan-podcast", ["discovery", "research", "synthesis", "customer", "interview"]),
    ("ai-customer-research-agent", "discovery-users", "building-with-ai", "2026-11-13-ai-customer-research", ["research", "agent", "interview", "customer", "claude"]),
    ("product-delight-model", "discovery-users", "both", "2025-11-09-nesrine-changuel-podcast", ["delight", "deep delight", "surface delight", "motivator", "emotion"]),

    # 2. Strategy & Positioning (10)
    ("playing-to-win-strategy", "strategy-positioning", "new-to-pm", "2025-05-19-roger-martin", ["where to play", "how to win", "winning aspiration", "strategy", "choice"]),
    ("product-strategy-stack", "strategy-positioning", "new-to-pm", "2024-09-06-master-product-strategy", ["strategy stack", "mission", "company strategy", "product strategy", "roadmap"]),
    ("escaping-the-build-trap", "strategy-positioning", "new-to-pm", "2024-12-03-mastering-product-strategy-with-melissa", ["build trap", "product kata", "outcome", "output", "strategy"]),
    ("b2b-positioning-framework", "strategy-positioning", "both", "2024-08-19-ultimate-guide-positioning", ["positioning", "homepage", "differentiator", "value", "category"]),
    ("confidence-meter-gist", "strategy-positioning", "new-to-pm", "2024-10-01-make-more-of-your-product-launches", ["confidence meter", "evidence", "gist", "bet", "idea"]),
    ("google-product-strategy", "strategy-positioning", "new-to-pm", "2024-08-23-how-to-develop-your-product-strategy", ["strategy", "diagnosis", "guiding policy", "coherent", "vision"]),
    ("empowered-product-teams", "strategy-positioning", "new-to-pm", "2025-02-21-the-marty-cagan-episode", ["empowered", "feature team", "product model", "outcome", "discovery"]),
    ("lean-product-playbook", "strategy-positioning", "both", "2025-06-20-dan-olsen", ["product-market fit", "pyramid", "underserved", "value proposition", "mvp"]),
    ("gtm-motions-icp", "strategy-positioning", "both", "2024-09-16-mastering-go-to-market-strategy", ["go-to-market", "gtm", "early adopter", "icp", "motion"]),
    ("ai-era-product-strategy", "strategy-positioning", "building-with-ai", "2026-10-14-how-the-best-pms-think-about-product-strategy", ["strategy", "evidence", "decision", "ai", "trade-off"]),

    # 3. AI Building & Evals (14)
    ("ai-evals-error-analysis", "ai-building-evals", "building-with-ai", "2025-07-11-hamel-shreya", ["error analysis", "open coding", "axial", "eval", "traces"]),
    ("evals-are-the-new-prd", "ai-building-evals", "building-with-ai", "2026-03-20-ankur-goyal-podcast", ["eval", "prd", "dataset", "scorer", "production"]),
    ("practical-production-evals", "ai-building-evals", "building-with-ai", "2026-11-24-practical-ai-evals", ["eval", "production", "metric", "agent", "rubric"]),
    ("evals-in-claude-code", "ai-building-evals", "building-with-ai", "2026-05-22-aparna-dhinakaran-podcast", ["eval", "trace", "claude code", "observability", "llm"]),
    ("frontier-lab-quality-evals", "ai-building-evals", "building-with-ai", "2026-07-28-how-to-build-your-first-eval", ["eval", "rubric", "benchmark", "grader", "golden"]),
    ("ai-pm-loop-prototype-eval", "ai-building-evals", "building-with-ai", "2025-06-15-aman-khan-podcast", ["prototyp", "observability", "eval", "prompt", "loop"]),
    ("mcp-for-product-managers", "ai-building-evals", "building-with-ai", "2025-04-01-ai-draft-email-mcp", ["mcp", "model context protocol", "tool", "server", "agent"]),
    ("context-engineering", "ai-building-evals", "building-with-ai", "2025-11-21-xiankun-wu", ["context engineering", "context", "prompt", "memory", "agent"]),
    ("advanced-ai-prototyping", "ai-building-evals", "building-with-ai", "2026-01-26-sachin-rekhi-podcast", ["prototyp", "prd", "vibe", "lovable", "cursor"]),
    ("wix-ai-prototyping", "ai-building-evals", "building-with-ai", "2026-02-27-nadav-abrahami-podcast", ["prototyp", "design", "iterate", "code", "user"]),
    ("claude-code-pm-os", "ai-building-evals", "building-with-ai", "2026-03-30-carl-vellotti-3", ["operating system", "claude code", "claude.md", "workflow", "context"]),
    ("company-os-claude-code", "ai-building-evals", "building-with-ai", "2026-06-24-company-os-jz", ["company os", "claude code", "context", "team", "workflow"]),
    ("anti-slop-ai-workflow", "ai-building-evals", "building-with-ai", "2026-06-09-claude-vp", ["slop", "taste", "context", "claude", "quality"]),
    ("claude-code-product-loops", "ai-building-evals", "building-with-ai", "2026-09-04-how-to-build-product-loops-in-claude-code", ["product loop", "loop", "claude code", "feedback", "ship"]),

    # 4. Growth & PLG (9)
    ("reforge-growth-loops", "growth-plg", "both", "2025-02-25-reforge-growth-crash-course", ["growth loop", "four fits", "retention", "funnel", "channel"]),
    ("product-led-growth-system", "growth-plg", "new-to-pm", "2024-10-08-everything-you-need-to-know-about-bae", ["bowling alley", "product-led", "freemium", "time to value", "onboarding"]),
    ("eureka-plg-onboarding", "growth-plg", "new-to-pm", "2024-12-14-onboarding-done-right-a-masterclass", ["eureka", "onboarding", "aha moment", "first strike", "activation"]),
    ("quantitative-growth-models", "growth-plg", "both", "2024-10-15-how-to-crush-your-growth-role-with", ["growth model", "activation", "funnel", "experiment", "metric"]),
    ("meta-product-growth-system", "growth-plg", "both", "2024-08-29-how-meta-does-product-growth-with", ["understand", "identify", "execute", "growth", "experiment"]),
    ("plg-iceberg-8-layers", "growth-plg", "new-to-pm", "2024-09-20-plg-masterclass-in-2024", ["iceberg", "layer", "activation", "retention", "plg"]),
    ("b2b-plg-simplification", "growth-plg", "both", "2024-12-18-how-to-drive-growth-in-b2b-products", ["b2b", "plg", "simplif", "retention", "developer"]),
    ("airbnb-growth-localization", "growth-plg", "new-to-pm", "2025-01-04-how-airbnb-went-from-0-to-85b-valuation", ["airbnb", "localization", "growth", "experiment", "referral"]),
    ("ai-experimentation-ab-testing", "growth-plg", "building-with-ai", "2025-08-29-frederic-de-todaro", ["experiment", "a/b test", "hypothesis", "metric", "ai"]),

    # 5. Pricing & Monetization (6)
    ("saas-ai-pricing-masterclass", "pricing-monetization", "both", "2024-08-19-pricing-masterclass", ["value metric", "pricing", "packaging", "usage", "willingness to pay"]),
    ("plg-monetization-paywalls", "pricing-monetization", "both", "2024-12-11-how-to-succeed-as-a-head-of-growth", ["monetiz", "paywall", "pricing", "upgrade", "conversion"]),
    ("rapid-saas-monetization", "pricing-monetization", "both", "2024-11-29-how-tibo-sold-over-10m-in-saas-products", ["pricing", "revenue", "distribution", "launch", "mrr"]),
    ("bootstrapped-saas-engine", "pricing-monetization", "new-to-pm", "2024-10-08-how-i-built-lempire-guillaume-moubeche", ["revenue", "pricing", "bootstrap", "customer", "sales"]),
    ("productized-subscription-pricing", "pricing-monetization", "both", "2025-06-07-brett-designjoy-podcast", ["pricing", "subscription", "async", "client", "business"]),
    ("saas-survival-ai-pricing", "pricing-monetization", "building-with-ai", "2026-11-10-can-saas-survive-the-ai-era", ["saas", "pricing", "moat", "ai", "value"]),

    # 6. Career & Interviews (8)
    ("magic-loop-promotion", "career-interviews", "new-to-pm", "2025-03-18-amazon-vp-the-magic-loop-framework", ["magic loop", "promoted", "manager", "value", "career"]),
    ("cracking-pm-interview", "career-interviews", "new-to-pm", "2025-03-11-cracking-the-pm-interview", ["interview", "product design", "behavioral", "framework", "hiring"]),
    ("circles-interview-method", "career-interviews", "new-to-pm", "2025-03-28-lewis-c-lin", ["circles", "interview", "product sense", "user", "pain point"]),
    ("never-search-alone-cmf", "career-interviews", "new-to-pm", "2025-05-06-phyl-terry", ["candidate-market fit", "job search council", "never search alone", "listening tour"]),
    ("google-pm-job-search-system", "career-interviews", "new-to-pm", "2024-10-05-ultimate-guide-next-pm-job", ["resume", "interview", "apply", "networking", "job search"]),
    ("high-leverage-pm-job-search", "career-interviews", "new-to-pm", "2024-10-23-how-to-land-your-next-pm-role-without", ["interview", "story", "resume", "offer", "coaching"]),
    ("zapier-ai-fluency-rubric", "career-interviews", "building-with-ai", "2026-09-24-zapier-ai-fluency-rubric-for-pms", ["fluency", "transformative", "rubric", "capable", "ai"]),
    ("making-of-a-manager-ai", "career-interviews", "both", "2025-09-01-julie-zhuo", ["manager", "leadership", "team", "feedback", "ai"]),
]

BUNDLE_RE = re.compile(r"bundle\.a+kashg\.com|check out bundle|entire year of their paid plans|brought to you by", re.I)

def parse_clean_turns(md_path: Path):
    """Parse speaker turns while strictly excluding frontmatter, sponsor blocks, and pre-roll bundle reads."""
    raw = md_path.read_text(encoding="utf-8")
    # Strip YAML frontmatter
    parts = raw.split("---", 2)
    body = parts[2] if len(parts) >= 3 else raw
    # Split into speaker turns keeping optional <!-- sponsor --> marker
    turn_re = re.compile(
        r"(<!--\s*sponsor\s*-->\s*)?\*\*([^*]+)\*\*\s*\((\d{2}:\d{2}:\d{2})\)\s*\n+(.*?)(?=(?:\n<!--\s*sponsor\s*-->\s*)?\n\*\*[^*]+\*\*\s*\(\d{2}:\d{2}:\d{2}\)|\Z)",
        re.S
    )
    clean_turns = []
    for m in turn_re.finditer(body):
        is_sponsor = bool(m.group(1))
        speaker = m.group(2).strip()
        ts = m.group(3).strip()
        text = m.group(4).strip()
        if is_sponsor:
            continue
        if BUNDLE_RE.search(text):
            continue
        # Convert timestamp to seconds
        h, mn, s = map(int, ts.split(":"))
        secs = h * 3600 + mn * 60 + s
        # Skip first 90 seconds teaser clips when possible (prefer real conversation)
        if secs < 90:
            continue
        clean_turns.append({
            "speaker": speaker,
            "timestamp": ts,
            "seconds": secs,
            "text": text
        })
    return clean_turns

def find_episode_meta(episodes, substr):
    for e in episodes:
        if substr in e["file"]:
            return e
    # fuzzy fallback
    tokens = [t for t in substr.split("-") if len(t) > 3]
    for e in episodes:
        if all(t in e["file"].lower() for t in tokens[:3]):
            return e
    return None

def extract_best_quotes(turns, keywords, host="Aakash Gupta"):
    """Score non-host turns by keyword hits and pick punchy 1-3 sentence verbatim excerpts."""
    scored = []
    for t in turns:
        # Prefer guest turns over host turns (unless captions have no separation)
        is_host = (t["speaker"].lower() == host.lower())
        txt = t["text"]
        if len(txt) < 80:
            continue
        hits = sum(1 for kw in keywords if re.search(re.escape(kw), txt, re.I))
        if hits == 0:
            continue
        score = hits * 10 + (0 if is_host else 15) + min(len(txt) // 100, 5)
        scored.append((score, t))
    scored.sort(key=lambda x: x[0], reverse=True)
    results = []
    for score, t in scored[:3]:
        # Take clean verbatim excerpt (first ~320 chars ending on sentence boundary)
        txt = t["text"].replace("\n", " ").strip()
        # Collapse double spaces only if original didn't? Keep exact substring!
        raw_txt = t["text"].strip()
        # Find a clean sentence boundary between 120 and 380 chars
        excerpt = raw_txt
        if len(raw_txt) > 360:
            cut = raw_txt[:360]
            m = list(re.finditer(r"[.!?](?:\s|$)", cut))
            if m and m[-1].end() > 110:
                excerpt = raw_txt[:m[-1].end()].strip()
            else:
                excerpt = cut.rsplit(" ", 1)[0].strip()
        results.append({
            "speaker": t["speaker"],
            "timestamp": t["timestamp"],
            "seconds": t["seconds"],
            "excerpt": excerpt,
            "score": score
        })
    return results

def main():
    with open(REPO_DIR / "index.json") as f:
        episodes = json.load(f)

    mined = []
    missing = []
    for fid, stage, audience, substr, kws in TARGETS:
        meta = find_episode_meta(episodes, substr)
        if not meta:
            missing.append((fid, substr))
            continue
        md_path = REPO_DIR / meta["file"]
        turns = parse_clean_turns(md_path)
        quotes = extract_best_quotes(turns, kws)
        mined.append({
            "id": fid,
            "stage": stage,
            "audience": audience,
            "file": meta["file"],
            "title": meta["title"],
            "subtitle": meta["subtitle"],
            "date": meta["date"],
            "guests": meta["guests"],
            "youtube_url": meta["youtube_url"],
            "substack_url": meta["substack_url"],
            "candidate_quotes": quotes
        })

    OUT_PATH.write_text(json.dumps(mined, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Mined {len(mined)}/{len(TARGETS)} episodes -> {OUT_PATH}")
    if missing:
        print("MISSING:", missing)
    no_quotes = [m["id"] for m in mined if not m["candidate_quotes"]]
    if no_quotes:
        print("NO QUOTES FOUND:", no_quotes)

if __name__ == "__main__":
    main()
