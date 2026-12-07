#!/usr/bin/env python3
"""
Independent QA verifier for ProofPM v2.3 Debate Arena (data/debates.json).
Verifies:
  1. 16/16 quotes match character-for-character inside the exact named guest's turn & timestamp.
  2. 0% sponsor block or sponsor-phrase contamination.
  3. 0% unseparated, host, or generic speaker attribution.
  4. 16/16 YouTube & Substack URLs match source YAML frontmatter.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP_DIR = os.path.join(os.path.dirname(ROOT), "growth-podcast-transcripts", "episodes")
DATA_PATH = os.path.join(ROOT, "data", "debates.json")

SPONSOR_PAT = re.compile(
    r"(bundle\.a?akashg\.com|episode sponsor|today'?s sponsor|this episode is brought to you|promo code|use code|sponsored by)",
    re.I
)
BAD_SPK = re.compile(r"(not separated|^aakash|^host$|^guest$|^speaker\s*\d*$|^unknown$)", re.I)
TURN_RE = re.compile(r"^\*\*(.+?)\*\*\s*\((\d{2}:\d{2}:\d{2})\)")

def verify():
    debates = json.load(open(DATA_PATH, encoding="utf-8"))
    errors = []
    total_sides = 0

    for d in debates:
        for side_key in ("side_a", "side_b"):
            total_sides += 1
            s = d[side_key]
            slug = s["slug"]
            ts = s["timestamp"]
            guest = s["guest"]
            quote = s["quote"]
            ep_path = os.path.join(EP_DIR, f"{slug}.md")

            if not os.path.exists(ep_path):
                errors.append(f"[{d['id']}.{side_key}] Missing episode file: {ep_path}")
                continue

            if BAD_SPK.search(guest):
                errors.append(f"[{d['id']}.{side_key}] Disallowed speaker label: {guest}")

            if SPONSOR_PAT.search(quote):
                errors.append(f"[{d['id']}.{side_key}] Sponsor phrase detected in quote!")

            text = open(ep_path, encoding="utf-8").read()
            parts = text.split("---", 2)
            fm = {}
            for line in parts[1].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    fm[k.strip()] = v.strip().strip('"').strip("'")
            body = parts[2]

            if fm.get("speaker_names", "").lower() in ("none", "false", "unseparated"):
                errors.append(f"[{d['id']}.{side_key}] Episode has unseparated speakers: {slug}")

            if fm.get("youtube_url", "") != s.get("youtube_url", ""):
                errors.append(f"[{d['id']}.{side_key}] YouTube URL mismatch")
            if fm.get("substack_url", "") != s.get("substack_url", ""):
                errors.append(f"[{d['id']}.{side_key}] Substack URL mismatch")

            # Verify exact turn attribution and ensure not preceded by <!-- sponsor -->
            blocks = re.split(r"(?=<!-- sponsor -->|\*\*[^*\n]+\*\*\s*\(\d{2}:\d{2}:\d{2}\))", body)
            found_turn = False
            skip_sponsor = False
            for b in blocks:
                bs = b.strip()
                if not bs:
                    continue
                if bs.startswith("<!-- sponsor -->"):
                    skip_sponsor = True
                    continue
                m = TURN_RE.match(bs)
                if not m:
                    skip_sponsor = False
                    continue
                turn_spk, turn_ts = m.group(1).strip(), m.group(2).strip()
                turn_txt = re.sub(r"\s+", " ", bs[m.end():]).strip()
                if turn_ts == ts:
                    if skip_sponsor:
                        errors.append(f"[{d['id']}.{side_key}] Turn at {ts} is inside a <!-- sponsor --> block!")
                    if BAD_SPK.search(turn_spk):
                        errors.append(f"[{d['id']}.{side_key}] Transcript speaker at {ts} is invalid: {turn_spk}")
                    if turn_spk.lower() != guest.lower():
                        errors.append(f"[{d['id']}.{side_key}] Speaker mismatch: JSON='{guest}' vs transcript='{turn_spk}'")
                    if quote not in turn_txt:
                        errors.append(f"[{d['id']}.{side_key}] Quote NOT found verbatim inside {turn_spk} ({ts}) turn!")
                    found_turn = True
                    break
                skip_sponsor = False

            if not found_turn:
                errors.append(f"[{d['id']}.{side_key}] Timestamp {ts} not found in {slug}")

            if len(s.get("when_it_wins", [])) < 2:
                errors.append(f"[{d['id']}.{side_key}] Missing when_it_wins context rules")

    if errors:
        print(f"FAILED ({len(errors)} errors across {total_sides} debate sides):")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    print(f"PASSED 100%: {len(debates)} debates, {total_sides}/{total_sides} quotes exact-matched inside named guest turns, 0 sponsor hits, 0 unseparated speakers.")

if __name__ == "__main__":
    verify()
