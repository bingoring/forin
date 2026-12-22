#!/usr/bin/env python3
"""Self-audit numbers for or-anaphylaxis half B. Pass -d to dump ko | d1 | d2."""
import os, re, sys, collections
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "../../.."))
sys.path.insert(0, TOOLS)
import verify_lesson_content as v

doc = yaml.safe_load(open(os.path.join(HERE, "or-anaphylaxis.B.yaml"), encoding="utf-8"))
forms = {}
for i in (1, 2, 3):
    for a in yaml.safe_load(open(os.path.join(HERE, f"add_or-anaphylaxis_B_{i}.yaml"), encoding="utf-8")):
        forms[a["title"]] = [(r[4][0], r[5][0]) for r in a["s"]]

L = lambda s: len(re.sub(r"\s", "", s))
MARK = {"~면": r"면(?=[\s,?.]|$)", "~ㄹ 때": r"[을할갈볼될릴킬일길] 때", "~고 나서": r"고 나서", "~ㄴ 뒤": r"[ㄴ-힣] 뒤",
        "~기 전에": r"기 전", "~ㄹ수록": r"수록", "~해도": r"[해아어여져도]도(?=[\s,?.])", "~는데": r"는데", "안": r"(^| )안 ", "거의": r"거의", "아직": r"아직",
        "부터": r"부터", "~도록": r"도록", "~며": r"[가-힣]며(?=[ ,])", "~려고": r"려고", "~게(목적)": r"[하되좋]게 ", "ㄹ+명사": r"(?:쓸|할|될|올|볼|갈|줄|설|실을|붙일|적을|넣을|뽑을|걸|받을|바꿀) (?!수)[가-힣]+"}


def family(s):
    q = s.rstrip().endswith("?")
    s = s.rstrip(" .?!")
    if s.endswith("시다"): return "합시다"
    if s.endswith("까요") or (q and s.endswith("나요")): return "질문"
    if s.endswith("세요"): return "하세요"
    if s.endswith("니다"): return "합쇼"
    if s.endswith("요"): return "해요"
    return "?"


ans_c, dis_c = collections.Counter(), collections.Counter()
allfact, short_bad, fam_bad, lens = [], [], [], []
pos, decoy, wrong, ko_only, fc = (collections.Counter() for _ in range(5))
for si, sit in enumerate(doc["situations"]):
    for k, s in enumerate(sit["sentences"]):
        at = f"{si}.{k}"
        ko, ds = s["ko"], s["distractorsKo"]
        if "-d" in sys.argv:
            print(at, forms[sit["title"]][k], L(ko), [L(d) for d in ds], ko, "|", ds[0], "|", ds[1])
        for name, rx in MARK.items():
            ans_c[name] += len(re.findall(rx, ko))
            for d in ds:
                dis_c[name] += len(re.findall(rx, d))
        fs = forms[sit["title"]][k]
        fc.update(fs)
        if fs == ("F", "F"): allfact.append(at)
        if min(map(L, ds)) > L(ko): short_bad.append((at, L(ko), [L(d) for d in ds]))
        for d in ds:
            if v.length_tell(ko, d): lens.append((at, L(ko), d, L(d)))
            if family(d) != family(ko): fam_bad.append((at, family(ko), family(d), d))
            for st in v._ko_stems(d) - v._ko_stems(ko):
                ko_only[st] += 1
        opts = [o["en"] for o in s["blank"]["options"]]
        ans = s["blank"]["answer"]
        pos[opts.index(ans)] += 1
        wrong.update(o for o in opts if o != ans)
        decoy[s["decoy"]] += 1
        assert len(re.findall(r"(?<![\w-])" + re.escape(ans) + r"(?![\w-])", s["en"])) == 1, (at, ans)
    lines = sit["order"]["lines"]
    for l in lines:
        if len(l["en"].split()) > 15: print("long order line", si, l["en"])

print("forms", dict(fc))
print("both fact", len(allfact), allfact)
print("no-short", len(short_bad), short_bad)
print("len tell", len(lens), lens)
print("family mismatch", len(fam_bad), fam_bad)
print("markers ans/dis", {k: (ans_c[k], dis_c[k]) for k in MARK})
print("blank pos", sorted(pos.items()))
print("decoy>1", [x for x in decoy.most_common() if x[1] > 1])
print("wrong>2", [x for x in wrong.most_common() if x[1] > 2])
print("ko-only top", ko_only.most_common(25))
