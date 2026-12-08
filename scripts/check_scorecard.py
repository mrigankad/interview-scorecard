#!/usr/bin/env python3
"""Lint an interview scorecard, in JSON or Markdown: every competency is
covered by an interview, one interview per competency group, 3 to 5 questions
per interview with a "good looks like" anchor, a 1 to 4 scale with anchors,
debrief rules that score before discussion, and no questions on topics the
law or fair-hiring practice rules out.

Usage:
    python check_scorecard.py scorecard.json
    python check_scorecard.py scorecard.md

JSON keys:
    role          job title
    scale         {"1": anchor, "2": anchor, "3": anchor, "4": anchor}
    competencies  [{"id", "group", "name"}]
    interviews    [{"name", "group", "covers": [ids],
                    "questions": [{"text", "competency", "good_looks_like"}]}]
    debrief       list of rules

Markdown form (same content):
    # Scorecard: <role>
    ## Scale            then "- 1: anchor" lines for 1 to 4
    ## Competencies     then "- id | group | name" lines
    ## Interview: <name> | <group>
    Covers: id, id
    ### Question: <text>
    Competency: id
    Good looks like: <text>
    ## Debrief          then "- rule" lines

Score: OK counts 1, WARN counts 0.5, FAIL counts 0, over all checks.
Exit code is always 0. Output is OK, WARN and FAIL lines plus a score.
"""
import argparse
import json
import re

MIN_QUESTIONS = 3
MAX_QUESTIONS = 5
MIN_ANCHOR_CHARS = 15
MIN_GOOD_CHARS = 25

# Topics a structured interview must not ask about. FAIL on any hit.
DENY = {
    "age": r"\b(age|aged|how old|years old|date of birth|birth year|young|old enough)\b",
    "family or marital status": r"\b(married|marriage|marital|spouse|husband|wife|children|kids|childcare|pregnan\w*|maternity|paternity|family plans)\b",
    "religion or caste": r"\b(religio\w*|church|mosque|temple|gurdwara|caste|prayer)\b",
    "ethnicity, origin or nationality": r"\b(ethnic\w*|racial|nationality|where are you from|where were you born|mother tongue)\b",
    "health or disability": r"\b(disabilit\w*|medical condition|health condition|mental health|chronic illness)\b",
    "political views": r"\b(political|politics|party affiliation|who did you vote)\b",
    "sexual orientation or gender identity": r"\b(sexual orientation|gender identity|transgender|gay|lesbian)\b",
    "criminal record": r"\b(criminal record|arrested|convicted)\b",
}
# Personal topics that are legal in some places but out of scope for the
# interview. WARN on any hit.
PERSONAL = {
    "personal finances": r"\b(current salary|salary history|previous salary|debts?|loans?|savings)\b",
    "home address or living situation": r"\b(where do you live|home address|living situation)\b",
}
VAGUE_ANCHORS = {"good", "bad", "ok", "fine", "strong", "weak", "great", "poor", "yes", "no"}


def from_markdown(text):
    data = {"role": "", "scale": {}, "competencies": [], "interviews": [], "debrief": []}
    section = None
    current = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("# "):
            m = re.match(r"#\s*Scorecard:\s*(.*)", line)
            data["role"] = m.group(1).strip() if m else line[2:].strip()
            continue
        if line.startswith("## "):
            head = line[3:].strip()
            if head.lower().startswith("interview:"):
                section = "interview"
                name, _, group = head[len("interview:"):].partition("|")
                current = {"name": name.strip(), "group": group.strip(), "covers": [], "questions": []}
                data["interviews"].append(current)
            else:
                section = head.lower()
                current = None
            continue
        if line.startswith("### ") and section == "interview" and current is not None:
            text_q = re.sub(r"^Question:\s*", "", line[4:].strip(), flags=re.I)
            current["questions"].append({"text": text_q, "competency": "", "good_looks_like": ""})
            continue
        if section == "scale" and line.startswith("- "):
            m = re.match(r"-\s*(\d+):\s*(.*)", line)
            if m:
                data["scale"][m.group(1)] = m.group(2).strip()
        elif section == "competencies" and line.startswith("- "):
            parts = [p.strip() for p in line[2:].split("|")]
            if len(parts) == 3:
                data["competencies"].append({"id": parts[0], "group": parts[1], "name": parts[2]})
            else:
                data["competencies"].append({"id": parts[0], "group": "", "name": ""})
        elif section == "debrief" and line.startswith("- "):
            data["debrief"].append(line[2:].strip())
        elif section == "interview" and current is not None:
            if line.lower().startswith("covers:"):
                current["covers"] = [c.strip() for c in line.split(":", 1)[1].split(",") if c.strip()]
            elif line.lower().startswith("competency:") and current["questions"]:
                current["questions"][-1]["competency"] = line.split(":", 1)[1].strip()
            elif line.lower().startswith("good looks like:") and current["questions"]:
                current["questions"][-1]["good_looks_like"] = line.split(":", 1)[1].strip()
    return data


def scan_strings(obj, path="$"):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from scan_strings(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from scan_strings(v, f"{path}[{i}]")


def lint(data, raw_text=None):
    rows = []

    def add(status, msg):
        rows.append((status, msg))

    if not isinstance(data, dict):
        add("FAIL", "scorecard must be an object")
        return rows

    role = data.get("role")
    add("OK" if isinstance(role, str) and role.strip() else "WARN",
        "role is named" if role else "role is missing")

    # Scale.
    scale = data.get("scale") or {}
    if not isinstance(scale, dict) or sorted(scale.keys()) != ["1", "2", "3", "4"]:
        add("FAIL", "scale must have exactly the points 1, 2, 3 and 4")
    else:
        empty = [k for k, v in scale.items() if not isinstance(v, str) or not v.strip()]
        short = [k for k, v in scale.items() if isinstance(v, str) and 0 < len(v.strip()) < MIN_ANCHOR_CHARS]
        if empty:
            add("FAIL", f"scale points without an anchor: {empty}")
        elif short:
            add("WARN", f"scale anchors too short to judge by: {short}")
        else:
            add("OK", "scale 1 to 4 has an anchor for every point")
        texts = [v.strip().lower() for v in scale.values() if isinstance(v, str)]
        if len(set(texts)) < len(texts):
            add("WARN", "two scale points share the same anchor text")

    # Competencies.
    comps = data.get("competencies")
    if not isinstance(comps, list) or not comps:
        add("FAIL", "competencies must be a non-empty list")
        comps = []
    ids = [c.get("id") for c in comps if isinstance(c, dict)]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        add("FAIL", f"duplicate competency ids: {dup}")
    incomplete = [c.get("id", "?") for c in comps if not isinstance(c, dict) or not c.get("group") or not c.get("name")]
    if incomplete:
        add("FAIL", f"competencies missing a group or name: {incomplete}")
    elif comps:
        add("OK", f"{len(comps)} competencies, each with a group and a name")
    group_of = {c.get("id"): c.get("group") for c in comps if isinstance(c, dict)}
    groups = sorted({g for g in group_of.values() if g})

    # Interviews and coverage.
    interviews = data.get("interviews")
    if not isinstance(interviews, list) or not interviews:
        add("FAIL", "interviews must be a non-empty list")
        interviews = []
    covered = set()
    per_group = {}
    q_total = q_bad = 0
    for iv in interviews:
        if not isinstance(iv, dict):
            add("FAIL", "an interview is not an object")
            continue
        name = iv.get("name") or "unnamed interview"
        covers = iv.get("covers") or []
        covered.update(covers)
        unknown = [c for c in covers if c not in group_of]
        if unknown:
            add("FAIL", f"{name}: covers unknown competencies {unknown}")
        iv_groups = {group_of[c] for c in covers if c in group_of}
        if len(iv_groups) > 1:
            add("WARN", f"{name}: covers competencies from {len(iv_groups)} groups; split it")
        for c in covers:
            if c in group_of:
                per_group.setdefault(group_of[c], set()).add(name)
        qs = iv.get("questions") or []
        if not MIN_QUESTIONS <= len(qs) <= MAX_QUESTIONS:
            add("FAIL", f"{name}: {len(qs)} questions; the rule is {MIN_QUESTIONS} to {MAX_QUESTIONS}")
        for qi, q in enumerate(qs, start=1):
            q_total += 1
            if not isinstance(q, dict):
                q_bad += 1
                add("FAIL", f"{name}: question {qi} is not an object")
                continue
            if not (isinstance(q.get("text"), str) and q["text"].strip()):
                q_bad += 1
                add("FAIL", f"{name}: question {qi} has no text")
            good = q.get("good_looks_like")
            if not isinstance(good, str) or not good.strip():
                q_bad += 1
                add("FAIL", f"{name}: question {qi} has no 'good looks like' anchor")
            elif len(good.strip()) < MIN_GOOD_CHARS or good.strip().lower() in VAGUE_ANCHORS:
                add("WARN", f"{name}: question {qi} anchor is too vague to score against")
            if q.get("competency") not in covers:
                q_bad += 1
                add("FAIL", f"{name}: question {qi} tests '{q.get('competency')}', which the interview does not cover")

    if q_total and not q_bad:
        add("OK", f"{q_total} questions, each with text and a good-looks-like anchor")

    uncovered = [c for c in ids if c and c not in covered]
    if uncovered:
        add("FAIL", f"competencies with no interview: {uncovered}")
    elif ids:
        add("OK", "every competency is covered by an interview")

    for g in groups:
        n = len(per_group.get(g, set()))
        if n == 0:
            add("FAIL", f"competency group '{g}' has no interview")
        elif n > 1:
            add("WARN", f"competency group '{g}' has {n} interviews; the rule is one per group")
        else:
            add("OK", f"competency group '{g}' has one interview")

    # Debrief.
    debrief = data.get("debrief")
    if not isinstance(debrief, list) or not debrief:
        add("WARN", "no debrief rules; add that interviewers score before the debrief")
    else:
        text = " ".join(str(x).lower() for x in debrief)
        if re.search(r"score\w*", text) and re.search(r"before", text):
            add("OK", "debrief rules say scores come before discussion")
        else:
            add("FAIL", "debrief rules must say interviewers score before the debrief discussion")

    # Deny list over every string in the scorecard.
    if raw_text is not None:
        pairs = [(f"line {n}", ln) for n, ln in enumerate(raw_text.splitlines(), start=1)]
    else:
        pairs = list(scan_strings(data))
    hits_fail, hits_warn = [], []
    for where, s in pairs:
        for label, pat in DENY.items():
            if re.search(pat, s, flags=re.I):
                hits_fail.append(f"{label} at {where}")
        for label, pat in PERSONAL.items():
            if re.search(pat, s, flags=re.I):
                hits_warn.append(f"{label} at {where}")
    if hits_fail:
        for h in hits_fail[:6]:
            add("FAIL", f"off-limits topic: {h}")
    else:
        add("OK", "no off-limits topics found")
    for h in hits_warn[:6]:
        add("WARN", f"personal topic, check it is needed: {h}")

    return rows


def score(rows):
    if not rows:
        return 0
    ok = sum(1 for s, _ in rows if s == "OK")
    warn = sum(1 for s, _ in rows if s == "WARN")
    return round(100 * (ok + 0.5 * warn) / len(rows))


def main():
    ap = argparse.ArgumentParser(description="Lint an interview scorecard (JSON or Markdown).")
    ap.add_argument("scorecard", help="path to the scorecard .json or .md file")
    args = ap.parse_args()
    try:
        with open(args.scorecard, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        print(f"Could not read {args.scorecard}: {exc}")
        print("Score: 0/100")
        return 0

    raw = None
    if args.scorecard.lower().endswith(".md"):
        data = from_markdown(text)
        raw = text
    else:
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            print(f"Could not parse {args.scorecard} as JSON: {exc.msg}")
            print("Score: 0/100")
            return 0

    rows = lint(data, raw)
    print(f"Scorecard check: {args.scorecard}")
    print()
    for status, msg in rows:
        print(f"[{status:<4}] {msg}")
    ok = sum(1 for s, _ in rows if s == "OK")
    warn = sum(1 for s, _ in rows if s == "WARN")
    fail = sum(1 for s, _ in rows if s == "FAIL")
    print()
    print(f"OK {ok}  WARN {warn}  FAIL {fail}  of {len(rows)} checks")
    print(f"Score: {score(rows)}/100")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
