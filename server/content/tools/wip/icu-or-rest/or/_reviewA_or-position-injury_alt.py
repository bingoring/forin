import sys, yaml, json, copy
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v
D=yaml.safe_load(open('or-position-injury.yaml'))
bank={w['id']:w for w in D['words']}
def chk(tag, en, chunks, words=None):
    ok5=v.assembles_to(chunks,en); n=v.meaningful_chunks(chunks); m=v.min_chunks_for(en); dang=v.dangling_chunks(chunks)
    bad=[]
    for wid in (words or []):
        if wid not in bank: bad.append(wid+':NOT IN BANK')
        elif not v.word_appears(en, bank[wid]['en']): bad.append(wid+':V2')
    st='OK' if ok5 and n>=m and not dang and not bad else 'FAIL'
    print(f"{st} {tag}: V5={ok5} chunks={n}>=min{m} V9={dang} words={bad or 'ok'} | {en}")
# ---- KP alternatives (9-2)
ALT={
 'K1 0.0':("On arm boards, keep the forearms supinated to protect the ulnar nerve.",
           ["On arm boards,","keep the forearms supinated","to protect","the ulnar nerve","."],
           ['w-board','w-forearm','w-supinate','w-protect','w-ulnar','w-nerve']),
 'K2 15.1':("I can't say yet what's causing the numbness.",
           ["I can't say yet","what's causing","the numbness","."],['w-numbness']),
 'K3 18.2':("Let's notify the team and ask whether to send a CK.",
           ["Let's notify","the team","and ask whether","to send a CK","."],['w-notify','w-team','w-send','w-ck']),
 'K4 19.1':("After a case this long, we check every pressure point.",
           ["After a case this long,","we check","every pressure point","."],['w-check','w-pressure','w-point']),
}
for k,(en,ch,w) in ALT.items(): chk(k,en,ch,w)
# ---- non-KP sentence fixes (5-1)
S={
 'S1 0.3':("I'll keep both palms turned up on the arm boards.",
           ["I'll keep","both palms","turned up","on the arm boards","."],['w-palm','w-board']),
 'S1b 0.3 (tuck scene)':("I'll tuck both arms with the palms facing the body.",
           ["I'll tuck","both arms","with the palms","facing the body","."],['w-tuck','w-palm']),
 'S2 7.4':("Let's note the time and reassess again at the next pause.",
           ["Let's note","the time","and reassess again","at the next pause","."],['w-note','w-reassess']),
}
for k,(en,ch,w) in S.items(): chk(k,en,ch,w)
# ---- chunk re-splits (en unchanged)
sents={f"{i}.{j}":t for i,s in enumerate(D['situations']) for j,t in enumerate(s['sentences'])}
RS={
 # non-KP
 '3.4':["I'll make sure","nothing heavy","rests","on his face","."],
 '6.3':["Let's check","the arm angle","is","under ninety degrees","."],
 '9.3':["I'll check","the sacrum and heels","for","any early skin breakdown","."],
 '12.4':["I'll check","her fingers and toes","for","any color change","."],
 '13.4':["Let's watch","for","any early signs","of poor circulation","."],
 '17.4':["Let's call","the surgeon","now","before it gets worse","."],
 '19.4':["Let's write it all down","clearly","before","the next nurse takes over","."],
 '16.4':["I'll note","the time this started","and call","the doctor","now","."],
 '18.4':["I'll notify","the surgeon","and document","the finding","now","."],
 '20.4':["I'll file","the report","today","and update the team","at handoff","."],
 '11.4':["We'll assess","his body habitus","and adjust","the padding","early","."],
 # KP (9-3)
 '0.2':["Make sure","the arm","isn't pressing","against the rail","."],
 '1.2':["No hard surface","should press","against the lateral leg","."],
 '2.1':["Heels, elbows,","sacrum,","and back of the head","."],
 '3.2':["Nothing","should rest","against the eyes","."],
 '4.0':["Let me make sure","the ear","isn't folded under","."],
 '4.2':["Nothing","on the face","is being pinched","."],
 '9.2':["Add","padding","under the sacrum","."],
 '11.0':["This patient is thin,","so bony prominences","are","at higher risk","."],
 '12.0':["She's diabetic","with","compromised circulation","."],
 '13.2':["I'll recheck","perfusion","periodically","."],
 '16.0':["Tell me","exactly","what you can","and can't see","."],
 '17.1':["Pain","is out of proportion","to the exam","."],
 '17.2':["We need","to escalate this","immediately","."],
 '18.0':["The urine","is dark,","tea-colored","."],
 '19.2':["Document findings","before","we hand off","."],
 '8.2':["Let me recheck","the headrest","position","."],
 '0.0':["Keep","the forearms","supinated","to protect the ulnar nerve","."],
}
for k,ch in RS.items():
    t=sents[k]; chk('chunks '+k+(' KP' if k in ('0.0','0.2','1.2','2.1','3.2','4.0','4.2','9.2','11.0','12.0','13.2','16.0','17.1','17.2','18.0','19.2','8.2') else ''), t['en'], ch, t['words'])
    print('      now:', t['chunks'])
print('---- round 2')
chk('K4 19.1 v2',"After a long case like this, we check every pressure point.",["After a long case","like this,","we check","every pressure point","."],['w-check','w-pressure','w-point'])
chk('chunks 4.0 KP v2',sents['4.0']['en'],["Let me","make sure","the ear","isn't folded under","."],sents['4.0']['words'])
chk('chunks 15.1 KP (K2 유지 시)',sents['15.1']['en'],["Some positioning-related numbness","can happen","and often improves","."],sents['15.1']['words'])
chk('chunks 7.0 KP',sents['7.0']['en'],sents['7.0']['chunks'],sents['7.0']['words'])
