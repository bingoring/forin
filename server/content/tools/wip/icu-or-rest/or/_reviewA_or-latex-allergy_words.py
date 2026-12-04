import sys, yaml, itertools
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v
D=yaml.safe_load(open('or-latex-allergy.yaml'))
bank={w['id']:w for w in D['words']}
# 1) decoyChips: can pieces other than the true path build the answer?
print('== decoy alt paths')
for w in D['words']:
    target=w['en'].replace(' ','').replace('-','').lower()
    pieces=[p for grp in w['chips'] for p in grp]+w['decoyChips']
    true=[p for grp in w['chips'] for p in grp]
    for r in range(1,len(pieces)+1):
        for combo in itertools.permutations(pieces,r):
            if ''.join(combo).replace('-','').lower()==target and sorted(combo)!=sorted(true) and any(c in w['decoyChips'] for c in combo):
                print('  ',w['id'],combo)
# 2) proposed distractorsEn alternatives: length + not equal answer
ALT={'w-count':['mount','cough'],'w-flag':['flap','flip'],'w-note':['nod','vote'],'w-free':['fresh','frank'],
'w-need':['feed','heed'],'w-nitrile':['nitrate','nitride'],'w-sure':['sore','pure'],'w-pull':['poll','pour'],
'w-field':['fiend','feud'],'w-check':['chuck','cheer'],'w-unsure':['unsafe','unused'],'w-door':['floor','dock'],
'w-read':['lead','roam'],'w-first':['firm','fierce'],'w-particle':['article','parcel'],'w-extra':['expert','exact'],
'w-keep':['kick','peek'],'w-safe':['sane','same'],'w-schedule':['scheme','scramble'],'w-trust':['truss','twist'],
'w-food':['foot','hood'],'w-gauge':['gouge','gaze'],'w-risk':['rush','rink'],'w-drain':['grain','drum'],
'w-silicone':['lacquer','silicon'],'w-last':['lost','least'],'w-find':['fund','bind'],'w-serious':['various','curious'],
'w-strict':['stiff','stray'],'w-spot':['spin','swat'],'w-anything':['everything','nothing'],'w-vial':['trial','dial'],
'w-spike':['spice','slice'],'w-remove':['remark','revive'],'w-accessory':['accuracy','ancestry'],'w-still':['soon','steadily'],
'w-airborne':['airtight','airsick'],'w-near':['past','among'],'w-treat':['tread','trim'],'w-true':['trite','tame'],
'w-repeat':['rapid','regal'],'w-skin':['skid','skit'],'w-fast':['last','fairly'],'w-open':['offer','own'],
'w-fluid':['flood','flute'],'w-call':['calm','cull'],'w-tank':['tack','tick'],'w-get':['let','bet'],'w-hold':['fold','hoard'],
'w-drug':['drum','rug'],'w-strip':['strap','stroll'],'w-cycle':['circle','curdle'],'w-blood':['bloom','brood'],
'w-must':['might','would'],'w-nothing':['something','nobody'],'w-aside':['inside','ahead'],'w-everyone':['everything','no one'],
'w-whiteboard':['dashboard','keyboard'],'w-clean':['clever','clumsy'],'w-recurrence':['reference','resonance'],
}
print('== dEn alternatives')
for wid,alts in ALT.items():
    w=bank[wid]; bad=[a for a in alts if v.length_tell(w['en'],a) or a==w['en']]
    print(f"  {'BAD' if bad else 'ok '} {wid} {w['en']} cur={w['distractorsEn']} -> {alts} {bad}")
print('count', len(ALT))
# 3) decoy alternative for gauge
for wid,dc in {'w-gauge':['cage']}.items():
    w=bank[wid]; t=w['en']
    print('  decoy', wid, dc, 'len', [v.length_tell(t,x) for x in dc])
# 4) ko alternatives length
KO={'w-powder':('파우더',['코팅','물기']),'w-strip':('벗겨 내다',['끼우다','덮다'])}
for wid,(ko,dk) in KO.items():
    print('  ko',wid,ko,[(x,v.length_tell(ko,x)) for x in dk], 'clash', [x['id'] for x in D['words'] if x['ko']==ko and x['id']!=wid])
