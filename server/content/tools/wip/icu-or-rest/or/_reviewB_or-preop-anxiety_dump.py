# B 검토용 전수 표: en|ko|오답1|오답2, why, 빈칸 네 줄, decoy를 청크 자리마다, order 인접 교환
import yaml,sys,re,json
f=sys.argv[1] if len(sys.argv)>1 else 'or-preop-anxiety.yaml'
out=sys.argv[2] if len(sys.argv)>2 else '_reviewB_or-preop-anxiety_table.txt'
d=yaml.safe_load(open(f))
canon=[x for x in yaml.safe_load(open('/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/nurse/topics/or.yaml')) if x.get('theme')=='or-preop-anxiety']
cmap={c['title']:c for c in canon}
inj=json.load(open('in-or-preop-anxiety.json'))
imap={s.get('title'):s for s in inj['situations']}
L=[]
def ln(n): return len(re.sub(r'\s','',n))
for si,s in enumerate(d['situations']):
    c=cmap.get(s['title'],{})
    p=c.get('persona',{})
    L.append(f"\n######## S{si} {s['title']} | persona={p.get('name')}/{p.get('sub')}/{p.get('mood')} acuity={c.get('acuity')}")
    ii=imap.get(s['title'],{})
    L.append("   in: "+json.dumps({k:v for k,v in ii.items() if k!='title'},ensure_ascii=False)[:600])
    for j,x in enumerate(s['sentences']):
        ko=x['ko']; dk=x['distractorsKo']
        L.append(f"[{si}.{j}] {x['en']}  || {ko} ({ln(ko)})  tag={x['tag']} icon={x['icon']}")
        L.append(f"     D1: {dk[0]} ({ln(dk[0])})")
        L.append(f"     D2: {dk[1]} ({ln(dk[1])})")
        L.append(f"     why: {x['why']}")
        b=x['blank']; a=b['answer']
        m=re.search(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',x['en'])
        pre,post=x['en'][:m.start()],x['en'][m.end():]
        pos=[o['en'] for o in b['options']].index(a)+1
        for o in b['options']:
            mk='*' if o['en']==a else ' '
            L.append(f"     B{mk} {pre}[{o['en']}]{post}")
        L.append(f"     (정답칸 {pos})")
        ch=x['chunks']
        L.append(f"     chunks: {' / '.join(ch)}   decoy=<{x['decoy']}>")
        for k in range(len(ch)):
            if ch[k] in '.?!,': continue
            t=ch[:k]+[x['decoy'].upper()]+ch[k+1:]
            L.append(f"       ~{k}: {' '.join(t)}")
    o=s['order']
    L.append(f"  ORDER ko={o['ko']} | tag={o.get('tag')} | why={o['why']}")
    ls=o['lines']
    for i,l in enumerate(ls): L.append(f"    {i+1}. {l['en']}  ({l.get('ko')}/{l.get('note')}/{l['icon']}) [{len(l['en'].split())}w]")
    for i in range(3):
        t=list(ls); t[i],t[i+1]=t[i+1],t[i]
        L.append(f"    swap{i+1}{i+2}: " + ' | '.join(l['en'] for l in t))
open(out,'w').write('\n'.join(L))
print(len(L))
