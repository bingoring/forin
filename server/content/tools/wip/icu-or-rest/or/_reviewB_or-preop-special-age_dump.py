# B 검토 덤프 — or-preop-special-age: 문장 전수(en|ko|오답 둘|why|tag/icon), 빈칸 네 줄, decoy 자리마다, order 인접 교환
# 사용: python3 _reviewB_or-preop-special-age_dump.py <yaml> <out.txt>
import yaml, sys, re, json
f = sys.argv[1]; out = open(sys.argv[2], 'w')
d = yaml.safe_load(open(f))
inj = json.load(open('in-or-preop-special-age.json'))
kp = {}
for s in inj['situations']:
    kp[s['title']] = set(s.get('keyPhrases') or [])
def ln(s): return len(re.sub(r'\s', '', s))
def p(*a): print(*a, file=out)
def wb(en, ans, opt):
    return re.sub(r'(?<![A-Za-z])' + re.escape(ans) + r'(?![A-Za-z])', '[' + opt + ']', en, count=1)
for si, s in enumerate(d['situations']):
    p(f'\n######## S{si} {s["title"]}')
    for j, x in enumerate(s['sentences']):
        k = f'{si}.{j}'
        flag = ' (KP)' if x['en'] in kp.get(s['title'], set()) else ''
        p(f'\n== {k}{flag} g{x["goal"]} [{x.get("tag")}|{x.get("icon")}] {x["en"]}')
        p(f'   ko: {x["ko"]} ({ln(x["ko"])})')
        for t in x['distractorsKo']:
            p(f'   d : {t} ({ln(t)})')
        p(f'   why: {x["why"]}')
        p(f'   chunks: {" / ".join(x["chunks"])}')
        dc = x['decoy']
        p(f'   decoy: {dc}')
        for ci, c in enumerate(x['chunks']):
            if c in '.?!,': continue
            ch = list(x['chunks']); ch[ci] = dc
            p(f'      @{ci}: {" ".join(ch)}')
        b = x['blank']
        p(f'   blank ans={b["answer"]} pos={[o["en"] for o in b["options"]].index(b["answer"])+1}')
        for o in b['options']:
            mark = '*' if o['en'] == b['answer'] else ' '
            p(f'     {mark} {wb(x["en"], b["answer"], o["en"])}')
    o = s['order']
    p(f'\n  ORDER S{si} ko={o["ko"]} tag={o.get("tag")} icon={o.get("icon")}')
    p(f'   why: {o["why"]}')
    L = o['lines']
    for i, l in enumerate(L):
        p(f'   {i+1}. {l["en"]} | {l.get("ko")} | {l.get("note")} | {l["icon"]}')
    for a in range(3):
        sw = list(L); sw[a], sw[a+1] = sw[a+1], sw[a]
        p(f'   swap {a+1}<->{a+2}: ' + ' / '.join(z['en'] for z in sw))
out.close()
