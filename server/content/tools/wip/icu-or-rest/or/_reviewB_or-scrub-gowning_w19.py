# or-scrub-gowning B 검토 — 검사기 W19와 같은 셈(오답에만 있는 한글 앞 두 음절), 4회 이상 위치까지
import yaml,re,collections,sys,os
W=os.path.dirname(os.path.abspath(__file__))
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'_reviewB_or-scrub-gowning_after.yaml')
d=yaml.safe_load(open(f))
Q=re.compile(r"^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯|여섯|일곱|여덟|아홉|열)")
def stems(t): return {w[:2] if len(w)>=2 else w for w in re.findall(r"[가-힣]+",t or '')}
c=collections.Counter();where=collections.defaultdict(list)
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        mine=stems(x['ko'])
        for i,dk in enumerate(x['distractorsKo']):
            for st in stems(dk)-mine: c[st]+=1; where[st].append(f'{si}.{j}{"ab"[i]}')
for k,v in c.most_common():
    if v<4: break
    cap=7 if Q.match(k) else 5
    print(('OVER ' if v>cap else '     ')+f'{k} {v}/{cap}',' '.join(where[k]))
