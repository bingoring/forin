import itertools, re
# (headword, example, chips, decoys, dEn)
P=[
('gently',"I'm going to move your arm gently, so tell me if it pulls.",['gent','ly'],['gem','lee'],['jointly','generally']),
('glasses',"Keeping your glasses and hearing aids nearby helps.",['glass','es'],['gloss'],['classes','grasses']),
('vitals',"Once the bolus is in, I'll recheck his vitals right away.",['vi','tals'],['vee','tells'],['vials','vitamins']),
('bleeding',"Some of these can raise your bleeding risk during surgery.",['bleed','ing'],['blend'],['breeding','blending']),
('living will',"Thank you for telling me about your living will.",['liv','ing','will'],['lev','wall'],['living trust','last will']),
('anesthesia',"This keeps her safe during anesthesia.",['an','es','the','sia'],['amn','thy'],[]),
('brave',"You're being so brave — I'll be right here with you.",['brave'],['brake'],['brash','bare']),
('shift',"Let me lock the wheels before you shift at all.",['shift'],['sift'],['sift','shrink']),
('confusion',"x",['con','fu','sion'],['ken','tion'],[]),
('decision',"I want to make sure the whole team knows your decision.",['de','ci','sion'],['di','tion'],[]),
('isolette',"I'll grab the extra blankets and shut the isolette door.",['iso','lette'],['icy','let'],['isolation','bassinet']),
('accurate',"x",['ac','cu','rate'],['ak','cue'],[]),
('steady',"x",['stead','y'],['steed'],[]),
('check',"You're doing fine — this is just part of our routine check.",['check'],['chuck'],['chess','cheek']),
('bedside',"Paging anesthesia and the surgeon to the bedside.",['bed','side'],['bid','sigh'],['bedrest','bedsore']),
('draw up',"I'll draw up a weight-based fluid bolus now.",['draw','up'],['drag'],['dry up','drag up']),
('heart rate',"His heart rate and cap refill say he's dry.",['heart','rate'],['heard','rare'],['heart sound','heart rhythm']),
('on your own',"Please don't try to move on your own — let us do the work.",['on','your','own'],['owe'],['on your way','on your mark']),
('positive pressure',"I'm ready to help with positive pressure and jaw thrust.",['pos','i','tive','pres','sure'],['pas'],['negative pressure','passive pressure']),
('tell',"Please tell me if you need me to repeat anything.",[],[],['yell','spell']),
('close',"I'll sit close so you can hear me better.",[],[],['apart','aside']),
('write',"I'll write it down if that's easier for you.",[],[],['wipe','wire']),
('back',"Once he's asleep, I'll walk you back out to the waiting area.",[],[],['ahead','away']),
('pull',"I'm going to move your arm gently, so tell me if it pulls.",[],[],['poll','push']),
('fine',"You're doing fine — this is just part of our routine check.",[],[],['faint','firm']),
('eat',"When did she last have anything to eat or drink?",[],[],['heat','seat']),
('allow',"Clear liquids are allowed closer to surgery than solid food.",[],[],['allot','avow']),
('calm',"Let's make this feel like a calm, safe game for him.",[],[],['clammy','plain']),
('soft',"Some kids do better holding something soft from home.",[],[],['sore','stiff']),
('cancel',"A runny nose alone doesn't always mean we have to cancel.",[],[],['conceal','counsel']),
('warm',"I'll bring you a warmed blanket right now.",[],[],['worn','wary']),
('fresh',"I'm getting a fresh set of vitals and an EKG.",[],[],['frail','fierce']),
('high',"His frailty markers put him at high risk today.",[],[],['shy','dry']),
('shut',"I'll grab the extra blankets and shut the isolette door.",[],[],['shout','shun']),
('magic',"The sleepy medicine works like a magic mask, no big needle.",[],[],['manic','tragic']),
('routine',"You're doing fine — this is just part of our routine check.",[],[],['rough','remote']),
('skin',"I'm checking your skin for any fragile or bruised areas.",[],[],['skill','scan']),
]
for h,ex,chips,dec,den in P:
    m=re.search(re.escape(h)+r'\w*',ex,re.I)
    if den and m:
        suf=m.group(0)[len(h):]
        for o in den: print(f'[{h}] '+ex[:m.start()]+o+suf+ex[m.end():])
    if chips:
        target=''.join(chips).lower(); pieces=chips+dec; outs=set()
        for n in range(1,len(pieces)+1):
            for perm in itertools.permutations(range(len(pieces)),n):
                if not any(i>=len(chips) for i in perm): continue
                s=''.join(pieces[i] for i in perm).lower()
                if s==target or (abs(len(s)-len(target))<=2 and s[:2]==target[:2]): outs.add(s)
        print(f'   recomb {h}: {sorted(outs)[:15]}')
