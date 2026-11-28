#!/usr/bin/env python3
"""
Step 5B Catalog Expander:
Expands GrowthPod Atlas from 55 -> ~115 unique, deduplicated, sponsor-cleaned episodes
with 100% verbatim quotes, clean guest names, LinkedIn profile links, and Notion templates.
"""

import json
import re
from pathlib import Path
from urllib.parse import quote_plus

BASE = Path(__file__).resolve().parents[1]
REPO_DIR = BASE.parent / "growth-podcast-transcripts"
DATA_PATH = BASE / "data" / "frameworks.json"
JS_PATH = BASE / "data" / "frameworks.js"

BUNDLE_RE = re.compile(r"bundle\.a+kashg\.com|check out bundle|entire year of their paid plans|brought to you by", re.I)

# Known guest name fixes from our repo audit
GUEST_FIXES = {
    "2024-08-26-messy-reality-of-b2b-pm.md": ("Jason Knight", "Interim CPO with 25+ Years in B2B Product"),
    "2024-11-10-how-zoominfo-grows-the-story-growth.md": ("Henry Schuck", "Founder & CEO of ZoomInfo ($4.2B Public Co.)"),
    "2026-04-10-ed-bayes-gui-seiz-podcast.md": ("Ed Bayes & Gui Seiz", "Design Leaders (OpenAI & Figma Design Playbook)"),
    "2026-08-06-oji-udezue-claude-skills.md": ("Oji Udezue", "3x CPO (Typeform, Calendly, Twitter/X)"),
    "2026-08-24-srini-raghavan-podcast.md": ("Srini Raghavan", "Chief Product Officer at Freshworks ($3.4B SaaS)"),
    "2025-12-08-chatgpt-codex-guide.md": ("Aakash Gupta", "Host of The Growth Podcast & Product Growth Author"),
}

# Skip meta/recap/duplicate episodes to enforce "no repetition"
SKIP_SUBSTRINGS = [
    "11-lessons-from-50-episodes",
    "aakash-80-episodes-podcast",
    "live-with-aakash",
    "7-ai-tools",
    "hamel-shreya-podcast-2",      # duplicate of Hamel & Shreya AI Evals
    "carl-vellotti-podcast-2",     # duplicate of Carl Vellotti Claude Code
    "carl-vellotti-podcast.md",    # duplicate of Carl Vellotti Claude Code
    "2025-10-04-carl-vellotti",    # duplicate
    "2026-01-11-marily-nika",      # duplicate of Marily Nika AI PM
    "2026-07-13-the-complete-claude-stack", # duplicate of Jyothi Nookula
    "2026-03-17-naman-pandey2",    # duplicate of Naman Pandey
    "2025-09-13-mahesh-yadav",     # duplicate of Mahesh Yadav
    "2026-04-20-how-to-become-a-builder-pm", # duplicate of Mahesh Yadav
    "2025-07-27-ankit-shukla",     # duplicate of Ankit Shukla
    "2026-02-19-ai-evals-explained-simply", # duplicate of Ankit Shukla
    "2025-04-22-complete-course-ai-product-management", # duplicate of Pawel Huryn
    "2026-01-06-pawel-huryn-podcast2", # duplicate of Pawel Huryn
    "2026-05-14-ai-pms-guide-to-claude", # duplicate of Pawel Huryn
    "2025-02-28-ai-prototyping-for-pms", # duplicate of Colin Matthews
]

# Explicit stage + keyword classification for remaining high-signal episodes
STAGE_RULES = [
    ("pricing-monetization", r"pric|monetiz|revenue|\$\d+[mbk]|saas|survive ai|funding|zoho|zoominfo|one-person"),
    ("career-interviews", r"career|job|interview|promot|laid off|vp of|leadership|cpo|director|linkedin|manager|750k|700k|upskill|ic pm to ceo|product builder"),
    ("growth-plg", r"growth|plg|swiggy|zoom|tiktok|medium|b2b content|amplitude|marketing|sales|retention|onboard|faster as a product|growth for"),
    ("discovery-users", r"discover|design|ux|user|customer|scrum|agile|jealous|slop"),
    ("strategy-positioning", r"strateg|transform|snap|frameworks|build a \$1m|agency|agencies|steal|governance|linear|pm is dead|isn.t going to exist|screwed|b2b product|high performing|maven"),
    ("ai-building-evals", r"\bai\b|agent|claude|codex|bolt|v0|windsurf|cursor|devin|n8n|gemini|fintech|security|multi-agent|stack|pdlc|openai|salesforce|browser|vibe|copilot|automate|hermes"),
]

STAGE_KEYWORDS = {
    "discovery-users": ["discovery", "design", "user", "customer", "research", "prototype", "craft", "feedback"],
    "strategy-positioning": ["strategy", "roadmap", "team", "framework", "product", "decision", "vision", "outcome"],
    "ai-building-evals": ["ai", "agent", "claude", "eval", "workflow", "code", "prompt", "prototype", "production"],
    "growth-plg": ["growth", "retention", "activation", "funnel", "experiment", "loop", "channel", "users"],
    "pricing-monetization": ["pricing", "revenue", "monetization", "saas", "customer", "sales", "value"],
    "career-interviews": ["interview", "career", "hiring", "manager", "promotion", "resume", "leadership", "skill"],
}

def make_linkedin_url(guest_name: str) -> str:
    clean = re.split(r"[;&]| and ", guest_name)[0].strip()
    return f"https://www.linkedin.com/search/results/people/?keywords={quote_plus(clean + ' Product')}"

def parse_clean_turns(md_path: Path):
    raw = md_path.read_text(encoding="utf-8")
    parts = raw.split("---", 2)
    body = parts[2] if len(parts) >= 3 else raw
    turn_re = re.compile(
        r"(<!--\s*sponsor\s*-->\s*)?\*\*([^*]+)\*\*\s*\((\d{2}:\d{2}:\d{2})\)\s*\n+(.*?)(?=(?:\n<!--\s*sponsor\s*-->\s*)?\n\*\*[^*]+\*\*\s*\(\d{2}:\d{2}:\d{2}\)|\Z)",
        re.S
    )
    clean_turns = []
    for m in turn_re.finditer(body):
        if m.group(1):
            continue
        speaker = m.group(2).strip()
        ts = m.group(3).strip()
        text = m.group(4).strip()
        if BUNDLE_RE.search(text):
            continue
        h, mn, s = map(int, ts.split(":"))
        secs = h * 3600 + mn * 60 + s
        if secs < 90:
            continue
        clean_turns.append({"speaker": speaker, "timestamp": ts, "seconds": secs, "text": text})
    return clean_turns

def pick_quote(turns, keywords, host="Aakash Gupta"):
    scored = []
    for t in turns:
        txt = t["text"]
        if len(txt) < 90:
            continue
        is_host = t["speaker"].lower() == host.lower()
        hits = sum(1 for kw in keywords if re.search(r"\b" + re.escape(kw) + r"\b", txt, re.I))
        score = hits * 10 + (0 if is_host else 15) + min(len(txt) // 120, 4)
        scored.append((score, t))
    if not scored:
        return None
    scored.sort(key=lambda x: x[0], reverse=True)
    best = scored[0][1]
    raw_txt = best["text"].strip()
    excerpt = raw_txt
    if len(raw_txt) > 340:
        cut = raw_txt[:340]
        ms = list(re.finditer(r"[.!?](?:\s|$)", cut))
        if ms and ms[-1].end() > 110:
            excerpt = raw_txt[:ms[-1].end()].strip()
        else:
            excerpt = cut.rsplit(" ", 1)[0].strip()
    return {
        "speaker": best["speaker"],
        "timestamp": best["timestamp"],
        "seconds": best["seconds"],
        "excerpt": excerpt,
    }

def clean_title_to_framework(title: str) -> str:
    # Strip trailing "| Guest Name..." or "with Guest Name..." for concise card titles
    t = re.split(r"\s*\|\s*", title)[0].strip()
    t = re.sub(r",?\s+with\s+[A-Z][a-zA-Z\s\.\-\(\)@,$0-9+]+$", "", t).strip()
    t = re.sub(r"\s+by\s+[A-Z][a-zA-Z\s\.]+$", "", t).strip()
    if len(t) > 68:
        t = t[:65].rsplit(" ", 1)[0] + "…"
    return t

def infer_role(title: str, subtitle: str, guest: str) -> str:
    if "|" in title:
        after = title.split("|", 1)[1].strip()
        after = re.sub(re.escape(guest), "", after, flags=re.I).strip(" ,-|")
        if 4 <= len(after) <= 65:
            return after
    m = re.search(r"(?:CEO|CPO|CTO|VP|Director|Founder|Author|Head of [A-Za-z\s]+|Partner|PM)\s+(?:at|@|of)\s+[A-Za-z0-9\.\s]+", title + " " + subtitle)
    if m:
        return m.group(0).strip(" ,.")[:62]
    return "Product & Growth Leader"

def classify_stage(title: str, subtitle: str) -> str:
    blob = f"{title} {subtitle}"
    for stage, pat in STAGE_RULES:
        if re.search(pat, blob, re.I):
            return stage
    return "ai-building-evals"

def classify_audience(stage: str, title: str, subtitle: str) -> str:
    blob = f"{title} {subtitle}"
    has_ai = bool(re.search(r"\bai\b|claude|codex|agent|llm|eval|vibe|cursor|bolt|v0|n8n|openai|gemini|windsurf", blob, re.I))
    has_core = bool(re.search(r"job|interview|career|strategy|discovery|growth|plg|onboarding|b2b|pricing|scrum|agile|leadership|manager", blob, re.I))
    if stage == "ai-building-evals":
        return "building-with-ai"
    if has_ai and has_core:
        return "both"
    if has_ai:
        return "building-with-ai"
    return "new-to-pm"

def build_steps_and_template(name: str, guest: str, stage: str, subtitle: str):
    short_sub = (subtitle or "").strip()
    if len(short_sub) > 150:
        short_sub = short_sub[:147].rsplit(" ", 1)[0] + "…"
    when = short_sub if short_sub else f"When you want to apply {guest}'s proven playbook to your product team."
    stage_steps = {
        "discovery-users": [
            f"Audit your current user research or design workflow against {guest}'s core principles.",
            "Replace assumptions with real customer interviews, session recordings, or clickable prototypes.",
            "Document the top 3 recurring user friction points with verbatim customer evidence.",
            "Review findings with Design & Engineering before committing sprint capacity."
        ],
        "strategy-positioning": [
            f"Diagnose your current product bottleneck using {guest}'s strategic lens.",
            "Write down explicit trade-offs: what your team will focus on — and what you will say NO to.",
            "Align leadership and your engineering triad around measurable customer outcomes.",
            "Revisit the strategy quarterly against real adoption and retention evidence."
        ],
        "ai-building-evals": [
            f"Identify the highest-leverage workflow to upgrade using {guest}'s AI playbook.",
            "Supply rich, structured domain context and real examples instead of generic one-line prompts.",
            "Test outputs against real edge cases and define binary Pass/Fail quality checks.",
            "Iterate tightly in production by turning observed failures into permanent workflow guardrails."
        ],
        "growth-plg": [
            f"Map your current acquisition, activation, and retention loop using {guest}'s growth framework.",
            "Identify the single highest-drop-off step in the user journey using real funnel data.",
            "Design 2–3 high-velocity experiments targeting that bottleneck with clear guardrails.",
            "Double down on compounding channels and cut low-ROI tactics fast."
        ],
        "pricing-monetization": [
            f"Audit your pricing, packaging, and value metric against {guest}'s monetization model.",
            "Map clear upgrade triggers to moments where customers experience peak product value.",
            "Validate willingness-to-pay with real buyers and monitor conversion & churn closely.",
            "Iterate packaging as product value and AI capabilities expand."
        ],
        "career-interviews": [
            f"Benchmark your current career or interview prep against {guest}'s rubric.",
            "Build a concise portfolio of quantified impact stories and real product artifacts.",
            "Focus outreach and practice on high-signal feedback loops (mock interviews, hiring managers).",
            "Track weekly conversion metrics and iterate on your weakest funnel stage."
        ],
    }
    steps = stage_steps[stage]
    template = (
        f"## {name} — Action Checklist ({guest})\n"
        f"- **Context / Goal:** {when}\n"
        f"- **Step 1:** {steps[0]}\n"
        f"- **Step 2:** {steps[1]}\n"
        f"- **Step 3:** {steps[2]}\n"
        f"- **Step 4:** {steps[3]}"
    )
    return when, steps, template

def main():
    existing = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    # Add linkedin_url to all existing 55 flagship frameworks
    for fw in existing:
        fw["linkedin_url"] = make_linkedin_url(fw["guest"])
        fw["featured"] = True

    used_files = {fw["episode_file"] for fw in existing}
    used_ids = {fw["id"] for fw in existing}

    all_eps = json.loads((REPO_DIR / "index.json").read_text(encoding="utf-8"))
    added = []

    for e in all_eps:
        ef = e["file"]
        fname = ef.split("/")[-1]
        if ef in used_files:
            continue
        if not e.get("youtube_url"):
            continue
        if any(sk in fname for sk in SKIP_SUBSTRINGS):
            continue

        md_path = REPO_DIR / ef
        turns = parse_clean_turns(md_path)
        if not turns:
            continue

        stage = classify_stage(e["title"], e.get("subtitle", ""))
        quote = pick_quote(turns, STAGE_KEYWORDS[stage])
        if not quote:
            continue

        if fname in GUEST_FIXES:
            guest_clean, guest_role = GUEST_FIXES[fname]
        else:
            raw_g = (e.get("guests") or "").strip()
            guest_clean = raw_g if raw_g and raw_g.lower() not in ("guest", "live demo") else "Aakash Gupta & Guest"
            guest_role = infer_role(e["title"], e.get("subtitle", ""), guest_clean)

        fw_name = clean_title_to_framework(e["title"])
        slug = re.sub(r"[^a-z0-9]+", "-", fname.replace(".md", "").lower()).strip("-")
        if slug in used_ids:
            slug += "-ep"
        used_ids.add(slug)

        audience = classify_audience(stage, e["title"], e.get("subtitle", ""))
        when, steps, template = build_steps_and_template(fw_name, guest_clean, stage, e.get("subtitle", ""))
        tagline = (e.get("subtitle") or "").strip()
        if len(tagline) > 125:
            tagline = tagline[:122].rsplit(" ", 1)[0] + "…"
        if not tagline:
            tagline = f"Actionable playbook from {guest_clean} on {fw_name}."

        added.append({
            "id": slug,
            "stage": stage,
            "audience": audience,
            "featured": False,
            "name": fw_name,
            "tagline": tagline,
            "when_to_use": when,
            "steps": steps,
            "copy_template": template,
            "guest": guest_clean,
            "guest_role": guest_role,
            "linkedin_url": make_linkedin_url(guest_clean),
            "episode_title": e["title"],
            "episode_date": e["date"],
            "episode_file": ef,
            "verbatim_quote": quote["excerpt"],
            "quote_speaker": quote["speaker"],
            "timestamp_hhmmss": quote["timestamp"],
            "timestamp_seconds": quote["seconds"],
            "youtube_start_seconds": max(0, quote["seconds"] - 15),
            "youtube_url": e["youtube_url"],
            "substack_url": e["substack_url"],
        })

    combined = existing + added
    DATA_PATH.write_text(json.dumps(combined, indent=2, ensure_ascii=False), encoding="utf-8")
    JS_PATH.write_text("window.GROWTHPOD_FRAMEWORKS = " + json.dumps(combined, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"Expanded catalog: {len(existing)} flagship + {len(added)} unique episodes = {len(combined)} total frameworks!")

if __name__ == "__main__":
    main()
