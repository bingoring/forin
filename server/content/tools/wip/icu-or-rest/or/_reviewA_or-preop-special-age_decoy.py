import yaml, itertools
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
bad=['ass','anal','anus','butt','cock','cum','damn','dick','fag','fuck','hell','homo','kill','nazi','nig','piss','porn','rape','sex','shit','slut','tit','whore','wank','bitch','crap','drug','weed','coke','beer','wine','booze','gun','die','dead','sin','cur','stud','shaft','bush','crab','ice','lit','grave','zion','cow','pot','gay','jew','spic','kike','coon','dyke','tard','retard','hoe','pimp','meth','dope','hemp','vodka','rum','gin','ale','lush','bar','pub','nude','boob','bra','pee','poo','poop','fart','turd','puke','vomit','gore','bomb','knife','ax','axe','coffin','corpse','tomb','funeral','hang','suicide','cuss','cuz']
for w in d['words']:
    ans=[c for p in w['chips'] for c in p]
    pieces=ans+w['decoyChips']
    hits=set()
    for n in (1,2,3):
        for perm in itertools.permutations(pieces,n):
            if not any(x in w['decoyChips'] for x in perm): continue
            s=''.join(perm).lower()
            for b in bad:
                if s==b: hits.add((s,b))
    if hits: print(w['id'],ans,w['decoyChips'],sorted(hits))
