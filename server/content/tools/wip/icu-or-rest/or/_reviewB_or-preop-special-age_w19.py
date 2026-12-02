# 오답 ko에만 나오는 낱말 — 검사기 W19와 같은 셈(한글 앞 두 음절)과 조사 뗀 어간 셈, 위치까지
# 사용: python3 _reviewB_or-preop-special-age_w19.py <yaml> [하한=4]
import yaml, re, sys, collections
d = yaml.safe_load(open(sys.argv[1])); lim = int(sys.argv[2]) if len(sys.argv) > 2 else 4
def st2(t): return {tok[:2] if len(tok) >= 2 else tok for tok in re.findall(r'[가-힣]+', t or '')}
JOSA = sorted(['에서는','에서도','으로는','으로도','까지','부터','에서','에는','에도','으로','이랑','하고','과','와','은','는','이','가','을','를','에','도','만','의','로','엔','께'], key=len, reverse=True)
def norm(tok):
    for j in JOSA:
        if tok.endswith(j) and len(tok) > len(j): return tok[:-len(j)]
    return tok
def toks(t): return {norm(x) for x in re.findall(r'[가-힣]+', t or '')}
c2 = collections.Counter(); w2 = collections.defaultdict(list)
cn = collections.Counter(); wn = collections.defaultdict(list)
for si, s in enumerate(d['situations']):
    for j, x in enumerate(s['sentences']):
        for k, dk in enumerate(x['distractorsKo']):
            for t in st2(dk) - st2(x['ko']): c2[t] += 1; w2[t].append(f'{si}.{j}/{k+1}')
            for t in toks(dk) - toks(x['ko']): cn[t] += 1; wn[t].append(f'{si}.{j}/{k+1}')
print('[검사기 셈 — 앞 두 음절]')
for t, c in c2.most_common():
    if c > lim: print(f'  {t} {c}: ' + ' '.join(w2[t]))
print('[조사 뗀 낱말]')
for t, c in cn.most_common():
    if c > lim: print(f'  {t} {c}: ' + ' '.join(wn[t]))
