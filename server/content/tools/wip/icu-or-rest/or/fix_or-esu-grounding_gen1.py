#!/usr/bin/env python3
"""or-esu-grounding 수정 — 데이터 1 생성: 검토 B 사본(_reviewB_or-esu-grounding_after.yaml)과 pre-fix의 차이
(문장 distractorsKo·blank·decoy, order 8장)를 fix_or-esu-grounding_data_1.yaml로 뽑는다(손으로 다시 쓰지 않으려고)."""
import yaml, os
H = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(H, n)
pre = yaml.safe_load(open(P('or-esu-grounding.pre-fix.yaml'), encoding='utf-8'))
aft = yaml.safe_load(open(P('_reviewB_or-esu-grounding_after.yaml'), encoding='utf-8'))
out = {'sentences': {}, 'order': {}}
other = []
for si, (a, b) in enumerate(zip(pre['situations'], aft['situations'])):
    for j, (x, y) in enumerate(zip(a['sentences'], b['sentences'])):
        ch = {}
        for k in ('distractorsKo', 'decoy', 'blank'):
            if x.get(k) != y.get(k):
                ch[k] = y[k]
        for k in set(x) | set(y):
            if k not in ('distractorsKo', 'decoy', 'blank') and x.get(k) != y.get(k):
                other.append((si, j, k))
        if ch:
            out['sentences'][f'{si}.{j}'] = ch
    if a['order'] != b['order']:
        oa, ob = a['order'], b['order']
        spec = {}
        if oa['why'] != ob['why']:
            spec['why'] = ob['why']
        lines = {}
        for li, (la, lb) in enumerate(zip(oa['lines'], ob['lines'])):
            if la != lb:
                lines[li] = lb
        spec['lines'] = lines
        out['order'][si] = spec
    for k in set(a) | set(b):
        if k not in ('sentences', 'order') and a.get(k) != b.get(k):
            other.append((si, 'sit', k))
assert not other, other
hdr = '# or-esu-grounding 수정 데이터 1 — 검토 B 사본 값(문장 distractorsKo·decoy·blank, order 8장). fix_or-esu-grounding_gen1.py가 생성.\n'
open(P('fix_or-esu-grounding_data_1.yaml'), 'w', encoding='utf-8').write(
    hdr + yaml.safe_dump(out, allow_unicode=True, sort_keys=True, width=1000))
print('sentences', len(out['sentences']), 'orders', len(out['order']))
