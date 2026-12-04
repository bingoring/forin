import yaml,sys,collections
sys.path.insert(0,'../../..')
import verify_lesson_content as v
d=yaml.safe_load(open('or-surgical-fire.B.yaml'))
cap=lambda st: 7 if v._KO_QUESTION_OR_NUMBER.match(st) else 5
where=collections.defaultdict(list)
for i,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        mine=v._ko_stems(x['ko'])
        for k,dk in enumerate(x['distractorsKo']):
            for st in v._ko_stems(dk)-mine: where[st].append(f'{i}.{j}.{k}')
over={st:w for st,w in where.items() if len(w)>cap(st)}
for st,w in sorted(over.items(),key=lambda a:-len(a[1])): print(st,len(w),w)
print('--- near cap (==5)')
print([ (st,len(w)) for st,w in where.items() if len(w)==cap(st)])
