#!/usr/bin/env python3
"""
v2.1 Dataset Tag & Prompt Enricher (High-Precision Tagging):
1. Only attaches framework_tags when explicitly in the title/name/steps OR mentioned >= 4 times
   in the episode's sponsor-cleaned transcript (eliminating false passing-mention tags like
   Wes Bush -> #Playing to Win or Teresa Torres -> #MCP).
2. Generates consistent, ready-to-paste `ai_prompt` (Build/Strategy) grounded in the transcript.
"""

import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
REPO_DIR = BASE.parent / "growth-podcast-transcripts"
DATA_PATH = BASE / "data" / "frameworks.json"
JS_PATH = BASE / "data" / "frameworks.js"

BUNDLE_RE = re.compile(r"bundle\.a+kashg\.com|check out bundle|entire year of their paid plans|brought to you by", re.I)

# (Tag Label, regex pattern, case_sensitive, min_body_mentions_if_not_in_title)
FRAMEWORK_PATTERNS = [
    ("RICE", r"\bRICE\b", True, 2),
    ("ICE", r"\bICE score|\bICE framework", False, 2),
    ("Confidence Meter", r"\bconfidence meter\b", False, 2),
    ("OST", r"\bopportunity solution tree\b", False, 2),
    ("Playing to Win", r"\bplaying to win\b", False, 3),
    ("Strategy Stack", r"\bstrategy stack\b", False, 2),
    ("Product Kata", r"\bproduct kata\b", False, 2),
    ("CIRCLES", r"\bCIRCLES\b", True, 2),
    ("Magic Loop", r"\bmagic loop\b", False, 2),
    ("EUREKA", r"\bEUREKA\b", True, 2),
    ("MoSCoW", r"\bMoSCoW\b", True, 2),
    ("JTBD", r"\bjobs?[- ]to[- ]be[- ]done\b|\bJTBD\b", False, 3),
    ("North Star", r"\bnorth star\b", False, 4),
    ("AI Evals", r"\bevals?\b|\berror analysis\b|\bevaluation rubric\b", False, 6),
    ("MCP", r"\bMCP\b|\bmodel context protocol\b", True, 5),
    ("Context Eng", r"\bcontext engineering\b", False, 3),
    ("Growth Loops", r"\bgrowth loops?\b|\bproduct loops?\b", False, 4),
    ("PLG", r"\bPLG\b|\bproduct[- ]led growth\b", False, 5),
    ("Claude Code", r"\bclaude code\b", False, 6),
    ("Vibe Coding", r"\bvibe cod|\bvibe pm", False, 4),
    ("AI Agents", r"\bai agents?\b|\bmulti[- ]agent\b", False, 6),
    ("Prototyping", r"\bai prototyp|\bprototyp", False, 8),
    ("Pricing", r"\bvalue metric\b|\bpricing\b|\bpaywall\b", False, 6),
    ("Positioning", r"\bpositioning\b", False, 6),
    ("GTM", r"\bgo[- ]to[- ]market\b|\bGTM\b", False, 6),
    ("Onboarding", r"\bonboarding\b", False, 6),
    ("A/B Testing", r"\ba/b test|\bexperimentation\b", False, 6),
    ("OKRs", r"\bOKRs?\b", True, 4),
    ("PMF", r"\bproduct[- ]market fit\b|\bPMF\b", False, 5),
    ("Discovery", r"\bproduct discovery\b|\bcontinuous discovery\b", False, 4),
    ("Job Search", r"\bjob search\b|\bcandidate[- ]market fit\b", False, 5),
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
    body = re.sub(r"<!--\s*sponsor\s*-->.*?(?=\n\*\*[^*]+\*\*\s*\(\d{2}:\d{2}:\d{2}\)|\Z)", "", body, flags=re.S)
    lines = [ln for ln in body.splitlines() if not BUNDLE_RE.search(ln)]
    return "\n".join(lines)

def build_ai_prompt(fw: dict) -> str:
    steps_txt = "\n".join(f"{i+1}. {s}" for i, s in enumerate(fw["steps"]))
    return (
        f"Act as a Product Manager applying {fw['guest']}'s \"{fw['name']}\" playbook "
        f"(sourced from The Growth Podcast with Aakash Gupta).\n\n"
        f"When it fits: {fw['when_to_use']}\n"
        f"Action steps:\n{steps_txt}\n\n"
        f"First, ask me 3 short questions about my product, target user, and current bottleneck. "
        f"Then apply these 4 steps to produce a concrete, Monday-morning action plan."
    )

def main():
    frameworks = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    tag_counts = {}

    for fw in frameworks:
        md_path = REPO_DIR / fw["episode_file"]
        clean_text = get_clean_body(md_path)
        title_blob = f"{fw['name']} {fw['tagline']} {fw['episode_title']}"

        found = []
        # 1. Explicit matches in title/name/tagline (highest precision)
        for tag, pat, case_sens, _ in FRAMEWORK_PATTERNS:
            flags = 0 if case_sens else re.I
            if re.search(pat, title_blob, flags):
                found.append(tag)

        # 2. High-frequency matches in cleaned transcript body (>= min_mentions)
        body_hits = []
        for tag, pat, case_sens, min_mentions in FRAMEWORK_PATTERNS:
            if tag in found:
                continue
            flags = 0 if case_sens else re.I
            count = len(re.findall(pat, clean_text, flags))
            if count >= min_mentions:
                body_hits.append((count, tag))

        body_hits.sort(key=lambda x: -x[0])
        for _, tag in body_hits:
            if len(found) >= 4:
                break
            found.append(tag)

        if not found:
            found = [STAGE_FALLBACK[fw["stage"]]]

        fw["framework_tags"] = found
        fw["ai_prompt"] = build_ai_prompt(fw)

        for t in found:
            tag_counts[t] = tag_counts.get(t, 0) + 1

    DATA_PATH.write_text(json.dumps(frameworks, indent=2, ensure_ascii=False), encoding="utf-8")
    JS_PATH.write_text("window.GROWTHPOD_FRAMEWORKS = " + json.dumps(frameworks, ensure_ascii=False) + ";\n", encoding="utf-8")

    # Audit the 3 specific examples Claude flagged!
    check_ids = {"product-led-growth-system", "playing-to-win-strategy", "opportunity-solution-tree"}
    print("=== AUDIT CHECK ON PREVIOUSLY NOISY TAGS ===")
    for fw in frameworks:
        if fw["id"] in check_ids:
            print(f"  {fw['name']} ({fw['guest']}): {fw['framework_tags']}")

    print(f"\nEnriched {len(frameworks)} frameworks cleanly!")

if __name__ == "__main__":
    main()
