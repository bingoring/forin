# 원본·사본 세기: W19 어간(앞 두 음절)·표지 틀·빈칸 정답 위치·두 오답 모두 김·order 조건 줄·사실문 둘
import yaml,re,collections,sys,glob
NS={'P':{}, 'O':{}, 'SH':{}}
for f in sorted(glob.glob('_reviewB_or-preop-anxiety_prop*.py')): exec(open(f).read(), NS)
P,SH=NS['P'],NS['SH']
def L(t): return len(re.sub(r'\s','',t))
def stems(t): return {w[:2] if len(w)>=2 else w for w in re.findall(r'[가-힣]+',t)}
MARK={'려고/려면':r'(려고|려면)','기 전에':r'기\s*전에','는 동안':r'동안','도록':r'도록','조건 ~면':r'[가-힣]면[ ,]','먼저':r'먼저','~고 나서/뒤':r'(고 나서|ㄴ 뒤|은 뒤|한 뒤)'}
for f in ('or-preop-anxiety.yaml','_reviewB_or-preop-anxiety_after.yaml'):
    d=yaml.safe_load(open(f)); print('=====',f)
    cnt=collections.Counter(); where=collections.defaultdict(list)
    mk_d=collections.Counter(); mk_k=collections.Counter(); pos=collections.Counter(); longer=[]
    for si,s in enumerate(d['situations']):
        for j,x in enumerate(s['sentences']):
            mine=stems(x['ko'])
            for k,dk in enumerate(x['distractorsKo']):
                for st in stems(dk)-mine: cnt[st]+=1; where[st].append(f'{si}.{j}/{k+1}')
                for m,r in MARK.items():
                    if re.search(r,dk): mk_d[m]+=1
            for m,r in MARK.items():
                if re.search(r,x['ko']): mk_k[m]+=1
            b=x['blank']; pos[[o['en'] for o in b['options']].index(b['answer'])+1]+=1
            if min(L(t) for t in x['distractorsKo'])>L(x['ko']): longer.append(f'{si}.{j}')
    print('W19식 어간 5회 초과(의문사·숫자 7):', [(s,c,where[s]) for s,c in cnt.most_common() if c>5])
    print('어간 상위 12:', cnt.most_common(12))
    print('표지 오답칸/정답문장:', {m:(mk_d[m],mk_k[m]) for m in MARK})
    print('빈칸 정답 칸:', dict(sorted(pos.items())))
    print('두 오답 모두 정답보다 김:', longer)
    for si,s in enumerate(d['situations']):
        for i,l in enumerate(s['order']['lines']):
            if re.match(r"(If|While|Once|Until|After|In that case|When)\b",l['en']): print(f'  order S{si}-{i+1} 조건·시간 줄: {l["en"]}')
ff0=[k for k,v in SH.items() if v=='FF']
ff1=[k for k,v in SH.items() if P.get(k,{}).get('shape',v)=='FF']
print('사실문 둘 원본',len(ff0),sorted(ff0,key=lambda k:tuple(map(int,k.split('.')))))
print('사실문 둘 권고',len(ff1),sorted(ff1,key=lambda k:tuple(map(int,k.split('.')))))
sh0=collections.Counter(c for v in SH.values() for c in v); sh1=collections.Counter(c for k,v in SH.items() for c in P.get(k,{}).get('shape',v))
print('칸 모양 원본',dict(sh0),'권고',dict(sh1), '태그된 문장',len(SH))
