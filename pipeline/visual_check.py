"""Visual variety check (owner, Dec 10, 2026): "use closer, more zoomed in maps instead of like always the high flyover.
try to be more creative and don't reuse anything too much."

Run on its own:  python3 pipeline/visual_check.py <episode_dir>
It also runs inside accuracy_gate.py (full-episode runs), so a FAIL here fails the gate.

Every map/3D clip needs a framing in publish/visual_ledger.json:
  "close" : street level (view <= ~1 km across; you can see roofs, cars, street names) - closeup_zoom.py, low orbits
  "mid"   : neighborhood scale (1-4 km)
  "wide"  : the high flyover / city or county scale (> 4 km)
plus a "style" (road_map, morning_orbit, golden_flyover, closeup_zoom, night, split_then_now, ...).
Files made by closeup_zoom.py (name contains "closeup") count as close automatically.

Rules for episodes not in LEGACY (Ep17 on):
  FAIL  more than 1 wide shot in the episode timeline
  FAIL  fewer than 2 close shots (street-level maps) in the episode timeline
  FAIL  any picture or clip used by another episode (photos too, not just animations)
  FAIL  more than 2 top-down satellite stills (assets/photos/*/aerial/*)
  FAIL  the same picture or clip used more than 2 times in the episode timeline
  FAIL  a Short hook (first block) on a wide shot or a top-down still
  FAIL  a map/3D clip with no framing in the ledger
  WARN  a Blender style also used in either of the previous 2 episodes (by folder modification order)
"""
import glob, json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "publish", "visual_ledger.json")
# Episodes made before this rule; checked for reporting only (their queued Shorts were already approved)
LEGACY = {"2026-11-13", "2026-11-spacex-starbase", "2026-12-border-trade", "2026-12-data-centers", "2026-12-edinburg-growth",
          "2026-12-energy-bets", "2026-12-fluidstack", "2026-12-madeira", "2026-12-mcallen-health", "2026-12-port-boom",
          "2026-12-rgv-housing", "2026-12-saronic-port-alpha", "2026-12-spi-coast", "2026-12-starbase-datacenter",
          "2026-12-valley-jobs", "2026-12-valley-roads", "2026-12-valley-trucking", "2026-12-valley-water"}
EXEMPT = ("headlines.mp4",)            # per-episode headline montages


def _walk(x, out):
    """Collect picture/clip paths from any visual spec (image, video, card bg)."""
    if isinstance(x, dict):
        for k in ("image", "video"):
            if isinstance(x.get(k), str): out.append(x[k])
        bg = x.get("bg")
        if isinstance(bg, str): out.append(bg)
        elif isinstance(bg, dict) and isinstance(bg.get("video"), str): out.append(bg["video"])
        for k, v in x.items():
            if k not in ("image", "video", "bg"): _walk(v, out)
    elif isinstance(x, list):
        for v in x: _walk(v, out)
    return out


_LEDGER_CACHE = None
def _same(p):
    """A stills folder or frame set logged with {"same_as": clip} counts as that clip."""
    global _LEDGER_CACHE
    if _LEDGER_CACHE is None: _LEDGER_CACHE = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    e = _LEDGER_CACHE.get(p) or _LEDGER_CACHE.get(p.rstrip("/") + "/")
    return e["same_as"] if e and e.get("same_as") else p


def assets(blocks, tl_blocks=None):
    out = []
    for b in blocks:
        if isinstance(b, int) and tl_blocks is not None and b < len(tl_blocks): b = tl_blocks[b]
        _walk(b if isinstance(b, dict) else {}, out)
    norm = []
    for p in out:
        if p.endswith(EXEMPT): continue
        if "/f0" in p and p.endswith(".png") and "/demo/" in "/" + p:   # raw Blender frame used as a still -> its clip folder
            p = os.path.dirname(p) + "/"
        norm.append(_same(p))
    return norm


def kind(p, ledger):
    if "closeup" in os.path.basename(p.rstrip("/")): return "close"
    if "/aerial/" in p: return "topdown"
    if "/ground/" in p: return "ground"
    e = ledger.get(p) or ledger.get(p.rstrip("/"))
    if e: return e.get("framing", "unknown")
    if p.endswith((".mp4", ".mov", "/")): return "unknown"
    return "other"


def check(ep):
    ep = os.path.abspath(ep); name = os.path.basename(ep)
    ledger = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    tl = json.load(open(os.path.join(ep, "timeline.json"))); tb = tl.get("blocks", [])
    mine = assets(tb)
    shorts = {os.path.basename(s)[:-5]: json.load(open(s)) for s in sorted(glob.glob(os.path.join(ep, "shorts", "s*.json")))}
    fails, warns = [], []
    strict = name not in LEGACY
    K = Counter(kind(p, ledger) for p in set(mine))
    if K["wide"] > 1: fails.append(f"{K['wide']} wide/high flyover shots (max 1): use a close-up zoom or low orbit instead")
    if K["close"] < 2: fails.append(f"{K['close']} close street-level maps (need 2+): pipeline/closeup_zoom.py or a low orbit (<= ~1 km view)")
    if K["topdown"] > 2: fails.append(f"{K['topdown']} top-down satellite stills (max 2)")
    for p, n in Counter(mine).items():
        if n > 2: fails.append(f"used {n} times in the episode (max 2): {p}")
    for p in sorted(set(mine)):
        if kind(p, ledger) == "unknown": fails.append(f"no framing for {p}: add it to publish/visual_ledger.json (close/mid/wide + style)")
    # cross-episode reuse, photos included
    owner = {}
    for otl in glob.glob(os.path.join(ROOT, "episodes", "*", "timeline.json")):
        oep = os.path.dirname(otl)
        if os.path.abspath(oep) == ep: continue
        try:
            ob = json.load(open(otl)).get("blocks", [])
            for p in assets(ob): owner.setdefault(p, os.path.basename(oep))
            for s in glob.glob(os.path.join(oep, "shorts", "s*.json")):
                for p in assets(json.load(open(s)).get("blocks", []), ob): owner.setdefault(p, os.path.basename(oep))
        except Exception:
            pass
    used = set(mine)
    for sc in shorts.values(): used |= set(assets(sc.get("blocks", []), tb))
    for p in sorted(used):
        if p in owner: fails.append(f"reused from another episode ({owner[p]}): {p}")
    # Short hooks
    for sn, sc in shorts.items():
        hook = assets(sc.get("blocks", [])[:1], tb)
        for p in hook:
            if kind(p, ledger) in ("wide", "topdown"): fails.append(f"{sn}: hook on a {kind(p, ledger)} shot ({p}); open close or on a ground photo")
    # Blender style variety vs the previous 2 episodes
    REQUIRED = {"closeup_zoom"}   # mandated every episode (Dec 10 rule): vary its grade/pins instead
    def sig(e): return (e["style"], e.get("palette") or e.get("grade") or "") if e.get("style") not in REQUIRED else None
    styles = {sig(ledger[p]) for p in set(mine) if p in ledger and ledger[p].get("style")} - {None}
    recent = sorted((d for d in glob.glob(os.path.join(ROOT, "episodes", "*")) if os.path.isdir(d) and os.path.abspath(d) != ep),
                    key=lambda d: os.path.getmtime(os.path.join(d, "timeline.json")) if os.path.exists(os.path.join(d, "timeline.json")) else 0)[-2:]
    for d in recent:
        try:
            ost = {sig(ledger[p]) for p in assets(json.load(open(os.path.join(d, "timeline.json"))).get("blocks", []))
                   if p in ledger and ledger[p].get("style")} - {None}
        except Exception:
            continue
        for s in styles & ost: warns.append(f"style '{s[0]} ({s[1]})' also used in {os.path.basename(d)}; pick another for variety")
    if not strict:
        warns = [f"(legacy, report only) {f}" for f in fails] + warns; fails = []
    return fails, warns, K


if __name__ == "__main__":
    f, w, K = check(sys.argv[1])
    print(f"VISUAL CHECK {sys.argv[1]}  {'FAIL' if f else 'PASS'}  framing: {dict(K)}")
    for x in f: print("FAIL", x)
    for x in w: print("WARN", x)
    sys.exit(1 if f else 0)
