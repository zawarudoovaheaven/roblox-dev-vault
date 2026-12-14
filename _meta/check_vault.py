"""Vault checker: files vs manifest, frontmatter, links (broken / count / cross-folder / Up), orphans, length.
Usage: python check_vault.py [--verbose]"""
import csv, os, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERBOSE = "--verbose" in sys.argv
rows = list(csv.DictReader(open(os.path.join(ROOT, "_meta", "manifest.tsv"), encoding="utf-8"), delimiter="\t"))
man = {r["title"]: r for r in rows}
MOC_OF = {"01": "MOC_Luau_Core", "02": "MOC_Engine_DataModel", "03": "MOC_Networking_Security", "04": "MOC_UI_UX",
          "05": "MOC_Frameworks_Toolchain", "06": "MOC_Game_Systems", "07": "MOC_Performance",
          "08": "MOC_Monetization_Compliance", "09": "MOC_Resource_Hub"}
LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
FENCE = re.compile(r"```.*?```", re.S)
problems = defaultdict(list)
inbound = defaultdict(set)
stats = {"files": 0, "links": 0, "words": 0}

on_disk = {}
for folder in sorted(os.listdir(ROOT)):
    p = os.path.join(ROOT, folder)
    if not os.path.isdir(p) or folder.startswith((".", "_")): continue
    for f in os.listdir(p):
        if f.endswith(".md"): on_disk[f[:-3]] = folder
for t in on_disk:
    if t not in man: problems["not in manifest"].append(f"{on_disk[t]}/{t}")
    elif on_disk[t] != man[t]["folder"]: problems["wrong folder"].append(t)
for t in man:
    if t not in on_disk: problems["missing file"].append(t)

for t, folder in on_disk.items():
    if t not in man: continue
    text = open(os.path.join(ROOT, folder, t + ".md"), encoding="utf-8").read()
    stats["files"] += 1
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m: problems["no frontmatter"].append(t); continue
    fm, body = m.group(1), text[m.end():]
    for key in ("aliases:", "tags:", "type:", "last_updated:", "status:"):
        if key not in fm: problems[f"frontmatter lacks {key}"].append(t)
    if "- roblox-dev" not in fm: problems["no roblox-dev tag"].append(t)
    if not re.search(r"^\s+- [a-z0-9-]+/[a-z0-9-]+\s*$", fm, re.M): problems["no category/sub tag"].append(t)
    tm = re.search(r"^type:\s*(\S+)", fm, re.M)
    if not tm or tm.group(1) != man[t]["type"]: problems["type mismatch"].append(f"{t} ({tm.group(1) if tm else None} vs {man[t]['type']})")
    if not re.search(r"^status:\s*complete", fm, re.M): problems["status not complete"].append(t)
    if body.count("```") % 2: problems["unbalanced code fence"].append(t)
    prose = FENCE.sub("", body)
    targets = {x.strip() for x in LINK.findall(prose)}
    stats["links"] += len(targets)
    words = len(re.findall(r"\w+", body)); stats["words"] += words
    bad = sorted(x for x in targets if x not in man)
    if bad: problems["broken links"].append(f"{t}: {bad}")
    for x in targets:
        if x in man and x != t: inbound[x].add(t)
    if folder == "00_MOC": continue
    good = {x for x in targets if x in man and x != t}
    if not 8 <= len(good) <= 15: problems["link count outside 8-15"].append(f"{t}: {len(good)}")
    if sum(man[x]["folder"] != folder for x in good) < 2: problems["fewer than 2 cross-folder links"].append(t)
    if MOC_OF[folder[:2]] not in good: problems["no Up link to folder MOC"].append(t)
    if not 200 <= words <= 900: problems["length outside 200-900 words"].append(f"{t}: {words}")
    if man[t]["type"] in ("api", "code-pattern") and "```lua" not in body and "```luau" not in body:
        problems["api/code-pattern without Luau example"].append(t)

for t in on_disk:
    if t in man and t != "Roblox_Dev_Home":
        if not inbound[t]: problems["orphan (no inbound links)"].append(t)
        elif all(on_disk.get(s) == "00_MOC" for s in inbound[t]): problems["only MOC links in (weak)"].append(t)

print(f"notes checked: {stats['files']} / manifest {len(man)} | distinct links: {stats['links']} | words: {stats['words']}")
print(f"avg links/note: {stats['links']/max(stats['files'],1):.1f} | avg inbound: {sum(len(v) for v in inbound.values())/max(len(man),1):.1f}")
if not problems: print("ALL CHECKS PASSED")
for k, v in problems.items():
    print(f"\n[{k}] {len(v)}")
    for x in (v if VERBOSE else v[:12]): print("  ", x)
    if not VERBOSE and len(v) > 12: print(f"   ... {len(v)-12} more (--verbose)")
