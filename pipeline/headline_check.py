"""Headline check: on-screen hooks, titles and caption openers must not say more than the source did.
Built Nov 29, 2026 after Short s41 ("SPACEX WARNS IT COULD LEAVE" / "SpaceX warns it could leave Cameron County")
was read by viewers as SpaceX leaving the Valley. SpaceX had said it could send *future investment* elsewhere.
Earlier: s38 "TAX BREAK: DENIED" (the county declined to schedule a hearing; the city hearing was still pending).

Usage:
  python3 pipeline/headline_check.py --short episodes/<ep>/shorts/<name>.json     (on-screen hook lines)
  python3 pipeline/headline_check.py --payload publish/<file>.json                (titles + caption first sentence)
  python3 pipeline/headline_check.py --all                                         (every Short config + payload)
Exit 0 = PASS, 1 = FAIL.

Rule: if a headline uses a STRONG word, the episode's claims.md needs a row
  | hook:<short_name> | <the source's exact words, in quotes> -> why the headline says no more than that;
                        must mention each strong word used | headline-ok | <source with date> | <date checked> |
Otherwise rewrite the headline to the source's own words ("could send future investment elsewhere", "hearing
not scheduled", "vote due Dec 9"). A question mark does not make a misleading headline OK.
"""
import sys, os, re, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trust_line, post_rules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from accuracy_gate import load_claims

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STRONG = (r"leav(e|es|ing)|left|exit(s|ing)?|pull(s|ed|ing)? out|quit(s|ting)?|abandon\w*|cancel\w*|kill\w*|dead|"
          r"den(y|ied|ies)|reject\w*|ban(s|ned)?|froz(e|en)|freez\w*|halt\w*|shut(s|ting)? down|clos(es|ed|ing) (?:down|for good)|"
          r"collaps\w*|crash\w*|bust|destroy\w*|gone|crisis|disaster|threat\w*|warn(s|ed|ing)?|lose|loses|lost|"
          r"fail\w*|stuck|limbo|doom\w*|boom\w*|record|first[- ]ever|never|biggest|largest|highest|lowest|"
          r"all[- ]time|done deal|confirmed|approved|guarantee\w*|will (?:be|open|create|bring|cost)")
STRONG_RE = re.compile(r"\b(" + STRONG + r")\b", re.I)


def ep_of_short(name):
    hits = (glob.glob(os.path.join(ROOT, "episodes", "*", "shorts", name + ".json"))
            or glob.glob(os.path.join(ROOT, "episodes", "*", "tiktok", name + ".json")))   # TikTok-native cuts (Dec 11 fix)
    return (os.path.dirname(os.path.dirname(hits[0])), hits[0]) if hits else (None, None)


def check(name, texts, fails, notes):
    ep, _ = ep_of_short(name)
    claims = (load_claims(os.path.join(ep, "claims.md")) if ep else None) or {}
    rows = claims.get("hook:" + name, [])
    if any(r["status"].startswith("retired") for r in rows):
        notes.append(f"{name}: retired (deleted or never posted), skipped"); return
    ok_rows = [r for r in rows if r["status"].startswith("headline-ok")]
    for where, t in texts:
        words = sorted({m.group(0).lower() for m in STRONG_RE.finditer(t or "")})
        if not words: continue
        covered = " ".join(r["claim"].lower() for r in ok_rows)
        missing = [w for w in words if w not in covered]
        if missing:
            fails.append(f"{name} {where}: \"{t.strip()}\" uses {missing}; rewrite to the source's own words or add a "
                         f"'hook:{name}' headline-ok row quoting the source and covering those words")
        else:
            notes.append(f"{name} {where}: {words} signed off")


def short_texts(cfg):
    return [("on-screen hook", " ".join(h.replace("*", "") for h in cfg.get("hook", [])))]


def payload_items(path):
    d = json.load(open(path))
    if isinstance(d, dict) and isinstance(d.get("cuts"), list): return d["cuts"]   # publish/tiktok_cuts.json
    return d if isinstance(d, list) else [d]


def payload_texts(item):
    out = []
    for part in ("youtube", "social"):
        p = item.get(part) or {}
        yt = (p.get("youtubeData") or {}).get("title")
        if yt: out.append(("YouTube title", yt))
        fb = (p.get("facebookData") or {}).get("title")
        if fb: out.append(("Facebook title", fb))
        tt = (p.get("tiktokData") or {}).get("title")
        if tt: out.append(("TikTok title", tt))
        if p.get("text"): out.append(("caption opener", re.split(r"(?<=[.!?])\s", trust_line.strip(p["text"]), maxsplit=1)[0]))
    seen, uniq = set(), []
    for w, t in out:
        if (w, t) not in seen: seen.add((w, t)); uniq.append((w, t))
    return uniq


def main():
    fails, notes = [], []
    a = sys.argv[1:]
    shorts, payloads = [], []
    if "--short" in a: shorts.append(a[a.index("--short") + 1])
    if "--payload" in a: payloads.append(a[a.index("--payload") + 1])
    if "--all" in a:
        shorts += sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "shorts", "*.json")))
        payloads += sorted(p for p in glob.glob(os.path.join(ROOT, "publish", "*.json")) if "short" in os.path.basename(p))
    for s in shorts:
        cfg = json.load(open(s)); check(os.path.basename(s)[:-5], short_texts(cfg), fails, notes)
    for p in payloads:
        for item in payload_items(p):
            name = item.get("name")
            if name: check(name, payload_texts(item), fails, notes)
            if name and "--all" not in a and str(item.get("date", ""))[:10] >= trust_line.ROLLOUT:   # new payloads only   # owner Dec 7: caption opens with the AI/sources line
                for part in ("youtube", "social"):
                    t = ((item.get(part) or {}).get("text") or "").lstrip()
                    if t and not post_rules.check_caption(t):
                        fails.append(f"{name} ({part}): caption needs the trust line in its first two paragraphs (pipeline/post_rules.py)")
    print(f"HEADLINE CHECK {'PASS' if not fails else 'FAIL'} ({len(shorts)} Short configs, {len(payloads)} payload files)")
    for f in fails: print("FAIL", f)
    for n in notes: print("ok  ", n)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
