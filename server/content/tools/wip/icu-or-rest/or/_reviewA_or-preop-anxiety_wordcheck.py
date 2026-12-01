import yaml,copy,sys
sys.path.insert(0,'/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools')
import verify_lesson_content as v
d=yaml.safe_load(open('or-preop-anxiety.yaml'))
B={w['id']:w for w in d['words']}
P={
 'w-walk':{'distractorsKo':['보고하다','요약하다']},
 'w-candle':{'distractorsKo':['성냥','전구']},
 'w-closely':{'ko':'주의 깊게','distractorsKo':['대충','가끔'],'cue':'놓치는 것이 없도록 신경을 바짝 기울여 살피거나 들을 때'},
 'w-pacu':{'ko':'마취 후 회복실','distractorsKo':['응급실','중환자실']},
 'w-away':{'en':'right away','ipa':'/raɪt əˈweɪ/','chips':[['right'],['a','way']],'distractorsEn':['right there','far away'],'ko':'즉시','distractorsKo':['나중에','천천히'],'cue':'미루지 않고 지금 당장 — 팀에 알리는 일을 늦추지 않을 때'},
 'w-get':{'ko':'붙잡다','distractorsKo':['놓치다','내보내다']},
 'w-each':{'en':'each other','ipa':'/iːtʃ ˈʌðər/','ko':'서로','chips':[['each'],['oth','er']],'decoyChips':['eech','ath'],'distractorsEn':['each one','every other'],'distractorsKo':['혼자','모두'],'cue':'둘 이상이 주고받는 사이를 가리키는 말 — 통역사를 두고 환자와 간호사가 이렇게 알아듣는다'},
 'w-scared':{'ko':'겁먹은'},
 'w-wear':{'en':'wear off','ipa':'/wɛr ɔf/','chips':[['wear'],['off']],'decoyChips':['bear'],'distractorsEn':['wear on','ward off'],'cue':'약이나 마취의 힘이 시간이 지나며 옅어져 없어질 때 쓰는 구동사'},
 'w-check':{'distractorsEn':['chuck','cheer']},
 'w-rare':{'distractorsKo':['흔한','위험한']},'w-exactly':{'distractorsKo':['대략','나중에']},'w-let':{'distractorsKo':['막다','미루다']},
 'w-hold':{'distractorsKo':['던지다(내던지다)','숨기다(감추다)']},'w-right':{'distractorsKo':['의무','혜택']},'w-start':{'distractorsKo':['끝나다','줄어들다']},
 'w-fast':{'distractorsKo':['복용하다','운동하다']},'w-rush':{'distractorsKo':['휴식','실수']},
 'w-control':{'decoyChips':['com','tral']},'w-carry':{'decoyChips':['kar','ri']},
 'w-anesthesia':{'decoyChips':['in','thy']},'w-funny':{'decoyChips':['fon','ni']},'w-teddy':{'decoyChips':['tad','bore']},'w-ensure':{'decoyChips':['an','shore']},
 'w-watch':{'cue':'회복실 간호사가 깨어나는 환자 곁에서 눈을 떼지 않고 하는 일'},
}
# 7-1 POS alternatives
POS={'w-done':['due','dense'],'w-next':['neat','near'],'w-soon':['once','still'],'w-mind':['mine','mint'],'w-tell':['sell','yell'],'w-together':['altogether','further'],
'w-great':['grave','grim'],'w-few':['new','free'],'w-more':['mere','major'],'w-notice':['notify','nourish'],'w-keep':['weep','seep'],'w-able':['ample','idle'],
'w-enough':['roughly','though'],'w-smart':['smug','small'],'w-seem':['seek','sweep'],'w-talk':['tack','chalk'],'w-big':['brisk','bold'],'w-brave':['grave','brief'],
'w-shift':['sift','shirk'],'w-glad':['glum','grand'],'w-ease':['erase','tease'],'w-get':['set','bet'],'w-beside':['besides','inside'],'w-most':['least','almost'],'w-hold':['fold','mold']}
for k,vv in POS.items(): P.setdefault(k,{})['distractorsEn']=vv
for wid,ch in P.items():
    w=copy.deepcopy(B[wid]); w.update(ch)
    r=v.check_word_v45(w)
    print(wid, 'OK' if not r else r)
