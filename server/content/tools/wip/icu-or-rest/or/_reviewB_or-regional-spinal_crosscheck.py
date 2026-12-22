# 검토 B(or-regional-spinal): 목록 md ↔ 사본 yaml 양방향 대조
#  (1) md의 새 값이 모두 사본에 같은 값으로 들어 있는가  (2) 원본과 달라진 사본의 B 필드가 모두 md에 있는가
#  (3) B 필드 밖(en·ko·chunks·words·goal·tag·icon·why, 상황 필드)은 원본과 같은가
import yaml,re,sys,os
W=os.path.dirname(os.path.abspath(__file__))
md=open(os.path.join(W,'fix-or-regional-spinal-B.md')).read().splitlines()
O=yaml.safe_load(open(os.path.join(W,'or-regional-spinal.yaml')))
A=yaml.safe_load(open(os.path.join(W,'_reviewB_or-regional-spinal_after.yaml')))
got={}  # (key, field) -> value
sit=None; key=None; pend=None
for ln in md:
    m=re.match(r'^### (\d+)\. ',ln)
    if m: sit=int(m.group(1)); key=None; continue
    m=re.match(r'^- \*\*(\d+\.\d+)\*\* ',ln)
    if m: key=m.group(1); continue
    if ln.startswith('- **order**'): key=f'{sit}.order'; continue
    m=re.match(r'^  - (오답1|오답2|빈칸|decoy|why) \[',ln)
    if m: pend=m.group(1); continue
    m=re.match(r'^    - 새 값: (.*)$',ln)
    if m and pend:
        v=m.group(1)
        if pend in ('오답1','오답2'):
            mm=re.fullmatch(r'\*\*"(.*)"\*\*',v); got[(key,pend)]=mm.group(1)
        elif pend=='빈칸':
            mm=re.fullmatch(r'answer `(.*?)` · (.*)',v); got[(key,'빈칸')]=(mm.group(1),mm.group(2).split(' / '))
        else:
            mm=re.fullmatch(r'`(.*)`',v); got[(key,pend)]=mm.group(1)
        pend=None; continue
    m=re.match(r'^  - (\d)줄 ".*" → \*\*"(.*)"\*\* \(ko: (.*?)(?:, note: (.*?), icon: (\w+))?\)$',ln)
    if m and key and key.endswith('order'):
        got[(key,f'line{m.group(1)}')]={'en':m.group(2),'ko':m.group(3),**({'note':m.group(4),'icon':m.group(5)} if m.group(4) else {})}; continue
    m=re.match(r'^  - why → (.*)$',ln)
    if m and key and key.endswith('order'): got[(key,'why')]=m.group(1); continue
bad=[]
# (1) md → 사본
for (k,f),v in got.items():
    si=int(k.split('.')[0]); s=A['situations'][si]
    if k.endswith('order'):
        if f=='why': cur=s['order']['why']
        else:
            l=s['order']['lines'][int(f[4:])-1]; cur={kk:l.get(kk) for kk in v}
    else:
        x=s['sentences'][int(k.split('.')[1])]
        cur={'오답1':lambda:x['distractorsKo'][0],'오답2':lambda:x['distractorsKo'][1],
             '빈칸':lambda:(x['blank']['answer'],[o['en'] for o in x['blank']['options']]),'decoy':lambda:x['decoy'],'why':lambda:x['why']}[f]()
    if cur!=v: bad.append(('md≠사본',k,f,v,cur))
# (2) 사본 변경 → md, (3) B 밖 필드 그대로
nchg=0
for si,(so,sa) in enumerate(zip(O['situations'],A['situations'])):
    for kk in so:
        if kk not in ('sentences','order') and so[kk]!=sa[kk]: bad.append(('상황 필드 바뀜',si,kk))
    for j,(xo,xa) in enumerate(zip(so['sentences'],sa['sentences'])):
        k=f'{si}.{j}'
        for kk in xo:
            if kk not in ('distractorsKo','blank','decoy','why') and xo[kk]!=xa[kk]: bad.append(('B 밖 필드 바뀜',k,kk))
        for i,f in enumerate(('오답1','오답2')):
            if xo['distractorsKo'][i]!=xa['distractorsKo'][i]:
                nchg+=1
                if got.get((k,f))!=xa['distractorsKo'][i]: bad.append(('사본 변경이 md에 없음',k,f,xa['distractorsKo'][i]))
        bo=(xo['blank']['answer'],[o['en'] for o in xo['blank']['options']]); ba=(xa['blank']['answer'],[o['en'] for o in xa['blank']['options']])
        if bo!=ba:
            nchg+=1
            if got.get((k,'빈칸'))!=ba: bad.append(('사본 변경이 md에 없음',k,'빈칸',ba))
        if xo['blank']!={**xa['blank'],'answer':xo['blank']['answer'],'options':xo['blank']['options']}: bad.append(('빈칸 다른 필드 바뀜',k))
        for f in ('decoy','why'):
            if xo[f]!=xa[f]:
                nchg+=1
                if got.get((k,f))!=xa[f]: bad.append(('사본 변경이 md에 없음',k,f,xa[f]))
    oo,oa=so['order'],sa['order']; k=f'{si}.order'
    for kk in oo:
        if kk not in ('lines','why') and oo[kk]!=oa[kk]: bad.append(('order 다른 필드 바뀜',k,kk))
    if oo['why']!=oa['why']:
        nchg+=1
        if got.get((k,'why'))!=oa['why']: bad.append(('사본 변경이 md에 없음',k,'why'))
    for li,(lo,la) in enumerate(zip(oo['lines'],oa['lines'])):
        if lo!=la:
            nchg+=1; v=got.get((k,f'line{li+1}'))
            if not v or any(la.get(f)!=v[f] for f in v): bad.append(('사본 변경이 md에 없음',k,li+1,la))
            for f in la:
                if la[f]!=lo.get(f) and (not v or f not in v): bad.append(('md에 없는 줄 필드 변경',k,li+1,f))
print(f'md 새 값 {len(got)}개 · 사본 변경 {nchg}개 · 불일치 {len(bad)}')
for b in bad: print('  ',b)
sys.exit(1 if bad else 0)
