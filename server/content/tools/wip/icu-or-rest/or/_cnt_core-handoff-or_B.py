import yaml,re,collections,sys
sys.path.insert(0,'../../..')
import verify_lesson_content as v
d=yaml.safe_load(open('core-handoff-or.B.yaml',encoding='utf-8'))
c=collections.Counter(); where=collections.defaultdict(list)
pos=collections.Counter(); wr=collections.Counter(); dec=collections.Counter()
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        mine=v._ko_stems(x['ko'])
        for dk in x['distractorsKo']:
            for st in v._ko_stems(dk)-mine:
                c[st]+=1; where[st].append((si,j))
        b=x['blank']; pos[[o['en'] for o in b['options']].index(b['answer'])]+=1
        for o in b['options']:
            if o['en']!=b['answer']: wr[o['en']]+=1
        dec[x['decoy']]+=1
print('pos',sorted(pos.items()))
print('top stems',c.most_common(25))
print('wrong blanks>=3',[(k,n) for k,n in wr.items() if n>=3])
print('decoys>=2',[(k,n) for k,n in dec.items() if n>=2])
if len(sys.argv)>1:
    for st in sys.argv[1:]: print(st,where[st])
