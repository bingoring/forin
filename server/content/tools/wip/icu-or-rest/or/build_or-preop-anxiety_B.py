import yaml, random, glob, sys
W = "/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools/wip/icu-or-rest/or/"
base = yaml.safe_load(open(W + "base-or-preop-anxiety.yaml", encoding="utf-8"))
data = {}
for f in sorted(glob.glob(W + "add_or-preop-anxiety_B_[0-9].yaml")):
    data.update(yaml.safe_load(open(f, encoding="utf-8")))
orders = yaml.safe_load(open(W + "add_or-preop-anxiety_B_order.yaml", encoding="utf-8"))
n = sum(len(s["sentences"]) for s in base["situations"])
pos = [i % 4 for i in range(n)]
rnd = random.Random(20261130)
for _ in range(2000):
    rnd.shuffle(pos)
    if all(len(set(pos[i:i+4])) > 1 for i in range(n-3)) and all(not (pos[i]==pos[i+1]==pos[i+2]) for i in range(n-2)):
        break
k = 0
for si, sit in enumerate(base["situations"]):
    ents = data[si]
    assert len(ents) == len(sit["sentences"]), (si, len(ents))
    for s, e in zip(sit["sentences"], ents):
        s["tag"] = e["t"]; s["icon"] = e["i"]; s["why"] = e["w"]; s["decoy"] = e["d"]
        s["distractorsKo"] = list(e["k"])
        ans, wr = e["b"][0], e["b"][1:]
        opts = list(wr); opts.insert(pos[k], ans); k += 1
        s["blank"] = {"answer": ans, "options": [{"en": o} for o in opts]}
    o = orders[si]
    sit["order"] = {"tag": "대화 흐름", "icon": "compass", "ko": o["ko"], "why": o["why"], "lines": o["lines"]}
yaml.safe_dump(base, open(W + "or-preop-anxiety.B.yaml", "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=10000)
print("written", n)
