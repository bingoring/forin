import yaml, re, json, collections, sys
sys.path.insert(0,'../../..')
import verify_lesson_content as v
T='or-surgical-fire'
d=yaml.safe_load(open(f'{T}.B.yaml',encoding='utf-8'))
kinds=json.load(open(f'_kinds_{T}_B.json'))
ff=[]
bad=0
stems=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
pos=collections.Counter()
for i,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        ko=x['ko']
        for dk in x['distractorsKo']:
            if v.length_tell(ko,dk):
                a=len(re.sub(r'\s','',ko));b=len(re.sub(r'\s','',dk)); print('LEN',i,j,a,b,dk); bad+=1
            for st in v._ko_stems(dk)-v._ko_stems(ko): stems[st]+=1
        dec[x['decoy'].lower()]+=1
        a=x['blank']['answer']
        for k,o in enumerate(x['blank']['options']):
            if o['en']==a: pos[k]+=1
            else: bw[o['en'].lower()]+=1
        if kinds[f'{i}.{j}'][0]=='ff': ff.append(f'{i}.{j}')
print('len bad',bad)
print('ff',len(ff),ff)
print('stems>3',[(k,c) for k,c in stems.most_common(15)])
print('decoy dup',[(k,c) for k,c in dec.items() if c>1])
print('bw dup',[(k,c) for k,c in bw.items() if c>2])
print('pos',dict(pos))
