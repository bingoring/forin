import sys, yaml
sys.path.insert(0,'/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools')
from verify_lesson_content import assembles_to, min_chunks_for, meaningful_chunks, dangling_chunks, word_appears
for en,ch in [("I need you to step back out of the sterile zone.",["I","need you","to step back","out of the sterile zone","."])]:
    print(ch, assembles_to(ch,en), meaningful_chunks(ch), min_chunks_for(en), dangling_chunks(ch) or 'ok')
# KP 대안 모의 반영(하나씩)
def check(name, s, j, en, words, nuance_fix=None):
    d=yaml.safe_load(open('or-sterile-field.yaml')); S=d['situations']
    S[s]['sentences'][j]['en']=en; S[s]['sentences'][j]['words']=words
    if nuance_fix: nuance_fix(S[s])
    miss=[w for w in words if not word_appears(en,{x['id']:x for x in d['words']}[w]['en'])]
    ws=set(w for t in S[s]['sentences'] for w in t['words'])
    v15=[(n['kind'],w) for n in S[s]['nuance'] for w in n.get('words',[]) if w not in ws]
    used=set(w for x in S for t in x['sentences'] for w in t['words'])
    orph=[w['id'] for w in d['words'] if w['id'] not in used]
    print(f"{name}: V3={len(ws)} V15={v15 or 'ok'} orphans={orph} word_appears-miss={miss}")
check('K1 11.1',11,1,"Only the front from chest to table level stays sterile.",['w-front','w-chest','w-table','w-level','w-stay','w-sterile'])
check('K2 10.1',10,1,"Please keep as far from the drapes as you can.",['w-keep','w-drape'])
check('K4 2.1',2,1,"Place it on the sterile field without touching the edge.",['w-sterile','w-field','w-touch','w-edge'])
def dropOnto(sit):
    for n in sit['nuance']:
        if n['kind']=='pair': n['words'].remove('w-onto')
check('K4 2.1 + pair2 words에서 w-onto 빼기',2,1,"Place it on the sterile field without touching the edge.",['w-sterile','w-field','w-touch','w-edge'],dropOnto)
check('K6 7.2',7,2,"Let's treat that section as contaminated.",['w-treat','w-section','w-contaminate'])
