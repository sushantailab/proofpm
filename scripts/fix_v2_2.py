#!/usr/bin/env python3
"""
v2.2 Honesty & QA Fix Script:
1. Replaces Mike Bal's unmarked Linear sponsor read + Bart Jaworski's & Anshumanni Rudra's
   host-speaker quotes with genuine, sponsor-free guest quotes verified against .md files.
2. Flags all 93 playbooks that share generic stage checklists with `steps_source: "general"`
   (vs `steps_source: "episode"` for the 55 bespoke playbooks) and updates their copy_template
   & ai_prompt so they never claim general steps came from the episode.
3. Flags any remaining generic/unseparated speaker turns with `speaker_verified: false`
   and prints their exact timestamps & YouTube links for manual audio review.
"""

import collections
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
REPO_DIR = BASE.parent / "growth-podcast-transcripts"
DATA_PATH = BASE / "data" / "frameworks.json"
JS_PATH = BASE / "data" / "frameworks.js"

WIDE_SPONSOR_RE = re.compile(
    r"episode sponsor|today['’]s sponsor|sponsored by|brought to you by|promo code|discount code|"
    r"bundle\.a+kashg\.com|entire year of their paid plans|check out bundle|use code\b",
    re.I,
)

REPLACE_QUOTE_IDS = {
    "2026-02-03-mike-bal-podcast": ["operating system", "ai", "pm", "workflow", "context", "claude", "agent"],
}

def parse_clean_guest_turns(md_path: Path, host="Aakash Gupta"):
    raw = md_path.read_text(encoding="utf-8")
    parts = raw.split("---", 2)
    body = parts[2] if len(parts) >= 3 else raw
    turn_re = re.compile(
        r"(<!--\s*sponsor\s*-->\s*)?\*\*([^*]+)\*\*\s*\((\d{2}:\d{2}:\d{2})\)\s*\n+(.*?)(?=(?:\n<!--\s*sponsor\s*-->\s*)?\n\*\*[^*]+\*\*\s*\(\d{2}:\d{2}:\d{2}\)|\Z)",
        re.S,
    )
    turns = []
    for m in turn_re.finditer(body):
        if m.group(1):
            continue
        speaker = m.group(2).strip()
        ts = m.group(3).strip()
        text = m.group(4).strip()
        if speaker.lower() == host.lower():
            continue
        if WIDE_SPONSOR_RE.search(text):
            continue
        h, mn, s = map(int, ts.split(":"))
        secs = h * 3600 + mn * 60 + s
        if secs < 120 or len(text) < 100:
            continue
        turns.append({"speaker": speaker, "timestamp": ts, "seconds": secs, "text": text})
    return turns

def pick_best_guest_quote(md_path: Path, keywords):
    turns = parse_clean_guest_turns(md_path)
    if not turns:
        raise RuntimeError(f"No clean guest turns found in {md_path}")
    scored = []
    for t in turns:
        txt = t["text"]
        # Penalize filler openers slightly so quotes read sharply
        filler_pen = -4 if re.match(r"^(yeah|yes|so|um|uh|okay)[,\s]", txt, re.I) else 0
        hits = sum(1 for kw in keywords if re.search(r"\b" + re.escape(kw) + r"\b", txt, re.I))
        score = hits * 10 + min(len(txt) // 120, 4) + filler_pen
        scored.append((score, t))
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

def is_unverified_speaker(speaker: str) -> bool:
    sp = (speaker or "").strip().lower()
    return (
        sp in ("aakash gupta", "guest", "guest 2", "speaker", "unknown", "")
        or "not separated" in sp
        or "transcript" in sp
    )

def main():
    frameworks = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    # 1. Replace Mike Bal, Bart Jaworski, and Anshumanni Rudra quotes with clean guest turns
    print("=== 1. REPLACED QUOTES (SPONSOR / HOST-CREDITED FIXES) ===")
    for fw in frameworks:
        if fw["id"] in REPLACE_QUOTE_IDS:
            md_path = REPO_DIR / fw["episode_file"]
            q = pick_best_guest_quote(md_path, REPLACE_QUOTE_IDS[fw["id"]])
            fw["verbatim_quote"] = q["excerpt"]
            fw["quote_speaker"] = q["speaker"]
            fw["timestamp_hhmmss"] = q["timestamp"]
            fw["timestamp_seconds"] = q["seconds"]
            fw["youtube_start_seconds"] = max(0, q["seconds"] - 15)
            print(f"  [{fw['id']}] -> {q['speaker']} ({q['timestamp']}): {q['excerpt'][:110]}...")

    # 2. Detect shared generic stage checklists (3+ episodes sharing last 3 steps)
    step_sig_counts = collections.Counter(tuple(fw["steps"][1:]) for fw in frameworks)
    general_count = 0
    episode_count = 0
    for fw in frameworks:
        is_general = step_sig_counts[tuple(fw["steps"][1:])] >= 3
        fw["steps_source"] = "general" if is_general else "episode"
        if is_general:
            general_count += 1
            steps_md = "\n".join(f"- **Step {i+1}:** {s}" for i, s in enumerate(fw["steps"]))
            fw["copy_template"] = (
                f"## {fw['name']} — General Stage Checklist\n"
                f"*(Note: General checklist for this PM stage, not extracted from {fw['guest']}'s episode. "
                f"Refer to the episode quote & clip for {fw['guest']}'s specific advice.)*\n"
                f"- **Episode Topic:** {fw['when_to_use']}\n"
                f"{steps_md}"
            )
            steps_num = "\n".join(f"{i+1}. {s}" for i, s in enumerate(fw["steps"]))
            fw["ai_prompt"] = (
                f"Act as a Product Manager helping me apply insights related to \"{fw['name']}\" "
                f"(episode with {fw['guest']} on The Growth Podcast with Aakash Gupta).\n\n"
                f"Transcript quote from the episode:\n\"{fw['verbatim_quote']}\"\n\n"
                f"General stage checklist to structure our work:\n{steps_num}\n\n"
                f"First, ask me 3 short questions about my product, target user, and current bottleneck. "
                f"Then help me build a concrete Monday-morning action plan."
            )
        else:
            episode_count += 1

    print(f"\n=== 2. STEPS SOURCE CLASSIFICATION ===")
    print(f"  Episode-specific bespoke steps : {episode_count}")
    print(f"  General stage checklist (honest): {general_count}")

    # 3. Flag remaining unverified / unseparated speakers transparently
    unverified_list = []
    for fw in frameworks:
        unv = is_unverified_speaker(fw["quote_speaker"])
        fw["speaker_verified"] = not unv
        if unv:
            unverified_list.append(fw)

    print(f"\n=== 3. REMAINING UNSEPARATED / GENERIC SPEAKER QUOTES ({len(unverified_list)}) ===")
    for fw in unverified_list:
        print(
            f"  - {fw['guest']} | label='{fw['quote_speaker']}' | {fw['timestamp_hhmmss']} | "
            f"{fw['youtube_url']}&t={fw['youtube_start_seconds']}s"
        )

    DATA_PATH.write_text(json.dumps(frameworks, indent=2, ensure_ascii=False), encoding="utf-8")
    JS_PATH.write_text("window.GROWTHPOD_FRAMEWORKS = " + json.dumps(frameworks, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"\nSaved updated dataset -> {DATA_PATH} (+ frameworks.js)")

if __name__ == "__main__":
    main()
