import yaml, itertools, re, sys
from collections import Counter
d = yaml.safe_load(open('or-surgical-fire.A.yaml'))
# 1) decoyChips로 정답 철자 재조립 (낱말 단위)
def spell(ch): return ' '.join(''.join(w) for w in ch)
for w in d['words']:
    frag = [p for wd in w['chips'] for p in wd]
    pool = frag + w['decoyChips']
    n = len(w['chips'])
    # 같은 낱말 수·조각 수로 en을 다른 경로로 만드는지: 조각 조합 전수(조각 6개 이하)
    target = w['en'].replace(' ', '')
    if len(frag) <= 4:
        for r in range(2, 5):
            for combo in itertools.permutations(pool, r):
                if ''.join(combo) == w['en'] if n == 1 else False:
                    if list(combo) != frag:
                        print('REBUILD', w['id'], combo)
# 2) 위치 분포
sw=Counter(); cx=Counter(); sl=Counter(); longest=0; nsl=0
for s in d['situations']:
    for n in s['nuance']:
        if n['kind']=='swap': sw[n['options'].index(n['answer'])]+=1
        if n['kind']=='context': cx[[i for i,x in enumerate(n['scenes']) if not x['ok']][0]]+=1
        if n['kind']=='slider':
            sl[n['answerAt']]+=1; nsl+=1
            L=[len(x) for x in n['scale']]
            if L[n['answerAt']]==max(L): longest+=1
print('swap',sorted(sw.items()),'ctx',sorted(cx.items()),'slider',sorted(sl.items()),'answer-longest',longest,'/',nsl)
# 3) 숫자·숫자 낱말
txt=yaml.safe_dump([s['nuance'] for s in d['situations']],allow_unicode=True)
for m in re.finditer(r'\d+|\b(one|two|three|four|five|ten|minute|minutes|second|seconds)\b',txt): print('NUM',m.group(0), txt[max(0,m.start()-30):m.end()+20].replace('\n',' '))
# 4) 마취과 상황의 3인칭 anesthesia
for i in (1,6,10,16,18,20):
    t=yaml.safe_dump(d['situations'][i]['nuance'],allow_unicode=True)
    for m in re.finditer(r'[Aa]nesthesi',t): print('ANES3',i,t[max(0,m.start()-40):m.end()+30].replace('\n',' '))
# 5) swap 읽기
for i,s in enumerate(d['situations']):
    n=s['nuance'][2]
    print(i, repr(n['before'][0]+n['answer']+n['before'][2]))
# 6) 보기 길이
for i,s in enumerate(d['situations']):
    n=s['nuance'][0]; print(i,n['answerAt'],[len(x) for x in n['scale']])
