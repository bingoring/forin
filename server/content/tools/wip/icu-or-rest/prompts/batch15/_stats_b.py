"""저작 B·검토 B 결과의 모양을 센다: python3 _stats_b.py <파일.yaml> [...]
길이 규칙, 빈칸 정답 위치, 표지(정답 칸·오답 칸), 어미 계열, 카트·draw up 용어, why의 저작 메모, order 낱말 수."""
import collections, re, sys
import yaml

L = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
klen = lambda x: len(re.sub(r"\s", "", x))
MK = {"~면": r"[가-힣]면(?=[\s,.?!]|$)", "~ㄹ 때": r"[가-힣] 때(?=[\s,.?!]|에|는|$)", "~고 나": r"고 나(서|면)", "~ㄴ 뒤": r"[가-힣] 뒤(?=[\s,에]|$)",
      "전에": r"전에", "~려고": r"려고", "~수록": r"수록", "~해도": r"[가-힣]도 (?=[가-힣])", "~는데": r"는데", "안 ~": r"(?<![가-힣])안 ", "거의": r"거의", "아직": r"아직", "~지 않": r"지 않", "도록": r"도록", "부터": r"부터"}


def ending(x):
    x = x.rstrip(".?! ")
    if x.endswith(("니다", "니까")): return "합쇼"
    if x.endswith("시다"): return "청유"
    if x.endswith("세요"): return "하세요"
    if x.endswith("게요"): return "할게요"
    if x.endswith("까요"): return "할까요"
    if x.endswith("요"): return "해요"
    return x[-2:]


for f in sys.argv[1:]:
    d = yaml.load(open(f, encoding="utf-8"), Loader=L)
    S = [(i, j, se) for i, s in enumerate(d["situations"]) for j, se in enumerate(s["sentences"])]
    print("=====", f.split("/")[-1], "문장", len(S))
    print("오답 둘 다 정답보다 김:", [f"{i}.{j}" for i, j, s in S if min(map(klen, s["distractorsKo"])) > klen(s["ko"])])
    pos = collections.Counter(next((k for k, o in enumerate(s["blank"]["options"]) if (o if isinstance(o, str) else o["en"]) == s["blank"]["answer"]), None) for *_, s in S)
    print("빈칸 정답 위치:", dict(sorted(pos.items(), key=str)))
    a = collections.Counter(k for *_, s in S for k, r in MK.items() if re.search(r, s["ko"]))
    b = collections.Counter(k for *_, s in S for x in s["distractorsKo"] for k, r in MK.items() if re.search(r, x))
    print("표지(정답 칸/오답 칸, 오답은 칸 수가 두 배):", {k: (a[k], b[k]) for k in MK if a[k] or b[k]})
    both = [f"{i}.{j}" for i, j, s in S if all(ending(x) != ending(s["ko"]) for x in s["distractorsKo"])]
    print("오답 둘 다 정답과 어미가 다름:", len(both), both)
    dc = collections.Counter(s["decoy"] for *_, s in S)
    print("decoy 되풀이:", {k: v for k, v in dc.items() if v > 1})
    for i, s in enumerate(d["situations"]):
        for k, l in enumerate((s.get("order") or {}).get("lines", [])):
            if len(l["en"].split()) > 15: print("  order 15낱말 넘음", i, k + 1, l["en"])
    raw = open(f, encoding="utf-8").read()
    print("용어:", {w: raw.count(w) for w in ("코드 카트", "크래시 카트", "응급 카트", "notes에", "검토가")})
