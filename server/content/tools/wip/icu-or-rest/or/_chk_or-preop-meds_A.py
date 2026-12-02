import yaml, itertools, collections
D=yaml.safe_load(open('or-preop-meds.A.yaml',encoding='utf-8'))
BAN="""ass arse anal anus butt cum cunt cock dick fag fuck homo jizz naff nig piss porn rape shit slut sux tit tits twat wank whore
bra bonzo dork dwarf flog grope hearse hell lust oriental slay sow stab strangle tomb tramp underwear witch nasty
sex gun bomb beer wine rum gin vodka dead die damn crap fart poo pee urn grave coffin sin gay fat dumb stupid idiot hang hit shoot
whip drug crack weed pot booze brew lager mead cider ale bar pub kiss nude kill rip""".split()
for w in D['words']:
    en=w['en'].lower().replace(' ','').replace('-','')
    flat=[p for word in w['chips'] for p in word]
    pool=[p.lower().replace('-','') for p in flat]+[d.lower().replace('-','') for d in w['decoyChips']]
    n=len(flat)
    seen=set()
    for r in (1,2,3,4):
        for c in itertools.permutations(range(len(pool)),r):
            s=''.join(pool[i] for i in c)
            if s==en and any(i>=n for i in c): print(w['id'],'REBUILD via decoy',[pool[i] for i in c])
            for b in BAN:
                if len(b)>=3 and b in s and b not in en and (s,b) not in seen:
                    seen.add((s,b)); print(w['id'],'combo',s,'has',b)
    for o in w['distractorsEn']+w['decoyChips']:
        ol=o.lower()
        for b in BAN:
            if len(b)>=3 and b in ol and b not in en: print(w['id'],'dEn/decoy',o,'has',b)
allko=collections.defaultdict(list)
for w in D['words']: allko[w['ko']].append(w['id'])
print('dup ko',{k:v for k,v in allko.items() if len(v)>1})
for w in D['words']:
    for k in w['distractorsKo']:
        if k in allko: print('dKo is another ko',w['id'],k)
    for e in w['distractorsEn']:
        for u in D['words']:
            if u['en'].lower()==e.lower() and u['ko']==w['ko']: print('dEn same ko',w['id'],e)
sw=collections.Counter();cx=collections.Counter();sl=collections.Counter();kinds=collections.Counter()
for s in D['situations']:
    for n in s['nuance']:
        kinds[n['kind']]+=1
        if n['kind']=='swap': sw[n['options'].index(n['answer'])]+=1
        if n['kind']=='context': cx[[i for i,x in enumerate(n['scenes']) if not x['ok']][0]]+=1
        if n['kind']=='slider': sl[n['answerAt']]+=1
print('swap',sorted(sw.items()),'ctx',sorted(cx.items()),'slider',sorted(sl.items()),dict(kinds))
print(collections.Counter(w['tag'] for w in D['words']))
