# 검토 B(or-induction-airway) 읽기용 압축 표: 문장마다 en/ko/오답 둘/why/빈칸(정답*)/청크+decoy, order 4줄
import yaml,sys,re,os
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-induction-airway.yaml')
out=sys.argv[2] if len(sys.argv)>2 else os.path.join(W,'_reviewB_or-induction-airway_compact.txt')
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-induction-airway'}
def ln(n): return len(re.sub(r'\s','',n))
L=[]
for si,s in enumerate(d['situations']):
    c=canon.get(s['title'],{}); p=c.get('persona',{})
    L.append(f"\n## S{si} {s['title']} | {c.get('role')} {p.get('name')}/{p.get('sub')}/{p.get('mood')} | {c.get('location')}")
    L.append(f"  tagline: {c.get('tagline')}")
    L.append(f"  KP: {c.get('keyPhrases')}")
    for j,x in enumerate(s['sentences']):
        dk=x['distractorsKo']; b=x['blank']
        ops=' / '.join(('*' if o['en']==b['answer'] else '')+o['en'] for o in b['options'])
        L.append(f"[{si}.{j}] {x['en']} || {x['ko']}({ln(x['ko'])}) <{x['tag']}|{x['icon']}>")
        L.append(f"   D1 {dk[0]}({ln(dk[0])}) | D2 {dk[1]}({ln(dk[1])})")
        L.append(f"   why: {x['why']}")
        L.append(f"   B: {ops}   || ch: {' / '.join(x['chunks'])}  decoy=<{x['decoy']}>")
    o=s['order']
    L.append(f"  ORDER {o['ko']} | why={o['why']}")
    for i,l in enumerate(o['lines']): L.append(f"   {i+1}. {l['en']} ({l.get('ko')}/{l.get('note')}/{l['icon']})")
open(out,'w').write('\n'.join(L)); print(len(L))
