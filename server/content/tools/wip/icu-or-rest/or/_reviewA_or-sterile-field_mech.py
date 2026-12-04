import yaml, itertools, re
d=yaml.safe_load(open('or-sterile-field.yaml'))
W=d['words']
BL=['chick','lush','bar','booze','drunk','beer','wine','sex','nude','porn','ass','tit','cock','dick','cum','fag','gay','nig','negr','jap','chink','spic','kike','slut','whore','bitch','damn','hell','shit','piss','fuck','crap','kill','gun','rape','dead','die','coffin','grave','drug','weed','pot','dope','crack','meth','heroin','bomb','nazi','retard','homo','hoe','pimp','sin','devil','satan','corpse','tomb','funeral','suicide','stab','shoot','bum','butt','poo','pee','fart','vomit','puke','sick','slave','gook','wop','dyke','tranny','queer','cheat','steal','grub','lair','beast','boss','pole','pit','mine','strip','lust','kiss']
print('== decoyChips 전부')
for w in W:
    chips=[c for g in w['chips'] for c in g]
    print(f"{w['id']:20} chips={chips} decoy={w['decoyChips']}")
print('\n== 금칙어 포함 조각·조합(1~3조각 순열)')
for w in W:
    chips=[c for g in w['chips'] for c in g]; pool=chips+w['decoyChips']
    hits=set()
    for r in (1,2,3):
        for p in itertools.permutations(pool,r):
            s=''.join(p).lower()
            for b in BL:
                if s==b or (r==1 and b==s): hits.add((s,b))
            if r>1:
                for b in BL:
                    if s==b: hits.add((s,b))
    for x in w['decoyChips']:
        for b in BL:
            if b in x.lower() and len(b)>=3: hits.add((x,b))
    if hits: print(w['id'],sorted(hits))
print('\n== decoy로 정답 철자를 다른 경로로 만드는 조합')
for w in W:
    chips=[c for g in w['chips'] for c in g]; ans=''.join(chips).lower().replace(' ','')
    pool=chips+w['decoyChips']
    for r in range(1,len(pool)+1):
        for p in itertools.permutations(pool,r):
            if ''.join(p).lower().replace(' ','')==ans and any(x in w['decoyChips'] for x in p):
                print('!!',w['id'],p)
print('\n== cue에 ko 낱말 되풀이 / 정답 영어 노출')
for w in W:
    ko=w['ko']; cue=w['cue']
    toks=[t for t in re.split(r'[ ,()·]+',ko) if len(t)>=2]
    rep=[t for t in toks if t in cue]
    eng=w['en'].lower() in cue.lower()
    if rep or eng: print(f"{w['id']:18} ko={ko} | cue={cue} | 되풀이={rep} 영어노출={eng}")
print('\n== slider 정답 길이')
dist={0:0,1:0,2:0}; lens=[]
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='slider':
            L=[len(x) for x in n['scale']]; a=n['answerAt']; dist[a]+=1
            mx=max(L); mn=min(L)
            tag='혼자가장김' if L[a]==mx and L.count(mx)==1 else '동률가장김' if L[a]==mx else '혼자가장짧음' if L[a]==mn and L.count(mn)==1 else '동률가장짧음' if L[a]==mn else '가운데'
            lens.append((si,L,a,tag))
for x in lens: print(x)
print('answerAt',dist)
from collections import Counter
print(Counter(t for *_,t in lens))
print('\n== swap 정답 칸, context 어색 장면 위치')
sw=Counter(); cx=Counter()
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='swap': sw[n['options'].index(n['answer'])]+=1
        if n['kind']=='context': cx[[sc['ok'] for sc in n['scenes']].index(False)]+=1
print('swap',dict(sw),'context',dict(cx))
