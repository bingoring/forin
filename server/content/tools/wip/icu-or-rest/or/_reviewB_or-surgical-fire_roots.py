# 오답 전용 동사 뿌리(활용형 묶음) 세기 — W19는 앞 두 음절만 보므로 활용형이 갈라지는 뿌리를 손으로 묶어 센다
import yaml,re,sys
ROOTS={'알리다':r'알리|알립|알릴|알린|알려','적다':r'적어|적읍|적을|적습|적혀|적고|적습','묻다':r'물어|물을|물읍|묻','정하다':r'정합|정하|정할|정해|정한','확인':r'확인','기록':r'기록','챙기다':r'챙기|챙깁|챙길|챙겨','찾다':r'찾',
 '살피다':r'살피|살필|살핍|살펴','식히다':r'식히|식혀|식힙|식힐','번지다':r'번지|번져|번집|번질','보다':r'^봅|^볼|^봐|^보세','고르다':r'고릅|고를|골라','집다':r'^집으|^집고|^집을|^집읍',
 '말하다':r'말할|말합|말해|말씀','부르다':r'부르|부릅|불러','두다':r'^둡|^둘|^둬|^두'}
for f in sys.argv[1:]:
    d=yaml.safe_load(open(f)); print('==',f)
    for r,pat in ROOTS.items():
        hits=[]
        for si,s in enumerate(d['situations']):
            for j,x in enumerate(s['sentences']):
                kow=[re.sub(r'[^\w가-힣]','',w) for w in x['ko'].split()]
                if any(re.match(pat,w) for w in kow): continue
                for n,t in enumerate(x['distractorsKo']):
                    ws=[re.sub(r'[^\w가-힣]','',w) for w in t.split()]
                    if any(re.match(pat,w) for w in ws): hits.append(f'{si}.{j}/{n+1}')
        if len(hits)>=4: print(f'  {r} {len(hits)} {hits}')
