# 세기: python3 _reviewB_core-handoff-or_stats.py <yaml> before|after
import yaml,sys,re,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from importlib import import_module
T=import_module('_reviewB_core-handoff-or_tags')
f=sys.argv[1]; which=sys.argv[2]
d=yaml.safe_load(open(f)); TAG=T.BEFORE if which=='before' else T.AFTER
def ln(s): return len(re.sub(r'\s','',s))
REQ=re.compile(r'(세요|시다|게요|\?)\.?$')   # 정답 ko가 요청·제안·약속·질문
ff=[];ff_req=[]
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'
        if TAG[k]=='FF':
            ff.append(k)
            if REQ.search(x['ko']): ff_req.append(k)
print(f'오답 둘 다 사실문: {len(ff)} ({" ".join(ff)})')
print(f'  그중 정답이 요청·제안·약속·질문: {len(ff_req)} ({" ".join(ff_req)})')
c=collections.Counter(ch for v in TAG.values() for ch in v)
print('칸 모양:',dict(sorted(c.items())))
MARK={
 '~려고/~려면': r'려고|려면',
 '~기 전에': r'기 전에|기 전엔',
 '~러(하러·으러)': r'(하러|으러|대조하러) ',
 '목적 ~게(확인하게·되읽게)': r'(확인하게|되읽게|보게|듣게) ',
 '관형절 앞 단계(~할 X를)': r'(확인할|대조할|적을|남길|넣을|기록할|맞춰 볼|채울) [가-힣]+(를|을)',
 '먼저/부터': r'먼저|부터',
 '조건 ~면': r'[가-힣]면 ',
 '~도록': r'도록',
}
for m,r in MARK.items():
    kk=0;dd=[]
    for si,s in enumerate(d['situations']):
        for j,x in enumerate(s['sentences']):
            if re.search(r,x['ko']): kk+=1
            for t in x['distractorsKo']:
                if re.search(r,t) and not re.search(r,x['ko']): dd.append(f'{si}.{j}')
    print(f'  표지 {m}: 오답에만 {len(dd)}칸 / 정답 ko {kk}문장  {" ".join(dd)}')
both_long=[f'{si}.{j}' for si,s in enumerate(d['situations']) for j,x in enumerate(s['sentences']) if min(ln(t) for t in x['distractorsKo'])>ln(x['ko'])]
print('오답 둘 다 정답보다 긴 문장:',len(both_long),' '.join(both_long))
pos=collections.Counter(); bw=collections.Counter(); dw=collections.Counter()
for s in d['situations']:
    for x in s['sentences']:
        ops=[o['en'] for o in x['blank']['options']]; pos[ops.index(x['blank']['answer'])]+=1
        for o in ops:
            if o!=x['blank']['answer']: bw[o]+=1
        dw[x['decoy']]+=1
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in range(4)])
print('빈칸 오답 최다:',bw.most_common(3),'· 3회인 것',sum(1 for v in bw.values() if v==3))
print('decoy 최다:',dw.most_common(2))
# W19(앞 두 음절) 상위
def stems(t): return set(tok[:2] if len(tok)>=2 else tok for tok in re.findall(r'[가-힣]+',t or ''))
w=collections.Counter()
for s in d['situations']:
    for x in s['sentences']:
        mine=stems(x['ko'])
        for dk in x['distractorsKo']:
            for st in stems(dk)-mine: w[st]+=1
print('W19 앞 두 음절 상위 8:',w.most_common(8))
# 조사 떼고 활용형 묶어 셈
JOSA=sorted(['에서는','에서도','으로는','으로도','까지','부터','에서','에는','에도','으로','이라고','라고','하고','과','와','은','는','이','가','을','를','에','도','만','의','로','께','처럼'],key=len,reverse=True)
LEMMA=[(r'^(봐|보고|볼|보도록|본|보면|봤|보세)','보다'),(r'^(확인)','확인'),(r'^(기록)','기록'),(r'^(말해|말하|말할|말씀|말한)','말하다'),
 (r'^(적어|적을|적혀|적기|적는|적었)','적다'),(r'^(주세|줘요|줄게|주고)','주다'),(r'^(알려|알릴|알리)','알리다'),(r'^(되읽)','되읽다'),
 (r'^(꺼내)','꺼내다'),(r'^(띄워|띄웁)','띄우다'),(r'^(찾아|찾는|찾을)','찾다'),(r'^(펴|펼)','펴다'),(r'^(남겨|남길|남아|남기)','남기다/남다'),
 (r'^(지켜)','지키다/지켜보다'),(r'^(있어|있고|있으|있나|있는)','있다'),(r'^(해요|해야|하세|하는|할게|했어)','하다'),(r'^(전에|전)$','전')]
def norm(tok):
    for j in JOSA:
        if tok.endswith(j) and len(tok)>len(j): tok=tok[:-len(j)]; break
    for r,l in LEMMA:
        if re.match(r,tok): return l
    return tok
lm=collections.Counter()
for s in d['situations']:
    for x in s['sentences']:
        mine={norm(t) for t in re.findall(r'[가-힣]+',x['ko'])}
        for dk in x['distractorsKo']:
            for l in {norm(t) for t in re.findall(r'[가-힣]+',dk)}-mine: lm[l]+=1
print('조사 떼고 활용형 묶은 상위 8:',lm.most_common(8))
