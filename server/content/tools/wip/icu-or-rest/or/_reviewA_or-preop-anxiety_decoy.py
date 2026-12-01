import yaml,itertools,re,os,json
d=yaml.safe_load(open('or-preop-anxiety.yaml'))
BAN=set('''ass arse anal anus bitch bastard butt boob booty cock coon crap cum cunt damn dick dyke fag fuck gay gook homo hell hoe horny jap jizz kike kill killer knob lesbo nazi negro nig nigger nip paki pee piss poo poop porn prick pube puss pussy queer rape rapist retard sex sexy shit slag slut spic spaz tit tits titty turd twat wank whore wop chick lush bar beer booze drunk wine rum gin vodka weed pot dope crack meth coke heroin smack stoned high grave tomb coffin corpse dead death die dies dying died funeral suicide hang noose slit gun rifle bomb shoot stab knife bullet nuke war blood gore bleed slave thug terror cult demon devil satan hate kink nude naked strip moan grope bust fist ugly stupid idiot moron dumb fat freak loser cur bum poo pus vomit puke'''.split())
words=set()
try:
    words=set(w.strip().lower() for w in open('/usr/share/dict/words'))
except Exception: pass
hits=[]
for w in d['words']:
    corr=[c for word in w['chips'] for c in word]
    dec=w['decoyChips']
    pool=corr+dec
    found=set()
    for n in (1,2,3):
        for perm in itertools.permutations(pool,n):
            if not any(p in dec for p in perm) and n>1: pass
            s=''.join(perm).lower()
            if s in BAN: found.add(s)
            for b in BAN:
                if len(b)>=4 and b in s and any(p in dec for p in perm): found.add(f'~{b} in {s}')
    print(f"{w['id']:18} chips={corr} decoy={dec} {'HIT '+str(sorted(found)) if found else ''}")
