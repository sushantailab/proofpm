#!/usr/bin/env python3
"""
v1.2 Dataset Enricher:
1. Scans every episode's sponsor-cleaned transcript to attach verified `framework_tags`
   (RICE, JTBD, North Star, OST, CIRCLES, Playing to Win, AI Evals, MCP, etc.).
2. Generates a ready-to-paste `ai_prompt` coaching prompt for every episode.
"""

import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
REPO_DIR = BASE.parent / "growth-podcast-transcripts"
DATA_PATH = BASE / "data" / "frameworks.json"
JS_PATH = BASE / "data" / "frameworks.js"

BUNDLE_RE = re.compile(r"bundle\.a+kashg\.com|check out bundle|entire year of their paid plans|brought to you by", re.I)

# Ordered by specificity so classic named frameworks appear first on cards
FRAMEWORK_PATTERNS = [
    ("RICE", r"\bRICE\b"),
    ("ICE", r"\bICE score|\bICE framework|\bimpact.{0,12}confidence.{0,12}ease"),
    ("Confidence Meter", r"\bconfidence meter\b"),
    ("OST", r"\bopportunity solution tree\b"),
    ("Playing to Win", r"\bplaying to win\b"),
    ("Strategy Stack", r"\bstrategy stack\b"),
    ("Product Kata", r"\bproduct kata\b"),
    ("CIRCLES", r"\bCIRCLES\b"),
    ("Magic Loop", r"\bmagic loop\b"),
    ("EUREKA", r"\bEUREKA\b"),
    ("MoSCoW", r"\bMoSCoW\b"),
    ("JTBD", r"\bjobs?[- ]to[- ]be[- ]done\b|\bJTBD\b"),
    ("North Star", r"\bnorth star\b"),
    ("AI Evals", r"\bevals?\b|\bevaluation rubric\b|\berror analysis\b"),
    ("MCP", r"\bMCP\b|\bmodel context protocol\b"),
    ("Context Eng", r"\bcontext engineering\b"),
    ("Growth Loops", r"\bgrowth loops?\b|\bproduct loops?\b"),
    ("PLG", r"\bPLG\b|\bproduct[- ]led growth\b"),
    ("Claude Code", r"\bclaude code\b"),
    ("Vibe Coding", r"\bvibe cod|\bvibe pm"),
    ("AI Agents", r"\bai agents?\b|\bmulti[- ]agent\b"),
    ("Prototyping", r"\bai prototyp|\bprototyp"),
    ("Pricing", r"\bvalue metric\b|\bpricing\b|\bpaywall\b"),
    ("Positioning", r"\bpositioning\b"),
    ("GTM", r"\bgo[- ]to[- ]market\b|\bGTM\b"),
    ("Onboarding", r"\bonboarding\b"),
    ("A/B Testing", r"\ba/b test|\bexperimentation\b"),
    ("OKRs", r"\bOKRs?\b"),
    ("PMF", r"\bproduct[- ]market fit\b|\bPMF\b"),
    ("Discovery", r"\bproduct discovery\b|\bcontinuous discovery\b"),
    ("Job Search", r"\bjob search\b|\bcandidate[- ]market fit\b"),
]

STAGE_FALLBACK = {
    "discovery-users": "Discovery",
    "strategy-positioning": "Strategy",
    "ai-building-evals": "AI Workflow",
    "growth-plg": "Growth",
    "pricing-monetization": "Pricing",
    "career-interviews": "PM Career",
}

def get_clean_body(md_path: Path) -> str:
    raw = md_path.read_text(encoding="utf-8")
    parts = raw.split("---", 2)
    body = parts[2] if len(parts) >= 3 else raw
    # Strip sponsor turns and bundle promos
    body = re.sub(r"<!--\s*sponsor\s*-->.*?(?=\n\*\*[^*]+\*\*\s*\(\d{2}:\d{2}:\d{2}\)|\Z)", "", body, flags=re.S)
    lines = [ln for ln in body.splitlines() if not BUNDLE_RE.search(ln)]
    return "\n".join(lines)

def build_ai_prompt(fw: dict) -> str:
    steps_txt = "\n".join(f"{i+1}. {s}" for i, s in enumerate(fw["steps"]))
    return (
        f"Act as a Senior PM Coach teaching {fw['guest']}'s \"{fw['name']}\" playbook "
        f"(from The Growth Podcast with Aakash Gupta).\n\n"
        f"When to use it: {fw['when_to_use']}\n"
        f"Core steps:\n{steps_txt}\n\n"
        f"Start by asking me 3 short clarifying questions about my product, target user, and current bottleneck. "
        f"Once I answer, apply these 4 steps to produce a concrete, Monday-morning action plan for my product."
    )

def main():
    frameworks = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    tag_counts = {}

    for fw in frameworks:
        md_path = REPO_DIR / fw["episode_file"]
        clean_text = get_clean_body(md_path)
        title_blob = f"{fw['name']} {fw['tagline']} {fw['episode_title']}"

        found = []
        # 1. Prioritize tags explicitly in title/name first
        for tag, pat in FRAMEWORK_PATTERNS:
            flags = 0 if tag in ("RICE", "ICE", "CIRCLES", "EUREKA", "MoSCoW", "MCP", "PLG", "OKRs", "PMF", "GTM", "JTBD") else re.I
            if re.search(pat, title_blob, flags):
                found.append(tag)
        # 2. Then scan cleaned transcript body for additional verified frameworks
        for tag, pat in FRAMEWORK_PATTERNS:
            if tag in found:
                continue
            flags = 0 if tag in ("RICE", "ICE", "CIRCLES", "EUREKA", "MoSCoW", "MCP", "PLG", "OKRs", "PMF", "GTM", "JTBD") else re.I
            if re.search(pat, clean_text, flags):
                found.append(tag)
            if len(found) >= 5:
                break

        if not found:
            found = [STAGE_FALLBACK[fw["stage"]]]

        fw["framework_tags"] = found
        fw["ai_prompt"] = build_ai_prompt(fw)

        for t in found:
            tag_counts[t] = tag_counts.get(t, 0) + 1

    DATA_PATH.write_text(json.dumps(frameworks, indent=2, ensure_ascii=False), encoding="utf-8")
    JS_PATH.write_text("window.GROWTHPOD_FRAMEWORKS = " + json.dumps(frameworks, ensure_ascii=False) + ";\n", encoding="utf-8")

    print(f"Enriched {len(frameworks)} frameworks with verified framework_tags & ai_prompt!")
    for k, v in sorted(tag_counts.items(), key=lambda x: -x[1])[:18]:
        print(f"  - {k:18s}: {v}")

if __name__ == "__main__":
    main()
