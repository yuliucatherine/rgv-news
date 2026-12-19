"""Fills description_template.md from demo/ep27/episode27_meta.json and the photos the timeline actually uses -> description.md"""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
TITLE = open(os.path.join(D, "title.txt")).read().strip() if os.path.exists(os.path.join(D, "title.txt")) else "TITLE"
meta = json.load(open("demo/ep27/episode27_meta.json"))
ch = "\n".join(f"{int(t // 60)}:{int(t % 60):02d} {name}" for t, name in meta["chapters"])
tl = json.load(open(os.path.join(D, "timeline.json")))
used = []
for b in tl["blocks"]:
    for v in b["visuals"]:
        bg = (v.get("card") or {}).get("bg")
        for p in (v.get("image", ""), bg if isinstance(bg, str) else ""):   # card backgrounds count too (Dec 9 refresh)
            if p and "/aerial/" not in p and not p.startswith("demo/") and p not in used: used.append(p)   # demo/ = our own Blender frames
cred = {}
for p in used:
    cj = os.path.join(os.path.dirname(p), "credits.json"); cred.update(json.load(open(cj)))
lines = []
for p in used:
    c = cred[os.path.splitext(os.path.basename(p))[0]]
    name = c.get("title") or c.get("place") or re.sub(r"\s*\(\d{6,}\)", "", os.path.splitext(c["file"])[0])
    ln = f"- {name}: {c['artist']}, {c['license']}"
    if ln not in lines: lines.append(ln)
NAMES = {"Crusade_Heavy_Industry": "Crusade - Heavy Industry"}
music = [NAMES.get(os.path.basename(s["track"])[:-4], os.path.basename(s["track"])[:-4].replace("_", " ")) for s in tl["music"]["segments"]]
music = list(dict.fromkeys(music))   # a track used twice is credited once
mus = ", ".join(f'"{m}"' for m in music[:-1]) + f' and "{music[-1]}"'
out = open(os.path.join(D, "description_template.md")).read().replace("{chapters}", ch).replace("{photos}", "\n".join(lines))
out = out.replace("{music}", mus).replace("{title}", TITLE)
open(os.path.join(D, "description.md"), "w").write(out)
print(out[:3000])
