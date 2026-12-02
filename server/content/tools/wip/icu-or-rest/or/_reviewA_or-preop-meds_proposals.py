import yaml, sys, itertools
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools')
import verify_lesson_content as v
W = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
T = 'or-preop-meds'
d = yaml.safe_load(open(f'{W}/{T}.yaml'))
bank = {w['id']: w for w in d['words']}
ens = {w['en'].lower() for w in d['words']}

# 1) alt-route: decoy + chips building a known variant spelling
variants = {'w-anesthesia': ['anaesthesia']}
for wid, vs in variants.items():
    w = bank[wid]
    pool = [f for word in w['chips'] for f in word] + w['decoyChips']
    for r in range(2, 6):
        for p in itertools.permutations(pool, r):
            if ''.join(p).lower() in vs:
                print('ALT', wid, p)

# 2) proposed distractorsEn / Ko replacements: length + not equal answer
prop_en = {
 'w-tell': ['sell', 'yell'], 'w-pill': ['pail', 'pile'], 'w-need': ['knead', 'heed'], 'w-exact': ['extra', 'intact'],
 'w-goback': ['go out', 'go ahead'], 'w-write': ['wrap', 'ride'], 'w-last': ['lost', 'least'],
 'w-yesterday': ['weekday', 'yesteryear'], 'w-help': ['yelp', 'heal'], 'w-sure': ['sore', 'poor'],
 'w-think': ['thank', 'sink'], 'w-check': ['cheat', 'chuck'], 'w-correctly': ['directly', 'concretely'],
 'w-note': ['nod', 'vote'], 'w-small': ['smart', 'stale'], 'w-ask': ['aid', 'bask'], 'w-unit': ['union', 'unity'],
 'w-give': ['dive', 'live'], 'w-order': ['odor', 'border'], 'w-heart': ['heat', 'hearth'], 'w-goin': ['go on', 'give in'],
 'w-feel': ['fill', 'fail'], 'w-number': ['member', 'lumber'], 'w-warfarin': ['clopidogrel', 'apixaban'],
 'w-shot': ['shop', 'sheet'], 'w-long': ['wrong', 'along'], 'w-hold': ['howl', 'fold'],
 'w-together': ['altogether', 'thereafter'], 'w-hard': ['hardy', 'hasty'], 'w-adjust': ['adjoin', 'adjourn'],
 'w-place': ['pace', 'lace'], 'w-current': ['concurrent', 'recurrent'], 'w-keep': ['kneel', 'keel'],
 'w-run': ['rub', 'ruin'], 'w-switch': ['swish', 'stitch'], 'w-talk': ['walk', 'balk'], 'w-let': ['wet', 'net'],
 'w-medicine': ['medium', 'medic'], 'w-worry': ['hurry', 'worsen'], 'w-surgeon': ['surgery', 'sturgeon'],
 'w-stay': ['stray', 'sway'], 'w-treat': ['tread', 'retreat'], 'w-low': ['lax', 'loud'], 'w-sweaty': ['sweet', 'salty'],
 'w-mean': ['mend', 'moan'], 'w-increase': ['decrease', 'encase'], 'w-use': ['urge', 'ooze'], 'w-bed': ['pad', 'bud'],
 'w-full': ['foul', 'dull'], 'w-ago': ['ahead', 'again'], 'w-move': ['mow', 'muse'], 'w-forward': ['backward', 'afterward'],
 'w-more': ['less', 'most'], 'w-expect': ['expel', 'except'], 'w-get': ['jet', 'bet'], 'w-stat': ['PRN', 'routine'],
 'w-fast': ['past', 'slow'], 'w-ketone': ['ketamine', 'keratin'], 'w-first': ['forth', 'worst'],
 'w-respond': ['respect', 'resound'], 'w-well': ['ill', 'swell'], 'w-push': ['pull', 'pour'], 'w-both': ['either', 'each'],
 'w-high': ['shy', 'dry'], 'w-try': ['cry', 'pry'],
}
prop_ko = {
 'w-start': ['끝내다', '미루다'], 'w-match': ['어긋나다', '대신하다'], 'w-rightaway': ['잠시 후에', '정기적으로'],
 'w-exact': ['대략적인', '평범한'], 'w-first': ['나중에', '함께'],
 'w-d50': ['인슐린 정맥 주사', '생리식염수 주사'], 'w-ask': ['대답하다', '거절하다'],
}
new_ko = {'w-d50': '고농도 포도당 주사', 'w-ask': '요청하다', 'w-full': '전체의', 'w-goback': '(수술방으로) 가다',
          'w-stay': '곁을 지키다', 'w-order': '지시(하다)'}
for wid, opts in prop_en.items():
    w = bank[wid]
    for o in opts:
        flag = []
        if v.length_tell(w['en'], o): flag.append('LEN')
        if o.lower() == w['en'].lower(): flag.append('SAME')
        if o.lower() in ens: flag.append('BANK')
        if flag: print('EN', wid, w['en'], o, flag)
for wid, opts in prop_ko.items():
    w = bank[wid]
    ko = new_ko.get(wid, w['ko'])
    for o in opts:
        if v.length_tell(ko, o): print('KO LEN', wid, ko, o)
for wid, ko in new_ko.items():
    w = bank[wid]
    for o in prop_ko.get(wid, w['distractorsKo']):
        if v.length_tell(ko, o): print('NEWKO LEN', wid, ko, o)

# 3) chunk alternatives
alts = {
 # non-KP fixes
 '0.4': ("Let me write that down on your medication record.", ["Let me", "write that down", "on your medication record", "."]),
 '5.3': ("This is just a quick finger stick before you go back.", ["This is just", "a quick finger stick", "before", "you go back", "."]),
 '11.4': ("I'll check back with your surgeon before we change anything.", ["I'll check back", "with your surgeon", "before", "we change anything", "."]),
 '19.3': ("A number that high means she's at risk of bleeding.", ["A number", "that high", "means", "she's at risk of bleeding", "."]),
 '20.3': ("Tell me exactly what your pump alarm has been showing.", ["Tell me exactly", "what", "your pump alarm", "has been showing", "."]),
 '13.3': ("Please tell me about any teas, oils, or vitamins you use at home.", ["Please tell me", "about any teas", ", oils", ", or vitamins", "you use at home", "."]),
 # new sentences
 '8.3new': ("Contrast dye can be hard on your kidneys, which clear metformin.", ["Contrast dye", "can be hard", "on your kidneys", ", which clear", "metformin", "."]),
 '10.4new': ("If you need a stress dose, missing it could put you at risk.", ["If you need", "a stress dose", ", missing it", "could put you", "at risk", "."]),
 '14.4new': ("I'll also report this to the surgeon right now.", ["I'll also report this", "to the surgeon", "right now", "."]),
 '17.4new': ("Let's recheck her sugar a few minutes after the D50.", ["Let's recheck", "her sugar", "a few minutes", "after the D50", "."]),
 '18.3new': ("I'll confirm the exact date the stent was placed.", ["I'll confirm", "the exact date", "the stent", "was placed", "."]),
 # KP alternatives
 'K1': ("I'm reporting this to you and anesthesia now.", ["I'm reporting this", "to you", "and anesthesia", "now", "."]),
 'K2': ("I'm worried that's too high to proceed safely today.", ["I'm worried", "that's too high", "to proceed safely", "today", "."]),
 'K3': ("Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.", ["Mr. Hayes", "in bed 4", "didn't hold", "his blood thinner", "as ordered", "."]),
 'K4': ("We'll manage this — I know it's worrying.", ["We'll manage this", "— I know", "it's worrying", "."]),
 'K7': ("Can we get vitamin K and a reversal agent to the room now?", ["Can we get", "vitamin K", "and a reversal agent", "to the room", "now", "?"]),
 # KP chunk reports
 '2.0': ("Did you take any of your diabetes pills this morning?", ["Did you take", "any", "of your diabetes pills", "this morning", "?"]),
 '3.1': ("Did you take your usual dose, or a smaller one?", ["Did you", "take your usual dose", ", or", "a smaller one", "?"]),
 '3.2': ("Let's compare that with what your doctor asked you to do.", ["Let's compare that", "with what", "your doctor", "asked you to do", "."]),
 '4.0': ("Do you take aspirin or any other blood-thinning pill?", ["Do you take", "aspirin", "or", "any other blood-thinning pill", "?"]),
 '4.1': ("Is that a daily baby aspirin for your heart?", ["Is", "that", "a daily baby aspirin", "for your heart", "?"]),
 '5.0': ("I'm going to check your blood sugar before we go in.", ["I'm going to check", "your blood sugar", "before", "we go in", "."]),
 '5.1': ("You'll feel a quick little poke on your finger.", ["You'll", "feel", "a quick little poke", "on your finger", "."]),
 '6.0': ("When did you take your last warfarin dose?", ["When did you", "take", "your last warfarin dose", "?"]),
 '6.2': ("When was your last injection?", ["When", "was", "your last injection", "?"]),
 '8.2': ("I'll flag this with the team before we proceed.", ["I'll flag this", "with the team", "before", "we proceed", "."]),
 '9.1': ("What's your current basal rate set to?", ["What's", "your current basal rate", "set to", "?"]),
 '10.1': ("What's your usual daily dose?", ["What's", "your usual", "daily dose", "?"]),
 '14.1': ("He took a full dose about six hours ago.", ["He took", "a full dose", "about", "six hours ago", "."]),
 '15.2': ("I'll draw a stat coag panel and stay on it.", ["I'll draw", "a stat coag panel", "and", "stay on it", "."]),
 '17.0': ("Her blood sugar is 38 and she's not responding well.", ["Her blood sugar", "is 38", "and", "she's not responding well", "."]),
 '17.2': ("I need another set of hands right now.", ["I need", "another set of hands", "right now", "."]),
 '18.1': ("Stopping both antiplatelets raises the risk of stent thrombosis.", ["Stopping both antiplatelets", "raises", "the risk", "of stent thrombosis", "."]),
 '20.0': ("Let's look at your pump and your last blood sugar together.", ["Let's look at", "your pump", "and your last blood sugar", "together", "."]),
 '20.2': ("We'll manage this — try not to worry.", ["We'll manage this", "— try", "not to worry", "."]),
}
for k, (en, ch) in alts.items():
    ok5 = v.assembles_to(ch, en)
    n = v.meaningful_chunks(ch); need = v.min_chunks_for(en)
    dang = v.dangling_chunks(ch)
    status = 'OK' if ok5 and n >= need and not dang else 'FAIL'
    print(f'CHUNK {k} {status} V5={ok5} V8={n}/{need} V9={dang}')

# 4) word_appears for new sentences' tags
checks = [
 ("Contrast dye can be hard on your kidneys, which clear metformin.", ['contrast dye', 'hard', 'kidney', 'metformin']),
 ("If you need a stress dose, missing it could put you at risk.", ['need', 'stress', 'dose', 'risk']),
 ("I'll also report this to the surgeon right now.", ['report', 'surgeon']),
 ("Let's recheck her sugar a few minutes after the D50.", ['recheck', 'sugar', 'D50']),
 ("I'll confirm the exact date the stent was placed.", ['confirm', 'exact', 'stent', 'place']),
 ("I'm reporting this to you and anesthesia now.", ['report', 'anesthesia']),
 ("I'm worried that's too high to proceed safely today.", ['worried', 'high', 'proceed', 'safely']),
 ("Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.", ['bed', 'hold', 'blood thinner', 'order']),
 ("We'll manage this — I know it's worrying.", ['manage', 'worry']),
 ("Can we get vitamin K and a reversal agent to the room now?", ['get', 'vitamin', 'reversal agent']),
 ("I'm going to check your blood sugar right away.", ['bleeding']),
]
for en, ws in checks:
    print('APPEARS', en, [(w, v.word_appears(en, w)) for w in ws])
for en in ["The team weighs your clot risk against bleeding during surgery.", "He didn't hold his warfarin and he's bleeding more than expected.",
           "Some of these can increase bleeding, so we need to know.", "I'll write down anything that raises your bleeding risk.",
           "He's bleeding more than we expected for this case.", "A number that high means she's at risk of bleeding."]:
    print('BLEEDING', v.word_appears(en, 'bleeding'))

# 5) slider proposals lengths
sliders = {
 1: (["Let's narrow it down with your last meal.", "Try hard to remember the exact hour for me.", "Please be certain and give me the minute."], 0),
 9: (["Yes, go ahead and turn it off right now.", "Turn the basal down a little for now.", "Don't change it; the team will decide."], 2),
 10: (["You don't need anything extra today.", "I'll tell the team; they'll decide.", "You definitely need a stress dose."], 1),
 15: (["I'll watch it and mention it to you later on.", "I'll draw a stat coag panel and get orders.", "I'll give a reversal agent on my own now."], 1),
 17: (["Maybe someone could look in on her soon.", "Let's just recheck her sugar in a while.", "Can we push D50 and recheck her sugar?"], 2),
 18: (["Let's stop both as planned and move right on.", "Let's just ask him if his cardiologist agreed.", "Let's loop in cardiology before we go on."], 2),
 19: (["I'm telling anesthesia and the surgeon now.", "I'll tell them once this next case is done.", "I'll mention it to someone at the end of the day."], 0),
}
for k, (sc, a) in sliders.items():
    print('SLIDER', k, [len(x) for x in sc], 'ans', a, len(sc[a]))
pos = {}
for si, s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind'] == 'slider':
            a = sliders[si][1] if si in sliders else n['answerAt']
            pos[a] = pos.get(a, 0) + 1
print('SLIDER POS after', pos)
