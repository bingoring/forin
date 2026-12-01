# 오답에만 나오는 낱말을 조사 떼고 활용형까지 어간으로 묶어 센다(이 주제 동사표). 상한 5(의문사·숫자 7)
import yaml,re,collections,sys
JOSA=sorted(['에서는','에서도','으로는','으로도','까지','부터','에서','에는','에도','으로','이라고','라고','하고','과','와','은','는','이','가','을','를','에','도','만','의','로','께','께는','께도','에게','에게는','한테는','처럼','보다','이나','나'],key=len,reverse=True)
LEMMA=[
 (r'^(지켜보|지켜봐|지켜볼)', '지켜보다'),
 (r'^(살펴보|살펴봐|살펴볼)', '살펴보다'),
 (r'^(물어보|물어봐|물어볼|여쭤|물어|묻)', '묻다'),
 (r'^(봐|보세요|볼|보는|보면|보며|보고$|보시|보여|보이)', '보다'),
 (r'^(있어|있을|있으|있는|있게|있다|있었|있)$', '있다'), (r'^(있어요|있을게요|있을까요|있으세요|있어서)', '있다'),
 (r'^(들을|들으|듣|들어요$|들었)', '듣다'),
 (r'^(앉아|앉을|앉게|앉으|앉)', '앉다'),
 (r'^(쉬는|쉬시|쉬고|쉴|쉬어|쉬세요|쉬)$', '쉬다'), (r'^(쉬시고|쉬실)', '쉬다'),
 (r'^(기다리|기다려|기다릴|기다렸)', '기다리다'),
 (r'^(말해|말하|말씀|말할)', '말하다'),
 (r'^(적어|적을|적고|적는|적)$', '적다'),
 (r'^(알려|알릴|알리)', '알리다'), (r'^(가져오|가져와|가져)', '가져오다'), (r'^(옮겨|옮기)', '옮기다'),
 (r'^(바뀐|바뀌|바꾸|바꿔)', '바꾸다'), (r'^(설명)', '설명'), (r'^(기록)', '기록'), (r'^(확인)', '확인'),
 (r'^(걸을|걸어|걷)', '걷다'), (r'^(세며|세어|세)$', '세다'), (r'^(불러|부르|부를)', '부르다'),
 (r'^(천천)', '천천히'), (r'^(조용)', '조용하다'), (r'^(편하|편안|편히)', '편하다'), (r'^(가족)', '가족'),
 (r'^(지금)', '지금'), (r'^(곁)', '곁'), (r'^(함께|같이)', '함께'), (r'^(어제)', '어제'), (r'^(병실)', '병실'),
]
def norm(tok):
    for j in JOSA:
        if tok.endswith(j) and len(tok)>len(j): tok=tok[:-len(j)]; break
    for r,l in LEMMA:
        if re.match(r,tok): return l
    return tok
def lem(t): return {norm(w) for w in re.findall(r'[가-힣]+',t)}
Q=re.compile(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|한|두|세|네|다섯|여섯|일곱|여덟|아홉|열|셋|넷|둘)')
for f in sys.argv[1:]:
    d=yaml.safe_load(open(f)); cnt=collections.Counter(); where=collections.defaultdict(list)
    for si,s in enumerate(d['situations']):
        for j,x in enumerate(s['sentences']):
            mine=lem(x['ko'])
            for k,dk in enumerate(x['distractorsKo']):
                for l in lem(dk)-mine: cnt[l]+=1; where[l].append(f'{si}.{j}/{k+1}')
    print('=====',f)
    over=[(l,c) for l,c in cnt.items() if c>(7 if Q.match(l) else 5)]
    print('상한 초과:', [(l,c,where[l]) for l,c in over] or '없음')
    print('상위 15:', cnt.most_common(15))
