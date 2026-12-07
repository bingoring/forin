# 검토 B 전수 표(or-positioning): en|ko|오답1|오답2, why, 빈칸 네 줄, decoy를 청크 자리마다, order 인접 교환
import yaml,sys,re,json,os
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-positioning.yaml')
out=sys.argv[2] if len(sys.argv)>2 else os.path.join(W,'_reviewB_or-positioning_table.txt')
d=yaml.safe_load(open(f))
canon=[x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-positioning']
cmap={c['title']:c for c in canon}
kinds=json.load(open(os.path.join(W,'_kinds_or-positioning_B.json')))
L=[]
def ln(n): return len(re.sub(r'\s','',n))
for si,s in enumerate(d['situations']):
    c=cmap.get(s['title'],{})
    p=c.get('persona',{})
    L.append(f"\n######## S{si} {s['title']} | role={c.get('role')} persona={p.get('name')}/{p.get('sub')}/{p.get('mood')} acuity={c.get('acuity')}")
    L.append(f"   tagline: {c.get('tagline')} | brief: {c.get('brief')}")
    L.append(f"   keyPhrases: {c.get('keyPhrases')}")
    for j,x in enumerate(s['sentences']):
        ko=x['ko']; dk=x['distractorsKo']; k=f'{si}.{j}'
        kd=kinds.get(k,['?','?'])
        L.append(f"[{k}] {x['en']}  || {ko} ({ln(ko)})  tag={x['tag']} icon={x['icon']}  kind={''.join(kd)}")
        L.append(f"     D1: {dk[0]} ({ln(dk[0])})")
        L.append(f"     D2: {dk[1]} ({ln(dk[1])})")
        L.append(f"     why: {x['why']}")
        b=x['blank']; a=b['answer']
        m=re.search(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',x['en'])
        pre,post=x['en'][:m.start()],x['en'][m.end():]
        for o in b['options']:
            mk='*' if o['en']==a else ' '
            L.append(f"     B{mk} {pre}[{o['en']}]{post}")
        ch=x['chunks']
        L.append(f"     chunks: {' / '.join(ch)}   decoy=<{x['decoy']}>")
        for kk in range(len(ch)):
            if ch[kk] in '.?!,': continue
            t=ch[:kk]+[x['decoy'].upper()]+ch[kk+1:]
            L.append(f"       ~{kk}: {' '.join(t)}")
    o=s['order']
    L.append(f"  ORDER ko={o['ko']} | tag={o.get('tag')} | why={o['why']}")
    ls=o['lines']
    for i,l in enumerate(ls): L.append(f"    {i+1}. {l['en']}  ({l.get('ko')}/{l.get('note')}/{l['icon']})")
    for i in range(3):
        t=list(ls); t[i],t[i+1]=t[i+1],t[i]
        L.append(f"    swap{i+1}{i+2}: " + ' | '.join(l['en'] for l in t))
open(out,'w').write('\n'.join(L))
print(len(L))
