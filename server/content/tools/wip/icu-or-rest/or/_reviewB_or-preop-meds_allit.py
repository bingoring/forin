# 빈칸 선택지 넷이 같은 첫 글자(1~2자)로 시작하는 것 — 소리만 닮은 보기
import yaml,sys,collections
f=sys.argv[1] if len(sys.argv)>1 else '_reviewB_or-preop-meds_after.yaml'
d=yaml.safe_load(open(f))
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        ops=[o['en'].lower() for o in x['blank']['options']]
        for n in (2,1):
            c=collections.Counter(o[:n] for o in ops); k,v=c.most_common(1)[0]
            if v>=3 and (n==2 or v==4): print(f'{si}.{j} [{n}자 {k}×{v}]',' / '.join(ops)); break
