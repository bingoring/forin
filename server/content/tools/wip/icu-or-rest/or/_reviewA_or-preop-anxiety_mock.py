import yaml,copy,sys
sys.path.insert(0,'/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools')
import verify_lesson_content as v
d0=yaml.safe_load(open('or-preop-anxiety.yaml'))
def run(applyK):
    d=copy.deepcopy(d0); S=d['situations']; bank={w['id']:w for w in d['words']}
    def setw(si,i,ws): S[si]['sentences'][i]['words']=ws
    def sete(si,i,en,ws): S[si]['sentences'][i]['en']=en; S[si]['sentences'][i]['words']=ws
    # word-level retags (결정 11)
    setw(3,0,['w-slow','w-breath','w-together','w-nose'])
    setw(3,5,['w-relax','w-more','w-breath'])
    setw(15,4,['w-relax','w-breath'])
    setw(18,4,['w-slow','w-breath'])
    setw(19,2,['w-slow','w-breath'])
    setw(2,2,['w-tell','w-feel']); setw(2,4,['w-hide','w-feel']); setw(8,3,['w-surgery','w-feel']); setw(17,0,['w-glad','w-tell','w-feel'])
    setw(10,0,['w-research']); setw(10,4,['w-cover','w-most','w-important','w-together','w-first'])
    setw(1,2,['w-update','w-change']); setw(14,4,['w-team','w-quickly','w-safely']); setw(20,0,['w-hear','w-much','w-carry'])
    setw(13,0,['w-bring','w-interpreter','w-understand','w-each','w-clearly'])  # each other merged, w-other removed
    setw(9,0,['w-need','w-pray'])  # w-course removed
    # non-KP sentence fixes
    sete(19,3,"It's okay to be scared — tell me what's scaring you.",['w-okay','w-scared','w-tell'])
    sete(18,3,"Breathing fast can make your fingers tingle.",['w-breathe','w-finger','w-tingle'])
    sete(13,3,"I'll explain everything, and the interpreter will tell you in your language.",['w-explain','w-interpreter','w-tell','w-language'])
    sete(7,3,"I can ask the anesthesia team to come talk with you about it.",['w-ask','w-anesthesia','w-team','w-talk'])
    sete(15,3,"You're not alone, and this will pass.",['w-alone','w-pass'])
    sete(0,4,"I'll be right here with you until we go back.",['w-back'])
    if applyK:
        sete(7,1,"Your anesthesia team can explain how they keep you safe.",['w-anesthesia','w-team','w-explain','w-keep','w-safe'])
        sete(7,2,"They're trained to help you wake up as smoothly as possible.",['w-train','w-help','w-wake','w-smoothly'])
        sete(4,2,"Once you're settled in recovery, we'll bring him to see you.",['w-recovery','w-bring'])
    # nuance words fixes
    for n in S[19]['nuance']:
        if n['kind']=='slider': n['words']=['w-beside','w-stay']
    used={}
    for si,s in enumerate(S):
        for i,x in enumerate(s['sentences']):
            for w in x['words']:
                if not v.word_appears(x['en'], bank[w]['en'] if w not in ('w-each',) else 'each other'):
                    print('  NOT APPEAR',si,i,w,x['en'])
                used.setdefault(w,[]).append(f'{si}.{i}')
    removed={'w-other','w-course'}
    orph=[w for w in bank if w not in used and w not in removed]
    print('orphans:',orph)
    for si,s in enumerate(S):
        ws=set(w for x in s['sentences'] for w in x['words'])
        bad=[(n['kind'],w) for n in s['nuance'] for w in n['words'] if w not in ws]
        print(si, len(ws), 'V15 miss' if bad else '', bad)
    # examples pointing at changed sentences
    allen={x['en'] for s in S for x in s['sentences']}
    print('examples not in sentences:',[ (w['id'],w['example']) for w in d['words'] if w['example'] not in allen and w['id'] not in orph and w['id'] not in removed])
print('==== K kept'); run(False)
print('==== K applied'); run(True)
