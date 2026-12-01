import sys
sys.path.insert(0,'/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools')
import verify_lesson_content as v
C=[
# non-KP fixes (S)
("S 19.3","Tell me what's scaring you, and I'll let the team know.",["Tell me","what's scaring you",", and I'll","let the team know","."]),
("S 19.3b","It's okay to be scared — tell me what's scaring you.",["It's okay","to be scared","— tell me","what's scaring you","."]),
("S 18.3","Breathing fast can make your fingers tingle.",["Breathing fast","can make","your fingers","tingle","."]),
("S 13.3","I'll explain everything, and the interpreter will tell you in your language.",["I'll explain","everything",", and the interpreter","will tell you","in your language","."]),
("S 7.3","I can ask the anesthesia team to come talk with you about it.",["I can ask","the anesthesia team","to come talk with you","about it","."]),
("S 15.3","You're not alone, and this will pass.",["You're not alone",", and this","will pass","."]),
("S 0.4","I'll be right here with you until we go back.",["I'll be","right here","with you","until we go back","."]),
("S 0.5","We'll take things one step at a time.",["We'll","take things","one step at a time","."]),
("S 1.4","I know waiting is the hardest part.",["I know","waiting","is the hardest part","."]),
("S 3.5","Each breath will help your body relax a little more.",["Each breath","will help your body","relax","a little more","."]),
("S 5.4","We'll let you know each step as it happens.",["We'll","let you know","each step","as it happens","."]),
("S 6.4","Please tell us the moment something starts to hurt.",["Please tell us","the moment","something","starts to hurt","."]),
("S 7.4","Someone is always watching your heart and your breathing.",["Someone","is always watching","your heart","and your breathing","."]),
("S 8.4","I'm going to check on your pain often today.",["I'm going to","check on your pain","often","today","."]),
("S 14.4","The team is moving as quickly as they safely can.",["The team","is moving","as quickly","as they safely can","."]),
("S 15.4","Let your body relax with each breath out.",["Let your body","relax","with each breath out","."]),
("S 18.4","Let's slow everything down, one breath at a time.",["Let's","slow everything down",", one breath","at a time","."]),
# KP alternatives (K)
("K 7.1","Your anesthesia team can explain how they keep you safe.",["Your anesthesia team","can explain","how","they keep you safe","."]),
("K 7.2","They're trained to help you wake up as smoothly as possible.",["They're trained","to help you","wake up","as smoothly as possible","."]),
("K 4.2","Once you're settled in recovery, we'll bring him to see you.",["Once you're settled","in recovery",", we'll bring him","to see you","."]),
("K 19.1","The mask gives you oxygen while you fall asleep.",["The mask","gives you oxygen","while you","fall asleep","."]),
("K 9.0","Of course — I'll let the team know you'd like time to pray.",["Of course","— I'll let the team know","you'd like time","to pray","."]),
# KP chunk report alternatives (current en)
("R 0.1","First we'll take you back, then the anesthesia team will get you comfortable.",["First we'll take you back",", then the anesthesia team","will get you comfortable","."]),
("R 0.2","You'll wake up in the recovery room when it's all done.",["You'll wake up","in the recovery room","when","it's all done","."]),
("R 2.0","It sounds like a lot is on your mind right now.",["It sounds like","a lot","is on your mind","right now","."]),
("R 2.2","I'm right here, and you can tell me whatever you're feeling.",["I'm right here",", and","you can tell me","whatever you're feeling","."]),
("R 3.0","Let's take a slow breath in together through your nose.",["Let's take","a slow breath in","together","through your nose","."]),
("R 3.1","Now breathe out gently, like you're blowing out a candle.",["Now breathe out gently",", like","you're blowing out","a candle","."]),
("R 3.2","You're doing great — let's do that a few more times.",["You're doing great","— let's","do that","a few more times","."]),
("R 5.1","A nurse will be watching you closely as the anesthesia wears off.",["A nurse will be watching you","closely","as","the anesthesia wears off","."]),
("R 7.1","Modern anesthesia is very safe and carefully controlled.",["Modern anesthesia","is very safe","and","carefully controlled","."]),
("R 8.0","That sounds like a really frightening experience last time.",["That sounds","like","a really frightening experience","last time","."]),
("R 8.2","We'll listen to you closely and stay ahead of your pain this time.",["We'll listen to you","closely","and stay ahead of your pain","this time","."]),
("R 10.1","Let me focus on what matters most for you today.",["Let me focus","on what matters most","for you","today","."]),
("R 10.2","Your surgeon can answer the more detailed medical questions.",["Your surgeon","can answer","the more detailed","medical questions","."]),
("R 11.2","I'm here whenever you feel like talking.",["I'm here","whenever","you feel like talking","."]),
("R 12.0","The sleepy air smells a little funny, but it doesn't hurt at all.",["The sleepy air smells","a little funny",", but","it doesn't hurt at all","."]),
("R 12.1","You can hold your teddy bear the whole time.",["You can hold","your teddy bear","the whole time","."]),
("R 13.0","I'm going to bring an interpreter so we understand each other clearly.",["I'm going to bring","an interpreter","so we understand each other","clearly","."]),
("R 13.1","Please take your time — we're in no rush.",["Please take","your time","— we're","in no rush","."]),
("R 13.2","I want to make sure you feel safe and informed.",["I want to","make sure","you feel","safe and informed","."]),
("R 16.0","It's your right to change your mind, and I'll respect that.",["It's your right","to change your mind",", and","I'll respect that","."]),
("R 16.2","I'll let your surgeon know so we can talk it through together.",["I'll let your surgeon know","so","we can talk it through","together","."]),
("R 17.0","I'm really glad you told me how you're feeling.",["I'm really glad","you told me","how","you're feeling","."]),
("R 18.2","The tingling will ease as your breathing settles.",["The tingling","will ease","as","your breathing settles","."]),
("R 5.0","You'll wake up in the recovery room, or PACU, right after surgery.",["You'll wake up","in the recovery room",", or PACU",", right after surgery","."]),
]
for tag,en,ch in C:
    j=v.chunks_join(ch)==en
    m=v.meaningful_chunks(ch); need=v.min_chunks_for(en)
    dang=v.dangling_chunks(ch)
    print(f"{tag:8} V5={'ok' if j else 'FAIL'} V8={m}/{need}{'' if m>=need else ' FAIL'} V9={'ok' if not dang else dang} | {' / '.join(ch)}")
print('--- word_appears')
W=[("Let's take a slow breath in together through your nose.","breath"),("Take slow breaths, we're right here with you.","breath"),
("I'm right here, and you can tell me whatever you're feeling.","feel"),("You don't have to hide what you're feeling from me.","feel"),
("No one should go through surgery feeling unheard.","feel"),("I'm really glad you told me how you're feeling.","feel"),
("I'm going to bring an interpreter so we understand each other clearly.","each other"),("A nurse will be watching you closely as the anesthesia wears off.","wear off"),
("I need to report this to the team right away.","right away"),("Breathing fast can make your fingers tingle.","breathe"),("Breathing fast can make your fingers tingle.","finger"),("Breathing fast can make your fingers tingle.","tingle"),
("It's okay to be scared — tell me what's scaring you.","scared"),("Tell me what's scaring you, and I'll let the team know.","let"),("Tell me what's scaring you, and I'll let the team know.","tell"),
("I'll explain everything, and the interpreter will tell you in your language.","explain"),("I'll explain everything, and the interpreter will tell you in your language.","language"),("I'll explain everything, and the interpreter will tell you in your language.","tell"),
("I can ask the anesthesia team to come talk with you about it.","ask"),("I can ask the anesthesia team to come talk with you about it.","talk"),
("Your anesthesia team can explain how they keep you safe.","keep"),("Your anesthesia team can explain how they keep you safe.","explain"),
("They're trained to help you wake up as smoothly as possible.","train"),("They're trained to help you wake up as smoothly as possible.","smoothly"),("They're trained to help you wake up as smoothly as possible.","wake"),
("Once you're settled in recovery, we'll bring him to see you.","bring"),("Once you're settled in recovery, we'll bring him to see you.","recovery"),
("The mask gives you oxygen while you fall asleep.","asleep"),("The mask gives you oxygen while you fall asleep.","give"),
("Of course — I'll let the team know you'd like time to pray.","pray"),("Of course — I'll let the team know you'd like time to pray.","let"),
("I'll be right here with you until we go back.","back"),
]
for s,w in W: print(f"{w:12} {v.word_appears(s,w)}  | {s}")
