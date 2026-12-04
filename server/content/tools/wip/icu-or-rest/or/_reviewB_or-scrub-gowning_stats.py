# or-scrub-gowning B 검토 — 세기 (원본/사본)
# 사용: python3 _reviewB_or-scrub-gowning_stats.py [yaml] [BEFORE|AFTER]
import yaml,re,collections,sys,os,json,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-scrub-gowning.yaml')
which=sys.argv[2] if len(sys.argv)>2 else 'BEFORE'
d=yaml.safe_load(open(f))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
canon={c['title']:c for c in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if c.get('theme')=='or-scrub-gowning'}
if which=='BEFORE':
    SH=importlib.import_module('_reviewB_or-scrub-gowning_tags').BEFORE
else:
    SH=json.load(open(os.path.join(W,'_reviewB_or-scrub-gowning_proposal.json')))['AFTER']
def typ(t):
    s=t.strip()
    if s.endswith('?'): return '질문'
    s=s.rstrip('.!').strip()
    if re.search(r'(게요|께요)$',s): return '약속'
    if re.search(r'(세요|주세요|마세요)$',s): return '지시'
    if re.search(r'(시다|읍시다|봅시다)$',s): return '제안'
    return '서술'
def fam(t):
    t=t.strip().rstrip('.?!').strip()
    if re.search(r'(답|랍)니다$',t): return '답니다/랍니다'
    if t.endswith('니다'): return '~니다'
    if t.endswith('죠'): return '~죠'
    if t.endswith('거든요'): return '~거든요'
    if t.endswith('요'): return '~요'
    return 'other'
POLICY=re.compile(r'정책|설명서|직원 건강팀|지침|규정|프로토콜은 정해진')
SIZE=re.compile(r'두꺼운|얇은|(?<![가-힣])긴 |짧은|더 큰|큰 장갑|큰 것|작은 것|더 작은|지시제|크기|사이즈|길이')
PERSONA_KO={'순회간호사':r'순회간호사','스크럽테크':r'스크럽\s?테크','정형외과 스크럽테크':r'스크럽\s?테크','선임 스크럽테크':r'스크럽\s?테크','신규 스크럽테크':r'스크럽\s?테크',
            '신규 순회간호사':r'순회간호사','선임 순회간호사':r'순회간호사','신규 간호사':r'신규 간호사','동료 간호사':r'동료 간호사','이송 직원':r'이송'}
PERSONA_EN={'순회간호사':r'circulat','신규 순회간호사':r'circulat','선임 순회간호사':r'circulat','스크럽테크':r'scrub tech','정형외과 스크럽테크':r'scrub tech','선임 스크럽테크':r'scrub tech','신규 스크럽테크':r'scrub tech','신규 간호사':r'new nurse','동료 간호사':r'\bnurse\b','이송 직원':r'transport'}
TC=collections.Counter();TD=collections.Counter();nomatch=[];pos=collections.Counter()
endC=collections.Counter();endD=collections.Counter()
ry_ko=[];ry_d=[];pol=[];size=[];third=[];thirdo=[]
for si,s in enumerate(d['situations']):
    sub=canon[s['title']]['persona']['sub']
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; ko=x['ko']
        tc=typ(ko); TC[tc]+=1; endC[fam(ko)]+=1
        tds=[typ(t) for t in x['distractorsKo']]
        for t in tds: TD[t]+=1
        if tc not in tds: nomatch.append(f'{k}({tc})')
        ops=[o['en'] for o in x['blank']['options']]; pos[ops.index(x['blank']['answer'])+1]+=1
        if re.search(r'려고|려면',ko): ry_ko.append(k)
        for i,t in enumerate(x['distractorsKo']):
            kk=f'{k}{"ab"[i]}'
            endD[fam(t)]+=1
            if re.search(r'려고|려면',t): ry_d.append(kk)
            if POLICY.search(t) and not POLICY.search(ko): pol.append(f'{kk} {t}')
            m=SIZE.search(t)
            if m and m.group(0).strip() not in ko: size.append(f'{kk} {t}')
            rx=PERSONA_KO.get(sub)
            if rx and re.search(rx,t) and not re.search(rx,ko): third.append(f'{kk} [{sub}] {t}')
    rx=PERSONA_EN.get(sub)
    for i,l in enumerate(s['order']['lines']):
        if rx and re.search(rx,l['en'],re.I): thirdo.append(f'S{si}.{i+1} [{sub}] {l["en"]}')
        if PERSONA_KO.get(sub) and re.search(PERSONA_KO[sub],l.get('ko','')): thirdo.append(f'S{si}.{i+1} ko [{sub}] {l["ko"]}')
ff=sorted([k for k,v in SH.items() if v=='FF'],key=lambda k:tuple(map(int,k.split('.'))))
print('문장',sum(TC.values()))
print('오답 둘 다 사실문(FF):',len(ff)); print('   ',' '.join(ff))
print('칸 모양:',dict(collections.Counter(c for v in SH.values() for c in v)))
print('정답 문장 유형',dict(TC)); print('오답 칸 유형',dict(TD))
print('정답 유형과 같은 오답이 하나도 없는 문장',len(nomatch)); print('   ',' '.join(nomatch))
print('정답 어미',dict(endC),' 오답 어미',dict(endD))
print('~려고/려면: 정답',ry_ko,' 오답',ry_d)
print('정책 사실문(오답에만):',len(pol)); [print('   ',p) for p in pol]
print('크기·두께·길이·종류 틀(오답에만):',len(size)); [print('   ',p) for p in size]
print('대화 상대 3인칭(오답):',len(third)); [print('   ',p) for p in third]
print('대화 상대 3인칭(order):',len(thirdo)); [print('   ',p) for p in thirdo]
print('빈칸 정답 위치',dict(sorted(pos.items())))
dc=collections.Counter();
for s in d['situations']:
    for x in s['sentences']:
        for w in re.findall(r'[a-z]+',x['decoy'].lower()):
            if w not in ('the','a','an','to','and','of','for','my','your','it','is','or','me','we','i','this','that','s','so','can','let'): dc[w]+=1
print('decoy 낱말 3회 이상',[(w,c) for w,c in dc.most_common() if c>=3])
bw=collections.Counter()
for s in d['situations']:
    for x in s['sentences']:
        for o in x['blank']['options']:
            if o['en']!=x['blank']['answer']: bw[o['en']]+=1
print('빈칸 오답 3회 이상',[(w,c) for w,c in bw.most_common() if c>=3])
