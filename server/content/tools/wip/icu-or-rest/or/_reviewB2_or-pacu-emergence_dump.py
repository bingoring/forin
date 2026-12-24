# B2 점검용 표: 상황별로 tagline, 문장(원본/사본), 빈칸 네 줄, decoy 자리마다, order 이웃 교환
import yaml, sys
from pathlib import Path
H=Path(__file__).parent
o=yaml.safe_load(open(H/'or-pacu-emergence.yaml')); a=yaml.safe_load(open(H/(sys.argv[2] if len(sys.argv)>2 else '_reviewB_or-pacu-emergence_after.yaml')))
seed={ (s['situation'],s['field']):s for s in yaml.safe_load(open(H/'../../kp-2026-12-22b/or/seed-or-pacu-emergence.yaml'))}
import json
canon=yaml.safe_load(open(H/'../../../../nurse/topics/or.yaml'))
def find(x,out):
    if isinstance(x,dict):
        if x.get('theme')=='or-pacu-emergence': out.append(x)
        for v in x.values(): find(v,out)
    elif isinstance(x,list):
        for v in x: find(v,out)
tp=[];find(canon,tp)
KP={(2,2),(6,2),(8,2),(9,2),(11,2),(16,0),(18,0),(18,1),(20,1)}
def situs(y): return y['situations'] if 'situations' in y else y['themes'][0]['situations']
import re
def key(y): 
    return y
so,sa=situs(o),situs(a)
KD={tuple(map(int,x['sentence'].split('.'))):x for x in yaml.safe_load(open(H/'../../kp-2026-12-22b/or/kpdata-or-pacu-emergence.yaml'))}
cnt=dict(new=0,kept=0,kp_kept=0,blank=0,decoy=0,order=0)
rng=sys.argv[1] if len(sys.argv)>1 else '0-20'
lo,hi=(map(int,rng.split('-')) if '-' in rng else (int(rng),int(rng)))
for i in range(lo,hi+1):
    A,O=sa[i],so[i]
    p=tp[i] if i<len(tp) else {}
    tag=seed.get((i,'tagline'),{}).get('new') or p.get('tagline')
    print(f"\n######## {i}. {A['title']} | persona {seed.get((i,'persona.sub'),{}).get('new') or (p.get('persona') or {}).get('sub')} | TAG: {tag}")
    for j,(s,t) in enumerate(zip(A['sentences'],O['sentences'])):
        k='  [KP교체]' if (i,j) in KP else ''
        print(f"\n== {i}.{j}{k} tag={s.get('tag')} icon={s.get('icon')}")
        print('  EN ',s['en'],'' if s['en']==t['en'] else '   <<옛 '+t['en'])
        print('  KO ',s['ko'],'' if s['ko']==t['ko'] else '   <<옛 '+t['ko'])
        nk=KD.get((i,j))
        if nk and nk['kind']=='en': print('  ★새EN ',nk['en'],'| ★새KO ',nk['ko'])
        if (i,j) in KP: cnt['kp_kept']+=2
        else:
            cnt['blank']+=4; cnt['decoy']+=len([c for c in (nk['chunks'] if nk else s['chunks']) if re.search(r'\w',c)])
            for n in (0,1): cnt['new' if s['distractorsKo'][n]!=t['distractorsKo'][n] else 'kept']+=1
        if (i,j) in KP:
            print('  (v46 값은 교체 단계 몫)'); continue
        for n in (0,1):
            m='NEW' if s['distractorsKo'][n]!=t['distractorsKo'][n] else 'old'
            print(f"  X{n+1}[{m}] {s['distractorsKo'][n]}"+(f"   <<옛 {t['distractorsKo'][n]}" if m=='NEW' else ''))
        print('  WHY',s['why'])
        b=s['blank']; ans=b['answer']; opts=[x['en'] for x in b['options']]
        ob=[x['en'] for x in t['blank']['options']]
        print(f"  BL ans={ans} pos={opts.index(ans)+1} opts={opts}"+('' if opts==ob else f"   <<옛 {ob}"))
        for x in opts:
            if x!=ans: print('     -',re.sub(r'(?<![\w])'+re.escape(ans)+r'(?![\w])',x,s['en'],count=1))
        ch=[c for c in (nk['chunks'] if nk and nk['kind']=='chunks' else s['chunks']) if re.search(r'\w',c)]
        print(f"  DC {s['decoy']!r}"+('' if s['decoy']==t['decoy'] else f"   <<옛 {t['decoy']!r}"),' chunks',ch)
        for n in range(len(ch)):
            print('     ~',' '.join(ch[:n]+['['+s['decoy']+']']+ch[n+1:]))
    print('\n-- NUANCE')
    for q in A['nuance']: print('   ',q['kind'],json.dumps({k:v for k,v in q.items() if k!='kind'},ensure_ascii=False)[:1200])
    cnt['order']+=1
    od=A['order']; print('\n-- ORDER',od.get('tag'),'|',od.get('icon'),'|',od['ko'],'| WHY',od['why'], '' if od==O['order'] else '(changed)')
    for n,l in enumerate(od['lines']): print(f"   {n+1}. {l['en']} | {l.get('ko')} | {l.get('note')} | {l['icon']} | {len(l['en'].replace('—',' ').split())}w")

print('\n세기',cnt)
