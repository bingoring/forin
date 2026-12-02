import sys
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools')
import verify_lesson_content as v
P = [
 # (label, en, chunks, words-en)
 ('S 3.4', "Most of his doses are calculated from his weight, not his age.", ["Most of his doses","are calculated","from his weight",",","not his age","."], ['dose','calculate','weight']),
 ('S 9.3', "The cream takes a while to start working.", ["The cream takes","a while","to start","working","."], ['cream']),
 ('S 10.4', "It also helps if your family tells us about any sudden confusion.", ["It also helps","if","your family tells us","about any sudden confusion","."], ['sudden','confusion','help']),
 ('S 11.3', "A runny nose doesn't always mean we cancel — anesthesia will decide.", ["A runny nose","doesn't always mean","we cancel","—","anesthesia will decide","."], ['cancel','anesthesia']),
 ('S 12.4', "We'll keep checking your temperature throughout your surgery.", ["We'll keep checking","your temperature","throughout your surgery","."], ['check','temperature']),
 ('S 15.4', "I'll stay with you while the surgeon explains everything.", ["I'll stay","with you","while the surgeon explains","everything","."], ['stay','surgeon','explain']),
 ('S 16.4', "Here's the succinylcholine — I'll note the time you push it.", ["Here's","the succinylcholine","—","I'll note the time","you push it","."], ['push','note']),
 ('S 17.3', "His labs and function scores are worse than the chart summary suggests.", ["His labs","and function scores","are worse","than the chart summary suggests","."], ['lab','score']),
 ('S 18.4', "Once the bolus is in, I'll recheck his vitals right away.", ["Once the bolus is in",",","I'll recheck","his vitals","right away","."], ['bolus','recheck','vital','vitals']),
 ('S 20.4', "I'll grab the extra blankets and shut the isolette door.", ["I'll grab","the extra blankets","and shut","the isolette door","."], ['grab','blanket','shut','isolette']),
 ('K 16.0', "I'm ready to help with positive pressure and jaw thrust.", ["I'm ready","to help","with positive pressure","and jaw thrust","."], ['ready','help','positive','pressure','jaw','thrust']),
 ('K 17.2', "I want the whole team to weigh in on this plan.", ["I want","the whole team","to weigh in","on this plan","."], ['team','plan']),
 ('K 15.0', "Once we confirm you're his proxy, you can consent on his behalf.", ["Once we confirm","you're his proxy",",","you can consent","on his behalf","."], ['confirm','proxy','consent','behalf']),
 ('K 1.0', "If anesthesia agrees, you can stay with him until he's asleep.", ["If anesthesia agrees",",","you can stay","with him","until he's asleep","."], ['anesthesia','stay','asleep']),
 ('K 7.1', "If anesthesia agrees, you can stay right beside him until he's asleep.", ["If anesthesia agrees",",","you can stay","right beside him","until he's asleep","."], ['anesthesia','stay','beside','asleep']),
 ('K 16.1alt', "Succinylcholine is drawn up and ready if you need it.", ["Succinylcholine","is drawn up","and ready","if you need it","."], ['draw','ready','draw up']),
 ('K 13.0alt', "The sleepy medicine works like a magic mask — you just breathe.", ["The sleepy medicine","works like","a magic mask","—","you just breathe","."], ['sleepy','medicine','magic','mask']),
 # KP chunk reports
 ('R 1.1', "I'll walk you through what to expect in the room.", ["I'll","walk you through","what to expect","in the room","."], []),
 ('R 2.0', "I'm checking your skin for any fragile or bruised areas.", ["I'm checking","your skin","for","any fragile or bruised areas","."], []),
 ('R 5.1', "Clear liquids and solids have different cutoff times.", ["Clear liquids and solids","have","different cutoff times","."], []),
 ('R 6.0', "Let's go through each medication one at a time.", ["Let's go through","each medication","one at a time","."], []),
 ('R 6.2', "I'll flag any that could interact with anesthesia.", ["I'll flag","any","that could interact","with anesthesia","."], []),
 ('R 7.0', "We can bring his favorite toy into the room.", ["We","can bring","his favorite toy","into the room","."], []),
 ('R 7.1', "You'll stay right beside him until he's asleep.", ["You'll stay","right beside him","until he's asleep","."], []),
 ('R 7.2', "Let's make this feel like a calm, safe game for him.", ["Let's make this","feel like","a calm, safe game","for him","."], []),
 ('R 10.1', "We'll take steps to lower the risk of delirium.", ["We'll","take steps","to lower","the risk of delirium","."], []),
 ('R 10.2', "Keeping your glasses and hearing aids nearby helps.", ["Keeping","your glasses and hearing aids","nearby","helps","."], []),
 ('R 13.1', "You'll take a nap and wake up when it's all done.", ["You'll take a nap","and wake up","when","it's all done","."], []),
 ('R 14.0', "Thank you for telling me about your living will.", ["Thank you","for telling me","about","your living will","."], []),
 ('R 14.1', "Let's make sure your wishes are on the record for today.", ["Let's make sure","your wishes","are","on the record","for today","."], []),
 ('R 16.1', "Succinylcholine is drawn up and ready.", ["Succinylcholine","is drawn up","and ready","."], []),
 ('R 16.2', "I'm calling for backup and the difficult airway cart.", ["I'm calling","for backup","and","the difficult airway cart","."], []),
 ('R 17.2', "I want anesthesia to weigh in on this plan.", ["I want","anesthesia","to weigh in","on this plan","."], []),
 ('R 18.2', "Let's hold induction until his volume improves.", ["Let's hold","induction","until","his volume improves","."], []),
 ('R 19.1', "I'm getting a fresh set of vitals and an EKG.", ["I'm getting","a fresh set of vitals","and","an EKG","."], []),
 ('R 20.0', "I'm raising the room and warmer temperature now.", ["I'm raising","the room and warmer temperature","now","."], []),
 ('R 20.1', "Let's wrap her and use warmed fluids and gases.", ["Let's","wrap her","and use","warmed fluids and gases","."], []),
 # non-KP chunk fixes
 ('C 0.4', "Can you tell me in your own words what we just talked about?", ["Can you tell me","in your own words","what","we just talked about","?"], []),
 ('C 0.5', "I'll write it down if that's easier for you.", ["I'll write it down","if","that's easier","for you","."], []),
 ('C 1.3', "You'll wear a gown and mask like the rest of the team.", ["You'll wear","a gown and mask","like","the rest of the team","."], []),
 ('C 1.4', "Once he's asleep, I'll walk you back out to the waiting area.", ["Once he's asleep",",","I'll walk you","back out","to the waiting area","."], []),
 ('C 2.3', "Your skin looks a little thinner than it used to.", ["Your skin looks","a little thinner","than","it used to","."], []),
 ('C 3.3', "Can you tell me the last time he was weighed?", ["Can you","tell me","the last time","he was weighed","?"], []),
 ('C 7.3', "Some kids do better holding something soft from home.", ["Some kids","do better","holding something soft","from home","."], []),
 ('C 9.4', "She might feel a quick pinch, but it won't last long.", ["She might feel","a quick pinch",",","but","it won't last long","."], []),
 ('C 11.4', "I'll let the anesthesia team know what you told me.", ["I'll let","the anesthesia team","know","what you told me","."], []),
 ('C 20.3', "Her temp dropped almost a full degree in ten minutes.", ["Her temp","dropped","almost a full degree","in ten minutes","."], []),
]
for lab,en,ch,ws in P:
    ok_join = v.chunks_join(ch)==en
    dang = v.dangling_chunks(ch)
    m = v.meaningful_chunks(ch); need=v.min_chunks_for(en)
    wa = {w: v.word_appears(en,w) for w in ws}
    flag = '' if (ok_join and not dang and m>=need and all(wa.values())) else '  <<< PROBLEM'
    print(f'{lab}: join={ok_join} dangling={dang} chunks={m}/{need} words={wa}{flag}')
    if not ok_join: print('   got:', v.chunks_join(ch))
# headword phrase checks
for en,h in [("Thank you for telling me about your living will.","living will"),("Succinylcholine is drawn up and ready.","draw up"),("I'll draw up a weight-based fluid bolus now.","draw up"),("Keeping your glasses and hearing aids nearby helps.","glasses"),("Once he's bolused, recheck his vitals right away.","vitals"),("I'm getting a fresh set of vitals and an EKG.","vitals"),("Some of these can raise your bleeding risk during surgery.","bleeding"),("His heart rate and cap refill say he's dry.","heart rate"),("He's tachycardic, with a heart rate over one-eighty.","heart rate"),("Please don't try to move on your own — let us do the work.","on your own"),("I'll apply positive pressure and jaw thrust now.","positive pressure"),("I'm ready to help with positive pressure and jaw thrust.","positive pressure")]:
    print(h, '|', v.word_appears(en,h))
