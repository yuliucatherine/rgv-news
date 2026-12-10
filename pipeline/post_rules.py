"""Shared posting rules applied to every Shorts payload builder (publish/make_*_shorts.py) before it writes JSON.

Owner decisions:
- Dec 5: TikTok only on evening Shorts (18:20, 22:20 CT); checklist / landlord / lender / lease Shorts never go to TikTok.
- Dec 8: Instagram only on 12:20, 18:20 and 22:20 CT (Reels there averaged ~110 views; fewer, better slots).
- Dec 8: TikTok AI toggle off (isAigc false). The caption must still carry a clear AI disclosure in its first lines
  (TikTok accepts a caption disclosure in place of the toggle), so captions are: hook line, then the trust line.
  YouTube (isAiGeneratedContent) and Instagram (isAiGenerated) labels stay on.
- Dec 8: end captions on a question residents and investors can answer from their own experience
  (questions: optional {short_name: text}).
- Dec 10 (TikTok test): TikTok-native cuts (publish/make_tiktok_cuts.py) take TikTok slots listed in
  publish/tiktok_cuts.json; a regular Short scheduled into one of those slots drops TikTok automatically.
"""
import json, os
import trust_line

_CUTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "publish", "tiktok_cuts.json")


def tiktok_cut_slots():
    """Slots ('YYYY-MM-DDTHH:MM') already taken by a TikTok-native cut."""
    try: return {c["date"][:16] for c in json.load(open(_CUTS)).get("cuts", [])}
    except Exception: return set()

TIKTOK_HOURS = {18, 22}
IG_HOURS = {12, 18, 22}
NEVER_TIKTOK = ("checklist", "landlord", "lender", "lending", "lease")


def caption(title, text, question=None):
    """Hook line first, trust line second; optional question before the YouTube link."""
    body = trust_line.strip(text)
    if body.startswith(title): body = body[len(title):].lstrip()
    if question:
        marker = "\n\nWatch the full breakdown on YouTube:"
        body = body.replace(marker, f"\n\n{question}{marker}", 1) if marker in body else f"{body}\n\n{question}"
    return f"{title}\n\n{trust_line.TRUST_SHORT}\n\n{body}"


def apply(out, questions=None):
    questions = questions or {}
    taken = tiktok_cut_slots()
    for e in out:
        n = e["name"]
        hour = int(e["date"][11:13])
        yt, soc = e.get("youtube"), e.get("social")
        title = (yt or {}).get("youtubeData", {}).get("title") or (soc or {}).get("facebookData", {}).get("title")
        for p in (yt, soc):
            if p and p.get("text"): p["text"] = caption(title, p["text"], questions.get(n))
        if soc:
            nets = [x["network"] for x in soc["providers"]]
            if "tiktok" in nets and (hour not in TIKTOK_HOURS or any(k in n for k in NEVER_TIKTOK) or e["date"][:16] in taken):
                nets.remove("tiktok"); soc.pop("tiktokData", None)
            if "instagram" in nets and hour not in IG_HOURS:
                nets.remove("instagram"); soc.pop("instagramData", None)
            soc["providers"] = [{"network": x} for x in nets]
            if "tiktokData" in soc: soc["tiktokData"]["isAigc"] = False
    return out


def check_caption(text):
    """True if the AI disclosure sits in the first two paragraphs (what TikTok/Instagram show before 'more')."""
    paras = [p.strip() for p in text.strip().split("\n\n")]
    return trust_line.TRUST_SHORT in paras[:2]
