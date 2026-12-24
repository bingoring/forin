# B2 항목을 md에 덧붙인다. 사용: add.py item <at> <안전|정답둘|사실|기타> <이유> <새 값(JSON 또는 글)> / add.py end <상황> [메모] / add.py note <글>
# at 예: 2.4.distractorsKo.0 · 2.4.blank · 2.4.decoy · 2.order.why · 2.order.lines.3.ko
import yaml,json,sys,re
from pathlib import Path
H=Path(__file__).parent; T='or-pacu-emergence'
MD=H/f'fix-{T}-B2.md'; SRC=H/f'_reviewB_{T}_after.yaml'
def get(d,at):
    p=at.split('.'); s=d['situations'][int(p[0])]
    if p[1]=='order': x=s['order']; r=p[2:]
    else: x=s['sentences'][int(p[1])]; r=p[2:]
    if r==['blank']: return x['blank']['answer'],[o['en'] for o in x['blank']['options']],x
    v=x
    for k in r: v=v[int(k)] if isinstance(v,list) else v[k]
    return v,None,x
ln=lambda s:len(re.sub(r'\s','',s))
def items():
    return [json.loads(m) for m in re.findall(r'^  - `(\{"at".*\})`$',MD.read_text(),re.M)]
if __name__=='__main__':
    c=sys.argv[1]; t=MD.read_text()
    if c=='item':
        at,cls,why,new=sys.argv[2:6]; assert cls in('안전','정답둘','사실','기타')
        assert at not in [i['at'] for i in items()],'이미 있음'
        d=yaml.safe_load(open(SRC)); v,ops,x=get(d,at)
        if new[:1] in '[{': new=json.loads(new)
        now=ops if ops else v
        if 'distractorsKo' in at:
            a,b=ln(x['ko']),ln(new); o=x['distractorsKo'][1-int(at[-1])]
            if abs(a-b)>3 and max(a,b)>1.25*min(a,b): print('!! V20',a,b)
            if min(b,ln(o))>a: print('!! 둘 다 김',a,b,ln(o))
        n=len(items())+1
        t+=f"- **{n}. {at}** [{'정답 둘' if cls=='정답둘' else cls}] {why}\n  - `{json.dumps(dict(at=at,cls=cls,now=now,new=new),ensure_ascii=False)}`\n"
        print(n,at,'|',now,'→',new)
    elif c=='end':
        i=sys.argv[2]; n=len([x for x in items() if x['at'].split('.')[0]==i]); t+=f"- 상황 {i} 끝, 결함 {n}건."+(f" {sys.argv[3]}" if len(sys.argv)>3 else '')+"\n\n"; print('끝',i,n)
    elif c=='head': t+=f"### {sys.argv[2]}\n"
    else: t+=sys.argv[2]+"\n"
    MD.write_text(t)
