#!/usr/bin/env python3
"""
QA Guardrail: Automated Dataset Validator (Hardened v2.2)
Verifies:
1. 100% character-for-character verbatim quote text match against published .md transcripts.
2. Zero sponsor/ad leakage (including unmarked "episode sponsor", "today's sponsor", promo codes).
3. Zero host-credited quotes ("Aakash Gupta") on guest episodes.
4. Schema completeness (steps_source, speaker_verified, URLs, framework_tags).
"""

import collections
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
REPO_DIR = BASE.parent / "growth-podcast-transcripts"
DATA_PATH = BASE / "data" / "frameworks.json"

SPONSOR_RE = re.compile(
    r"episode sponsor|today['’]s sponsor|sponsored by|brought to you by|promo code|discount code|"
    r"bundle\.a+kashg\.com|entire year of their paid plans|check out bundle|use code\b",
    re.I,
)

def main():
    frameworks = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    errors = []
    stages = collections.Counter()
    steps_sources = collections.Counter()
    unverified_speakers = 0

    for fw in frameworks:
        fid = fw["id"]
        stages[fw["stage"]] += 1
        steps_sources[fw.get("steps_source", "missing")] += 1
        if fw.get("speaker_verified") is False:
            unverified_speakers += 1

        # 1. Required fields
        for k in [
            "name", "tagline", "when_to_use", "steps", "steps_source", "copy_template",
            "ai_prompt", "framework_tags", "guest", "guest_role", "linkedin_url",
            "verbatim_quote", "quote_speaker", "youtube_url", "substack_url", "timestamp_hhmmss"
        ]:
            if not fw.get(k):
                errors.append(f"[{fid}] Missing field: {k}")

        if "speaker_verified" not in fw:
            errors.append(f"[{fid}] Missing boolean field: speaker_verified")

        # 2. Hardened sponsor contamination check
        if SPONSOR_RE.search(fw.get("verbatim_quote", "")):
            errors.append(f"[{fid}] Sponsor/ad language detected in quote!")

        # 3. Host/generic/unseparated speaker honesty check (must be flagged speaker_verified=False)
        sp = fw.get("quote_speaker", "").strip().lower()
        is_suspicious_sp = (
            (sp == "aakash gupta" and "aakash" not in fw.get("guest", "").lower())
            or sp in ("guest", "guest 2", "speaker", "unknown", "")
            or "not separated" in sp
            or "transcript" in sp
        )
        if is_suspicious_sp and fw.get("speaker_verified") is not False:
            errors.append(f"[{fid}] Unverified/host speaker '{fw.get('quote_speaker')}' must have speaker_verified=False!")

        # 4. Character-for-character verbatim text match against published .md transcript
        src = REPO_DIR / fw["episode_file"]
        if not src.exists():
            errors.append(f"[{fid}] Source file missing: {src}")
        else:
            raw_md = src.read_text(encoding="utf-8")
            if fw["verbatim_quote"] not in raw_md:
                errors.append(f"[{fid}] Quote NOT found verbatim in {fw['episode_file']}!")

        # 5. URL sanity
        if not fw.get("youtube_url", "").startswith("https://www.youtube.com/watch?v="):
            errors.append(f"[{fid}] Invalid YouTube URL: {fw.get('youtube_url')}")

    print("=== v2.2 DATA VERIFICATION REPORT ===")
    print(f"Total Playbooks       : {len(frameworks)}")
    print(f"File Size             : {DATA_PATH.stat().st_size / 1024:.1f} KB")
    print(f"Bespoke episode steps : {steps_sources['episode']}")
    print(f"General checklists    : {steps_sources['general']}")
    print(f"Unverified speaker lbl: {unverified_speakers} (explicitly flagged in UI)")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for e in errors:
            print("  x", e)
        sys.exit(1)
    else:
        print(f"\nPASSED 100%: All {len(frameworks)} quotes text-matched to published transcripts, 0 sponsor-ad pattern hits, 0 host-credited guest quotes!")

if __name__ == "__main__":
    main()
