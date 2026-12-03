import yaml
d=yaml.safe_load(open('or-sterile-field.yaml')); W={w['id']:w for w in d['words']}
ln=lambda x: len(x.replace(' ',''))
ok=lambda a,b: max(ln(a),ln(b))<=1.25*min(ln(a),ln(b)) or abs(ln(a)-ln(b))<=3
# id: (새 en 또는 None, 새 dEn)
alts={
'w-check':(None,['chuck','chase']),'w-package':(None,['passage','baggage']),'w-equipment':(None,['equation','shipment']),
'w-gown':(None,['gauze','crown']),'w-onto':(None,['into','off']),
'w-complete':(None,['compact','concrete']),'w-edge':(None,['ledge','wedge']),'w-mark':(None,['mask','mock']),'w-peel':(None,['peal','feel']),
'w-pack':(None,['pad','pact']),'w-touch':(None,['tuck','taste']),'w-intact':(None,['exact','extinct']),'w-break':(None,['brake','brick']),
'w-date':(None,['data','gate']),'w-pass':(None,['push','pause']),'w-damage':(None,['manage','dangle']),'w-reach':(None,['ridge','speech']),
'w-account':('account for',['allow for','ask for']),'w-team':(None,['steam','term']),'w-wet':(None,['wide','white']),
'w-through':(None,['behind','beneath']),'w-pull':(None,['push','poll']),'w-fresh':(None,['frail','frank']),'w-toss':(None,['toast','tease']),
'w-around':(None,['aground','abroad']),'w-over':(None,['under','upon']),'w-cross':(None,['crash','cruise']),'w-guarantee':(None,['garnish','gather']),
'w-sure':(None,['sore','sour']),'w-treat':(None,['tread','trade']),'w-certain':(None,['central','sudden']),'w-safe':('safely',['softly','sadly']),
'w-chest':(None,['chess','crest']),'w-get':(None,['let','bet']),'w-notice':(None,['notify','nourish']),'w-move':(None,['mow','mop']),
'w-guide':(None,['guard','glide']),'w-hold':(None,['fold','howl']),'w-roll':(None,['reel','rule']),'w-slow':('slowly',['lowly','slyly']),
'w-brush':(None,['crush','blush']),'w-below':(None,['beyond','between']),'w-pick':(None,['pack','peck']),'w-note':(None,['nod','vote']),
'w-update':(None,['upgrade','upend']),'w-traffic':(None,['graphic','tariff']),'w-delay':(None,['decay','decoy']),'w-major':(None,['minor','meager']),
'w-right':(None,['tight','quite']),'w-change':(None,['charge','chafe']),'w-steam':(None,['stream','stem']),'w-fast':(None,['far','last']),
'w-find':(None,['fund','fend']),'w-out':(None,['off','about']),'w-affect':(None,['adopted','effected']),'w-manage':(None,['damage','massage']),
'w-even':(None,['ever','evenly']),'w-give':(None,['live','grieve']),'w-serious':(None,['curious','spurious']),
'w-transparent':('transparently',['transiently','translucently']),'w-first':(None,['fifth','firm']),'w-back':(None,['aback','ahead']),
'w-least':('at least',['at last','at most']),'w-full':('full-body',['full-time','full-scale']),'w-toe':('head to toe',['hand to hand','back to back']),
'w-put':('put on',['put off','put up']),'w-strike':('strike-through',['breakthrough','walk-through']),'w-street':('street clothes',['street signs','street corners']),
'w-aside':(None,['inside','astride']),'w-close':(None,['closer','cloak']),
}
for k,(en,de) in alts.items():
    w=W[k]; e=en or w['en']
    bad=[x for x in de if not ok(e,x)]
    print(f"{k:16} {e!r:18} old={w['distractorsEn']} new={de} {'LEN!! '+str(bad) if bad else ''}")
dko={'w-steady':['느슨하게','비스듬하게'],'w-right':['이따가','천천히'],'w-doubt':['확신','기대'],'w-within':['~밖에','~옆에'],
     'w-step':['뛰어오르다','주저앉다'],'w-street':['수술복','근무복'],'w-toe':['손부터 팔꿈치까지','가슴부터 허리까지'],'w-transparent':['은밀하게','간략하게'],
     'w-clear':['닿아 있는','막혀 있는'],'w-strike':['차단','변색']}
newko={'w-step':'걸음을 옮기다','w-toe':'머리부터 발끝까지','w-transparent':'투명하게','w-clear':'떨어져 있는','w-strike':'습윤 관통','w-cover':'덮다','w-establish':'확립하다'}
for k,v in dko.items():
    ko=newko.get(k,W[k]['ko']); print(k, ko, v, [x for x in v if not ok(ko,x)] or 'ok')
print('w-cover', ok('덮다','벗기다'), ok('덮다','꺼내다'), 'w-establish', ok('확립하다','철거하다'))
print('total POS-alt words', len(alts)-5)
