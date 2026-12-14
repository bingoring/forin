# -*- coding: utf-8 -*-
"""검토 A(or-regional-spinal): 뉘앙스 카드 정답에 카드 words가 나오는가(지금·고친 뒤)."""
import sys
import yaml
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools')
import verify_lesson_content as V

HERE = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools/wip/icu-or-rest/or'
D = yaml.safe_load(open(f'{HERE}/or-regional-spinal.yaml', encoding='utf-8'))
W = {w['id']: w for w in D['words']}
src = open(f'{HERE}/_reviewA_or-regional-spinal_alt.py', encoding='utf-8').read()
s0 = src.index('SL = {') + 5
depth = 0
for k in range(s0, len(src)):
    if src[k] == '{':
        depth += 1
    elif src[k] == '}':
        depth -= 1
        if depth == 0:
            SL = eval(src[s0:k + 1])
            break
NEW_SWAP = {20: "I hear you — the anesthesiologist will explain the switch, and I'm right here."}


def hits(text, wids):
    return [w for w in wids if V.word_appears(text, W[w]['en'])]


for kind in ('slider', 'swap'):
    none_now, none_after = [], []
    for i, s in enumerate(D['situations']):
        for n in s['nuance']:
            if n['kind'] != kind:
                continue
            if kind == 'slider':
                ans = n['scale'][n['answerAt']]
                new = SL[i][0][SL[i][1]] if i in SL else ans
            else:
                ans = n['answer']
                new = NEW_SWAP.get(i, ans)
            h0, h1 = hits(ans, n['words']), hits(new, n['words'])
            if not h0:
                none_now.append(i)
            if not h1:
                none_after.append(i)
            print(kind, i, 'now', h0, '| after', h1)
    print(kind, 'NO WORD now:', none_now, 'after:', none_after)
