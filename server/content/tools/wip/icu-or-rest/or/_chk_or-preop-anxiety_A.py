import yaml, itertools, collections, re
D=yaml.safe_load(open('or-preop-anxiety.A.yaml',encoding='utf-8'))
BAN="""ass arse anal anus butt cum cunt cock dick fag fuck homo jizz naff nig piss porn rape shit slut sux tit tits twat wank whore
bra bonzo dork dwarf flog grope hearse hell lust oriental slay sow stab strangle tomb tramp underwear witch nasty
sex gun bomb beer wine rum gin vodka dead die damn crap fart poo pee urn grave coffin sin gay fat dumb stupid idiot hang hit shoot
whip drug crack weed pot booze brew lager mead cider ale bar pub kiss nude kill rip""".split()
for w in D['words']:
    en=w['en'].lower().replace(' ','').replace('-','')
    pool=[p.lower().replace('-','') for word in w['chips'] for p in word]+[d.lower().replace('-','') for d in w['decoyChips']]
    seen=set()
    for r in (1,2,3,4):
        for c in itertools.permutations(range(len(pool)),r):
            s=''.join(pool[i] for i in c)
            if s==en and sorted(c)!=sorted(range(len([p for word in w['chips'] for p in word]))) and all(i<len([p for word in w['chips'] for p in word]) for i in c) is False:
                print(w['id'],'REBUILD via decoy',[pool[i] for i in c])
            elif s==en and any(i>=sum(len(x) for x in w['chips']) for i in c):
                print(w['id'],'REBUILD via decoy',[pool[i] for i in c])
            for b in BAN:
                if len(b)>=3 and b in s and b not in en and (s,b) not in seen:
                    seen.add((s,b)); print(w['id'],'combo',s,'has',b)
    for o in w['distractorsEn']+w['decoyChips']:
        ol=o.lower()
        for b in BAN:
            if len(b)>=3 and b in ol and b not in en: print(w['id'],'dEn/decoy',o,'has',b)
# ko dup
ko=collections.defaultdict(list)
for w in D['words']: ko[w['ko']].append(w['id'])
print('dup ko',{k:v for k,v in ko.items() if len(v)>1})
allko={w['ko']:w['id'] for w in D['words']}
for w in D['words']:
    for k in w['distractorsKo']:
        if k in allko: print('dKo is another word ko',w['id'],k,allko[k])
    for e in w['distractorsEn']:
        for u in D['words']:
            if u['en'].lower()==e.lower() and u['ko']==w['ko']: print('dEn same ko',w['id'],e)
# nuance positions
sw=collections.Counter();cx=collections.Counter();sl=collections.Counter();longest=0;ns=0
for s in D['situations']:
    for n in s['nuance']:
        if n['kind']=='swap': sw[n['options'].index(n['answer'])]+=1
        if n['kind']=='context': cx[[i for i,x in enumerate(n['scenes']) if not x['ok']][0]]+=1
        if n['kind']=='slider':
            sl[n['answerAt']]+=1; ns+=1
            L=[len(x) for x in n['scale']]
            if L[n['answerAt']]>=max(L): longest+=1
            print('slider',s['title'],L,n['answerAt'])
print('swap',sorted(sw.items()),'ctx',sorted(cx.items()),'slider',sorted(sl.items()),'longest',longest,'/',ns)
# word tags
print(collections.Counter(w['tag'] for w in D['words']))
