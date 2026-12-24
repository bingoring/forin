# 읽기용 압축 표: en | ko | 오답1 | 오답2 / why / 빈칸 / decoy·chunks / order
import yaml,sys,re,os
W=os.path.dirname(os.path.abspath(__file__))
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-pacu-emergence.yaml')
d=yaml.safe_load(open(f)); R=[int(a) for a in sys.argv[2:4]] or [0,99]
ln=lambda n: len(re.sub(r'\s','',n))
for si,s in enumerate(d['situations']):
    if not R[0]<=si<=R[1]: continue
    print(f"\n## {si} {s['title']}")
    for j,x in enumerate(s['sentences']):
        a,b=x['distractorsKo']
        print(f"[{si}.{j}] {x['en']} | {x['ko']}({ln(x['ko'])}) | {a}({ln(a)}) | {b}({ln(b)})")
        print(f"   why: {x['why']}  <{x['tag']}/{x['icon']}>")
        print(f"   B: {x['blank']['answer']} :: {' / '.join(o['en'] for o in x['blank']['options'])}   D: <{x['decoy']}>   C: {' / '.join(x['chunks'])}")
    o=s['order']; print(f"  ORDER {o['ko']} | {o['why']}")
    for i,l in enumerate(o['lines']): print(f"   {i+1}. {l['en']} | {l.get('ko')} | {l.get('note')} | {l['icon']}")
