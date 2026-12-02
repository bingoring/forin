import yaml, re
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
out=open(f'{W}/_reviewA_or-preop-special-age_nuance.txt','w')
def P(s): out.write(s+'\n')
for si,s in enumerate(d['situations']):
    P(f'##### {si} {s["title"]}')
    sw=set(w for x in s['sentences'] for w in x['words'])
    for n in s['nuance']:
        bad=[w for w in n['words'] if w not in sw]
        P(f"-- {n['kind']} words={n['words']} {'V15!'+str(bad) if bad else ''}")
        if n['kind']=='slider':
            P(f"   cue: {n['cue']}")
            for i,x in enumerate(n['scale']):
                P(f"   [{i}]{'*' if i==n['answerAt'] else ' '} ({len(x)}) {x}")
            P(f"   why: {n['why']}")
            P(f"   ex: {n.get('example')} / {n.get('exKo')}")
        elif n['kind']=='context':
            P(f"   word={n['word']} ko={n['ko']}")
            for i,sc in enumerate(n['scenes']):
                has = n['word'].lower() in sc['en'].lower()
                P(f"   [{i}] {'OK ' if sc['ok'] else 'BAD'} {'' if has else '(word missing!)'} {sc['who']} | {sc['icon']} | {sc['en']}")
                if not sc['ok']: P(f"        fix: {sc['fix']}")
            P(f"   why: {n['why']}")
        elif n['kind']=='swap':
            P(f"   who: {n['who']} icon={n['icon']}")
            b=n['before']
            P(f"   before: {b!r}")
            for o in n['options']:
                mark='*' if o==n['answer'] else ' '
                P(f"   {mark} {b[0]+o+b[2]}")
                P(f"        note: {n['notes'].get(o)}")
            P(f"   why: {n['why']}")
            P(f"   ko: {n['ko']}")
        else:
            P(str(n))
out.close()
from collections import Counter
print('slider answerAt', Counter(n['answerAt'] for s in d['situations'] for n in s['nuance'] if n['kind']=='slider'))
print('swap answer idx', Counter(n['options'].index(n['answer']) for s in d['situations'] for n in s['nuance'] if n['kind']=='swap'))
print('context bad idx', Counter([i for i,sc in enumerate(n['scenes']) if not sc['ok']][0] for s in d['situations'] for n in s['nuance'] if n['kind']=='context'))
# slider answer length rank
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='slider':
            ls=[len(x) for x in n['scale']]; a=ls[n['answerAt']]
            r='longest' if a==max(ls) and ls.count(a)==1 else ('shortest' if a==min(ls) and ls.count(a)==1 else 'mid/tie')
            print(si, ls, n['answerAt'], r)
