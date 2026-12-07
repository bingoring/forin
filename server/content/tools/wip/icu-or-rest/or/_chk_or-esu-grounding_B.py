import yaml, re, json, collections, sys
sys.path.insert(0,'../../..')
import verify_lesson_content as v
T='or-esu-grounding'
d=yaml.safe_load(open(f'{T}.B.yaml',encoding='utf-8'))
kinds=json.load(open(f'_kinds_{T}_B.json'))
cap=lambda st: 7 if v._KO_QUESTION_OR_NUMBER.match(st) else 5
where=collections.defaultdict(list)
bad=0; nolen=0; ff=[]
for i,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        ko=x['ko']; a=len(re.sub(r'\s','',ko))
        ls=[len(re.sub(r'\s','',o)) for o in x['distractorsKo']]
        for k,o in enumerate(x['distractorsKo']):
            if v.length_tell(ko,o): print('LEN',f'{i}.{j}.{k}',a,ls[k],o); bad+=1
            for st in v._ko_stems(o)-v._ko_stems(ko): where[st].append(f'{i}.{j}.{k}')
        if min(ls)>a: print('NOSHORT',f'{i}.{j}',a,ls); nolen+=1
        if kinds[f'{i}.{j}'][0]=='ff': ff.append(f'{i}.{j}')
print('len bad',bad,'no<=',nolen,'ff',len(ff),ff)
over={st:w for st,w in where.items() if len(w)>cap(st)}
for st,w in sorted(over.items(),key=lambda a:-len(a[1])): print('W19',st,len(w),w)
