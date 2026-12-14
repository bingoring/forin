# -*- coding: utf-8 -*-
"""검토 A(or-regional-spinal): slider 정답이 가장 긴 보기인 비율(W20) — 지금과 N 반영 뒤."""
import re
import yaml

HERE = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools/wip/icu-or-rest/or'
D = yaml.safe_load(open(f'{HERE}/or-regional-spinal.yaml', encoding='utf-8'))
src = open(f'{HERE}/_reviewA_or-regional-spinal_alt.py', encoding='utf-8').read()
start = src.index('SL = {') + 5
depth = 0
for k in range(start, len(src)):
    if src[k] == '{':
        depth += 1
    elif src[k] == '}':
        depth -= 1
        if depth == 0:
            end = k + 1
            break
SL = eval(src[start:end])


def stat(cards):
    longest = 0
    for i, (scale, at) in cards.items():
        L = [len(x) for x in scale]
        if L[at] == max(L):
            longest += 1
    return longest, len(cards)


now = {}
for i, s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind'] == 'slider':
            now[i] = (n['scale'], n['answerAt'])
print('keys in SL:', sorted(SL.keys()) if isinstance(SL, dict) else type(SL))
after = dict(now)
for key, val in SL.items():
    i = int(re.findall(r'\d+', str(key))[0])
    if isinstance(val, dict):
        scale = val.get('scale', now[i][0])
        at = val.get('answerAt', now[i][1])
    else:
        scale, at = val[0], val[1]
    after[i] = (scale, at)
print('now   answer-longest', stat(now))
print('after answer-longest', stat(after))
for i in sorted(after):
    sc, at = after[i]
    L = [len(x) for x in sc]
    print(i, at, L, 'LONGEST' if L[at] == max(L) else '')
