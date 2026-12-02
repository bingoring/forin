import yaml, copy, sys
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools')
import verify_lesson_content as v
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d0=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
S={ # (si,ji): (en, words)
 (3,4):("Most of his doses are calculated from his weight, not his age.",['w-dose','w-calculate','w-weight']),
 (9,3):("The cream takes a while to start working.",['w-cream']),
 (10,4):("It also helps if your family tells us about any sudden confusion.",['w-sudden','w-confusion']),
 (12,4):("We'll keep checking your temperature throughout your surgery.",['w-check','w-temperature']),
 (15,4):("I'll stay with you while the surgeon explains everything.",['w-stay','w-surgeon','w-explain']),
 (16,4):("Here's the succinylcholine — I'll note the time you push it.",['w-push','w-note']),
 (17,3):("His labs and function scores are worse than the chart summary suggests.",['w-lab','w-score']),
 (18,4):("Once the bolus is in, I'll recheck his vitals right away.",['w-bolus','w-recheck','w-vital']),
 (20,4):("I'll grab the extra blankets and shut the isolette door.",['w-grab','w-blanket','w-shut','w-isolette']),
 (14,0):(None,['w-will']),
}
K={
 (16,0):("I'm ready to help with positive pressure and jaw thrust.",['w-ready','w-help','w-positive','w-pressure','w-jaw','w-thrust']),
 (17,2):("I want the whole team to weigh in on this plan.",['w-team','w-plan']),
}
def run(withK):
    d=copy.deepcopy(d0)
    ch=dict(S); 
    if withK: ch.update(K)
    for (si,ji),(en,ws) in ch.items():
        x=d['situations'][si]['sentences'][ji]
        if en: x['en']=en
        x['words']=ws
    # nuance word fixes
    for n in d['situations'][14]['nuance']:
        n['words']=[w for w in n['words'] if w!='w-living']
    used=set(w for s in d['situations'] for x in s['sentences'] for w in x['words'])
    bank={w['id']:w for w in d['words']}
    orphans=[i for i in bank if i not in used]
    print('withK' if withK else 'S only', 'orphans:', orphans)
    for si,s in enumerate(d['situations']):
        sw=set(w for x in s['sentences'] for w in x['words'])
        bad=[(n['kind'],w) for n in s['nuance'] for w in n['words'] if w not in sw]
        for x in s['sentences']:
            for w in x['words']:
                hw = 'living will' if w=='w-will' else bank[w]['en']
                if not v.word_appears(x['en'], hw): print('  word not in sentence', si, w, x['en'])
        if len(sw)<8 or bad: print('  sit',si,'distinct',len(sw),'V15',bad)
    print('  distinct per sit:', [len(set(w for x in s['sentences'] for w in x['words'])) for s in d['situations']])
run(False); run(True)
