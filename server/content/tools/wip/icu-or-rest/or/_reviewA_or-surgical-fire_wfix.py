"""A 검토(or-surgical-fire) 단어 고칠 값 확인 — 읽기 전용. 제안 distractorsEn/Ko 길이, decoy 대안의 다른 경로·불쾌 조합."""
import sys, itertools, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-surgical-fire.yaml'))
W = {w['id']: w for w in D['words']}
BAD = V.OFFENSIVE_CHIPS | {'fool','oaf','troll','chick','swear','idiot','dumb','loser','jerk','pork','hag','pig','cow','git','twit','nob','arse','gin','lush','bar','booze','rum','beer','wine','sex','ass','butt','kill','die','dead','gun'}
DEN = {  # id: 새 distractorsEn
 'alarm':['harm','arm'],'flame':['frame','fluke'],'circuit':['circle','circus'],'holster':['bolster','lobster'],
 'reestablish':['reestimate','reassemble'],'number':['lumber','member'],'emergency':['agency','efficiency'],
 'check':['choke','chuck'],'wear':['weave','tear'],
 'fuel':['fuse','foil'],'bovie':['Bowie','bonnet'],'aware':['awake','unaware'],'current':['cursory','coherent'],
 'lower':['loosen','lure'],'safe':['same','sane'],'start':['stare','stall'],'cut':['cue','coat'],'dry':['drab','dire'],
 'wait':['wake','wade'],'linger':['lunge','hinge'],'field':['fold','feud'],'keep':['seep','kneel'],'leave':['heave','live'],
 'plan':['plant','plane'],'save':['salve','shave'],'coordinate':['cooperate','coagulate'],'wet':['weak','white'],
 'team':['steam','theme'],'appropriate':['approximate','approachable'],'supply':['supper','sample'],
 'scavenge':['scrounge','salvage'],'supplemental':['incremental','sentimental'],'low':['slow','lone'],
 'manage':['mangle','massage'],'ventilate':['venerate','vindicate'],'escape':['escalate','escort'],'open':['opine','omit'],
 'clear':['clean','cheer'],'activate':['captivate','evaluate'],'high':['shy','hind'],'stay':['stray','sway'],
 'share':['shape','shear'],'run':['rub','ruin'],'pour':['purr','pore'],'smother':['smolder','smear'],'burn':['burst','churn'],
 'remove':['remind','renew'],'flood':['float','flock'],'material':['maternity','memorial'],'gown':['town','gong'],
 'off':['on','odd'],'starve':['carve','strive'],'help':['heap','kelp'],'soot':['suit','soup'],'facial':['factual','fiscal'],
 'transfer':['transplant','transistor'],'lasersafe':['laser-cut','latex-safe'],'extinguisher':['distributor','exhauster'],
}
DKO = {
 'ignition':['가연물','연소 속도'],'element':['원인','측정'],'case':['원인(까닭)','병실(입원실)'],'concentration':['유량','수축'],
 'solution':['처방','분말'],'area':['자세(체위)','경계(테두리)'],'timeout':['회복 관찰','종료 보고'],'second':['시간대','분'],
 'number':['경고음','기호'],
}
KO = {'transport':('이송(옮겨 감)',['보관(쌓아 둠)','교육(가르침)']),'clear':('치워진(비우다)',['채워진(가득 넣다)','표시된(표를 하다)'])}
DECOY = {'careful':['core','fill'],'off':['aff'],'control':['can','trail'],'cautery':['caw','tar'],'cautious':['caw','tius'],
 'precaution':['pri','caw'],'oxygen':['ex','jen'],'surgeon':['sir','jun'],'laser':['le','sir'],'lasersafe':['le','sir-'],
 'transport':['tran','part']}
for k,v in DEN.items():
    w=W['w-'+k]
    for o in v:
        if V.length_tell(w['en'],o): print('LEN dEn',k,w['en'],o)
        if o.lower() in BAD: print('BAD dEn',k,o)
    print(f"dEn {k}: {w['distractorsEn']} -> {v}")
for k,v in DKO.items():
    w=W['w-'+k]
    for o in v:
        if V.length_tell(w['ko'],o): print('LEN dKo',k,w['ko'],o)
    print(f"dKo {k}: {w['ko']} {w['distractorsKo']} -> {v}")
for k,(ko,dk) in KO.items():
    for o in dk:
        if V.length_tell(ko,o): print('LEN ko',k,ko,o)
    print(f"ko {k}: {W['w-'+k]['ko']} -> {ko} {dk}")
for k,v in DECOY.items():
    w=W['w-'+k]; real=[f for x in w['chips'] for f in x]; pieces=real+v; target=w['en'].replace(' ','')
    alt=[]
    for r in range(1,min(len(pieces),5)+1):
        for c in itertools.permutations(range(len(pieces)),r):
            if ''.join(pieces[i] for i in c)==target and any(i>=len(real) for i in c): alt.append(c)
    bad=[]
    for r in (1,2,3):
        for c in itertools.permutations(pieces,r):
            s=''.join(c).lower().strip('-')
            if s in BAD and any(d in c for d in v): bad.append(s)
    print(f"decoy {k}: {w['decoyChips']} -> {v} chips={real} alt={alt} bad={sorted(set(bad))}")
# W15 구 헤드워드(out loud·speak up) 값 확인
for en, ko, den, dko, chips, dec in [('out loud', '소리 내어', ['out cold', 'out back'], ['속으로', '글로'], ['out', 'loud'], ['owl', 'load']),
                                     ('speak up', '목소리를 내다', ['speed up', 'sneak up'], ['침묵하다', '속삭이다'], ['speak', 'up'], ['peak', 'op'])]:
    bad = [o for o in den if V.length_tell(en, o)] + [o for o in dko if V.length_tell(ko, o)]
    pieces = chips + dec; target = en.replace(' ', '')
    alt = [c for r in range(1, 5) for c in itertools.permutations(range(len(pieces)), r)
           if ''.join(pieces[i] for i in c) == target and any(i >= len(chips) for i in c)]
    off = sorted({''.join(c).lower() for r in (1, 2, 3) for c in itertools.permutations(pieces, r) if ''.join(c).lower() in BAD})
    print(f"W15 {en}: len-bad={bad} alt={alt} offensive={off}")
