import sys,re,yaml,collections
sys.path.insert(0,'../../..')
import verify_lesson_content as v
d=yaml.safe_load(open('or-position-injury.B.yaml',encoding='utf-8'))
occ=collections.defaultdict(list)
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        mine=v._ko_stems(x['ko'])
        for k,dk in enumerate(x['distractorsKo']):
            for st in v._ko_stems(dk)-mine: occ[st].append(f'{si}.{j}{"ab"[k]}')
want=int(sys.argv[1]) if len(sys.argv)>1 else 5
for st,l in sorted(occ.items(), key=lambda a:-len(a[1])):
    if len(l)>want: print(st,len(l),l)
