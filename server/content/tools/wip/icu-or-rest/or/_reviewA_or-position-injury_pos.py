import sys, yaml
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v
D=yaml.safe_load(open('or-position-injury.yaml'))
bank={w['id']:w for w in D['words']}
kos={w['ko'] for w in D['words']}
# id: (쓰임 품사, 품사가 다른 오답 설명, 대안)
P=[
('w-forearm','명사','forward(부사)',['forehead','foreman']),
('w-ulnar','형용사','ulcer(명사)',['lunar','polar']),
('w-pad','동사','paid(과거형)',['pat','pare']),
('w-elbow','명사','below(전치사)',['bellow','bowel']),
('w-direct','형용사','divert·detect(동사)',['defunct','discreet']),
('w-pressure','명사','preserve(동사 위주)',['pleasure','presence']),
('w-press','동사','price(명사 위주)',['dress','prance']),
('w-tuck','동사','truck(명사)',['tack','tick']),
('w-palm','명사','calm(형용사)',['balm','psalm']),
('w-check','동사','chick·cheek(명사, chick 비하 속어)',['chuck','cheer']),
('w-fibular','형용사','fiber(명사)',['tubular','vascular']),
('w-outer','형용사','outing(명사)',['other','utter']),
('w-hard','형용사','heard(동사)',['harsh','hearty']),
('w-heel','명사','heal·feel(동사)',['keel','hull']),
('w-sacrum','명사','sacred(형용사)',['scrum','sachet']),
('w-red','형용사','rid(동사)·reed(명사)',['rude','ripe']),
('w-shift','동사','shirt(명사)·swift(형용사)',['sift','shirk']),
('w-tape','동사','tale(명사)',['type','tap']),
('w-shut','형용사(taped shut)','shot(명사)·shout(동사)',['short','shy']),
('w-face','명사','fade(동사)',['fact','fame']),
('w-ear','명사','eat(동사)',['era','oar']),
('w-fold','동사','food(명사)·fault(명사 위주)',['foil','flout']),
('w-clear','형용사','clerk(명사)',['clean','clever']),
('w-dig','동사','dog(명사)·dim(형용사 위주)',['rig','dye']),
('w-skin','명사','skim·skip(동사)',['skid','skit']),
('w-degree','명사','degrade(동사)',['decree','debris']),
('w-stretch','동사','stretcher(명사)',['sketch','stitch']),
('w-brachial','형용사','bracelet(명사)',['brutal','bronchial']),
('w-plexus','명사','perplex(동사)',['complex','nexus']),
('w-board','명사','broad(형용사)',['bond','beard']),
('w-lower','동사','lover(명사)·louder(형용사)',['cower','loiter']),
('w-sign','명사','sing(동사)',['sigh','sine']),
('w-blanch','동사(blanching)','blank(형용사·명사)',['branch','blab']),
('w-note','동사','nose(명사)',['nod','vote']),
('w-lift','동사','loft(명사)',['lie','list']),
('w-prone','형용사','phone(명사)·prove(동사)',['prime','proud']),
('w-closely','부사','closet(명사)',['clearly','loosely']),
('w-free','형용사','fee(명사)·flee(동사)',['fresh','frail']),
('w-swollen','형용사','swallow(동사)',['sullen','stolen']),
('w-float','동사','flute(명사)',['flood','flout']),
('w-avoid','동사','devoid(형용사), evade는 동의어',['annoy','avow']),
('w-bring','동사','brink(명사)',['ring','bribe']),
('w-thin','형용사','think(동사)',['thick','shiny']),
('w-bony','형용사','bonus·bowel(명사)',['bonny','phony']),
('w-high','형용사','hug·hit(동사)',['huge','shy']),
('w-extra','형용사','extract(동사)',['extreme','exact']),
('w-tailor','동사','trailer·tiller(명사)',['tally','trail']),
('w-temperature','명사','temporary(형용사)',['temperament','temptation']),
('w-intact','형용사','contact·intake(명사)',['inexact','intent']),
('w-compare','동사','compass(명사)',['compete','compile']),
('w-first','부사','fist(명사)·fifth(서수)',['forth','further']),
('w-small','형용사','smell·stall(명사·동사)',['stale','smug']),
('w-sensation','명사','sensitive(형용사)',['situation','senator']),
('w-document','동사','decrement·doctrine(명사)',['decorate','dominate']),
('w-team','명사','tame(형용사)',['term','beam']),
('w-blurry','형용사','blurt·bury(동사)',['burly','blustery']),
('w-dark','형용사','dare(동사)·park(명사)',['dank','dear']),
('w-tense','형용사','tent·tens(명사)',['terse','tepid']),
('w-firm','형용사','form·farm(명사)',['fierce','grim']),
('w-calf','명사','calm(형용사)',['half','chaff']),
('w-tight','형용사','tie(동사)',['light','trite']),
('w-worse','형용사','verse(명사)·wore(동사)',['wiser','wordy']),
('w-urine','명사','urban(형용사)',['union','urn']),
('w-notify','동사','notary(명사)',['modify','nullify']),
('w-low','형용사','law·load(명사)',['lax','loud']),
('w-finding','명사','fending(동사 -ing)',['funding','fencing']),
('w-full','형용사','fool·fuel(명사)',['foul','dull']),
('w-neuro','형용사(neuro reassessment)','neon·neutron(명사)',['nervy','neutral']),
('w-eight','수사','eagle·height(명사)',['eighty','eighth']),
('w-write','동사','rite·wrist(명사)',['writhe','wring']),
('w-objective','형용사','objection(명사)',['effective','obsessive']),
('w-happen','동사','heaven(명사)',['hasten','harden']),
('w-notice','동사','notion·novice(명사)',['notify','nourish']),
('w-file','동사','fine(형용사 위주)',['fire','foil']),
]
EXTRA=[('w-incident',['incidence','incense']),('w-escalate',['escape','estimate'])]
bad=0
for wid,pos,why,alt in P:
    w=bank[wid]
    for a in alt:
        if v.length_tell(w['en'],a) or a.lower()==w['en'].lower(): print('LEN/SAME FAIL',wid,a); bad+=1
        if a.lower() in v.OFFENSIVE_CHIPS: print('OFFENSIVE',wid,a); bad+=1
for wid,alt in EXTRA:
    for a in alt:
        if v.length_tell(bank[wid]['en'],a): print('LEN FAIL',wid,a); bad+=1
print('POS rows', len(P), 'fails', bad)
# Korean alternatives
KO={'w-pinch':['헐거워지다','미끄러지다'],'w-firm':['물렁하게 퍼진','차갑게 식은'],'w-offload':['짐을 싣다/하중을 더하다','짐을 묶다/단단히 고정하다'],
    'w-objective':['주관적인','일시적인'],'w-tailor':['표준화하다','축소하다']}
for wid,alt in KO.items():
    for a in alt:
        print(wid, a, 'LENFAIL' if v.length_tell(bank[wid]['ko'],a) else 'ok', 'COLLIDES' if a in kos else '')
with open('_reviewA_or-position-injury_pos.md','w') as f:
    for n,(wid,pos,why,alt) in enumerate(P,1):
        w=bank[wid]
        f.write(f"| {n} | {w['en']} ({pos}) | {', '.join(w['distractorsEn'])} | {why} | {', '.join(alt)} |\n")
