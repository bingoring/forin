# 다시 세기(앞 검토자의 스크립트를 쓰지 않음). 인자: yaml 이름들
import yaml,re,sys,collections
from pathlib import Path
H=Path(__file__).parent; sys.path.insert(0,str(H/'../../..'))
from verify_lesson_content import _ko_stems   # 어간 자르기만 검사 도구의 정의를 씀
L=lambda s:len(re.sub(r'\s','',s)); KP='2.2 6.2 8.2 9.2 11.2 16.0 18.0 18.1 20.1'.split()
CUR=set('계속 숨 지금 마취 말합 동안 불러 산소 호흡 반응 전합'.split())
def plain(t): return not re.search(r'(게요|세요|시다|\?)[.!]?$',t.strip()) or bool(re.search(r'압시다|기억합시다|유의합시다|새깁시다|잊지 맙시다',t))
def shared(a,b):  # 정답과 공유하는 앞·뒤 조각(붙여 쓴 글자 수)
    a,b=[re.sub(r'[\s.,?!—]','',x) for x in(a,b)]
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]: i+=1
    j=0
    while j<min(len(a),len(b)) and a[-1-j]==b[-1-j]: j+=1
    return i,j
for f in sys.argv[1:]:
    d=yaml.safe_load(open(H/f)); v20=[];lon=[];fact=[];pos=collections.Counter();st=collections.Counter();bw=collections.Counter();dc=collections.Counter();n=0
    for i,s in enumerate(d['situations']):
        for j,x in enumerate(s['sentences']):
            k=f'{i}.{j}'; ko=x['ko']; ds=x['distractorsKo']; n+=1
            v20+=[(k,q+1) for q,t in enumerate(ds) if abs(L(ko)-L(t))>3 and max(L(ko),L(t))>1.25*min(L(ko),L(t))]
            if min(map(L,ds))>L(ko): lon.append(k)
            # 사실문: 평서로 끝나고(감싼 청유 포함) 정답과 앞 4글자·뒤 6글자 이상을 나누지 않는 말
            if all(plain(t) and shared(ko,t)[0]<4 and shared(ko,t)[1]<6 for t in ds): fact.append(k)
            o=[q['en'] for q in x['blank']['options']]; pos[o.index(x['blank']['answer'])+1]+=1
            for q in o:
                if q!=x['blank']['answer']: bw[q.lower()]+=1
            dc[x['decoy'].lower()]+=1
            m=_ko_stems(ko)
            for t in ds:
                for h in _ko_stems(t)-m: st[h]+=1
    print('\n==',f,'문장',n); print('V20',len(v20),v20,'| 둘 다 김',len(lon),lon)
    print('둘 다 사실문',len(fact),fact,'KP',[k for k in fact if k in KP]); print('빈칸 정답 칸',[pos[q] for q in(1,2,3,4)],'빈칸 오답 최대',max(bw.values()),[a for a,b in bw.items() if b==max(bw.values())],'decoy 2회+',[a for a,b in dc.items() if b>1])
    five=[h for h,c in st.items() if c>=5]; print('W19 최대',max(st.values()),'5회',len(five),five,'B 목록과 같음',set(five)==CUR,'4회',[h for h,c in st.items() if c==4])
