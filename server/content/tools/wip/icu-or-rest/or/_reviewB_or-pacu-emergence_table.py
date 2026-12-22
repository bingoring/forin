# 사본 재독 표: 문장마다 ko·오답·빈칸 넷을 넣은 줄·decoy를 옛/새 청크 자리마다 넣은 줄. 인자: 시작 끝 [d]
import yaml,re,sys,os,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); T='or-pacu-emergence'
S=importlib.import_module(f'_reviewB_{T}_seed'); d=yaml.safe_load(open(f'{W}/_reviewB_{T}_after.yaml'))
a,b=int(sys.argv[1]),int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else 'k'
for i in range(a,b+1):
    s=d['situations'][i]; print(f'\n## {i} {s["title"]} — {S.TAG.get(i,"")}')
    for j,x in enumerate(s['sentences']):
        k=f'{i}.{j}'; print(f'{k}{"*" if k in S.FROZEN else ""} {x["en"]}')
        if 'k' in mode:
            print('    ko',x['ko']); [print('     -',t) for t in x['distractorsKo']]
        if 'b' in mode:
            an=x['blank']['answer']; print('    B',an,'|',' · '.join(o['en'] for o in x['blank']['options'] if o['en']!=an))
        if 'd' in mode:
            ch=x['chunks']; print('    D',x['decoy']); 
            for n in range(len(ch)): print('       ',' '.join(ch[:n]+['['+x['decoy']+']']+ch[n+1:]))
        if 'w' in mode: print('    T',x['tag'],'/',x['icon'],'\n    W',x['why'])
