import sys, yaml
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools')
import verify_lesson_content as v
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
sent={}
for si,s in enumerate(d['situations']):
    for ji,x in enumerate(s['sentences']):
        sent[x['en']]=(f'{si}.{ji}',x['ko'],x['words'])
for w in d['words']:
    ex=w['example']
    tag=''
    if ex in sent:
        k,ko,ws=sent[ex]
        if w['id'] not in ws: tag+=f' [example {k} but word not tagged there]'
        if ko!=w['exKo']: tag+=f' [exKo differs from sentence ko: {ko}]'
    else:
        tag+=' [example not a sentence]'
    if not v.word_appears(ex, w['en']): tag+=' [word not in example!]'
    if tag.strip(): print(w['id'], w['en'], '|', ex, '|', w['exKo'], tag)
# swap before[1] in options
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='swap':
            b=n['before']
            if b[1] not in n['options'] or b[1]==n['answer']: print('SWAP', si, b)
            if b[0] or b[2]: print('SWAP nonempty', si, b)
