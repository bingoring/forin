"""A 검토(or-positioning) 대안 검증 — 읽기 전용. 대안 en·chunks·words를 검사기 함수로 확인한다."""
import sys, pathlib, yaml, itertools, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-positioning.yaml'))
W = {w['id']: dict(w) for w in D['words']}
W['w-inline'] = {'id': 'w-inline', 'en': 'in line'}

ALT = [
 # K (keyPhrase 대안)
 ('K1 2.1', "Palm up, with the arm in neutral alignment.", ["Palm up,", "with the arm", "in neutral alignment", "."], ['w-palm', 'w-arm', 'w-neutral', 'w-alignment']),
 ('K2 9.2', "Watch his shoulders — he shouldn't slide toward the head.", ["Watch his shoulders", "—", "he shouldn't slide", "toward the head", "."], ['w-watch', 'w-shoulder', 'w-slide']),
 ('K3 15.2', "Do you want me to grab some fluids?", ["Do you want me", "to grab", "some fluids", "?"], ['w-grab', 'w-fluid']),
 ('K4 16.2', "I'm concerned about compartment syndrome — can we lower the legs?", ["I'm concerned", "about compartment syndrome", "— can we lower", "the legs", "?"], ['w-concern', 'w-compartment', 'w-syndrome', 'w-lower', 'w-leg']),
 ('K5 17.2', "Should we get ready to turn him supine if we lose the airway?", ["Should we get ready", "to turn him supine", "if we lose", "the airway", "?"], ['w-ready', 'w-turn', 'w-supine', 'w-lose', 'w-airway']),
 ('K6 20.2', "Move only on the count.", ["Move only", "on the count", "."], ['w-move', 'w-count']),
 ('K6b 20.2', "Move only on the count.", ["Move", "only", "on the count", "."], ['w-move', 'w-count']),
 # S (비KP)
 ('S1 1.3', "I'll place the safety strap above the knees — can you hold his leg?", ["I'll place", "the safety strap", "above the knees", "— can you", "hold his leg", "?"], ['w-strap', 'w-knee', 'w-leg', 'w-hold']),
 ('S2 3.3', "I'll pad under his calves so his heels stay off the mattress.", ["I'll pad", "under his calves", "so", "his heels stay off", "the mattress", "."], ['w-pad', 'w-calf', 'w-heel', 'w-mattress']),
 ('S3 5.4', "Let's make sure nothing moved while he was being induced.", ["Let's make sure", "nothing moved", "while", "he was being induced", "."], ['w-move', 'w-induce']),
 ('S3c 5.4', "His muscles relax after he's induced, so let's check his elbows and heels.", ["His muscles relax", "after he's induced,", "so", "let's check", "his elbows and heels", "."], ['w-induce', 'w-elbow', 'w-heel', 'w-check']),
 ('S3d 5.4', "His muscles relax after he's induced, so let's check his pressure points.", ["His muscles relax", "after he's induced,", "so", "let's check", "his pressure points", "."], ['w-induce', 'w-check', 'w-pressure', 'w-point']),
 ('S4 8.5', "I'll make sure the axillary roll isn't pressing into his armpit.", ["I'll make sure", "the axillary roll", "isn't pressing", "into his armpit", "."], ['w-axillary', 'w-roll', 'w-press']),
 ('S5 9.4', "Let's make sure his arms are secured at his sides before we tilt.", ["Let's make sure", "his arms", "are secured", "at his sides", "before we tilt", "."], ['w-arm', 'w-secure', 'w-tilt']),
 ('S6 10.3', "He's a larger patient — let's get extra hands and the right supports before we position him.", ["He's a larger patient", "— let's get", "extra hands", "and the right supports", "before we position him", "."], ['w-support', 'w-position']),
 ('S7 10.4', "Let's use the bariatric table so we can distribute his weight evenly.", ["Let's use", "the bariatric table", "so we can distribute", "his weight evenly", "."], ['w-bariatric', 'w-table', 'w-distribute', 'w-weight']),
 ('S8 15.4', "Let's tell the surgeon his pressure is dropping.", ["Let's tell", "the surgeon", "his pressure", "is dropping", "."], ['w-pressure', 'w-drop']),
 ('S9 16.5', "Once you give the okay, we'll lower his legs together.", ["Once you give the okay,", "we'll lower", "his legs", "together", "."], ['w-lower', 'w-leg']),
 ('S10 17.5', "If we lose the airway, we'll turn him supine on your call.", ["If we lose", "the airway,", "we'll turn him supine", "on your call", "."], ['w-lose', 'w-airway', 'w-turn', 'w-supine']),
 ('S11 19.4', "I just noticed the pressure on his arm.", ["I just noticed", "the pressure", "on his arm", "."], ['w-notice', 'w-pressure', 'w-arm']),
 ('S12 20.3', "He's got a possible spine injury — we log-roll as one unit on the count.", ["He's got a possible spine injury", "— we log-roll", "as one unit", "on the count", "."], ['w-spine', 'w-injury', 'w-logroll', 'w-unit', 'w-count']),
 ('S13 20.5', "We move only on the count to keep his spine in line.", ["We move only", "on the count", "to keep his spine", "in line", "."], ['w-move', 'w-count', 'w-spine', 'w-inline']),
 # 9-3 keyPhrase 다시 자르기(en 그대로)
 ('R 0.0', "Let's make sure his spine is in neutral alignment.", ["Let's make sure", "his spine", "is in", "neutral alignment", "."], None),
 ('R 1.0', "The safety strap goes about two inches above the knees.", ["The safety strap", "goes", "about two inches", "above the knees", "."], None),
 ('R 2.1keep', "Palm up, so the arm is in a neutral position.", ["Palm up,", "so", "the arm", "is in a neutral position", "."], None),
 ('R 4.2', "Everyone ready before we roll?", ["Everyone ready", "before", "we roll", "?"], None),
 ('R 6.1', "We need enough hands before we flip him prone.", ["We need", "enough hands", "before", "we flip him prone", "."], None),
 ('R 9.1', "Confirm he's secured before we tilt the table down.", ["Confirm", "he's secured", "before", "we tilt the table down", "."], None),
 ('R 12.0', "Let's pad every bony prominence.", ["Let's pad", "every bony prominence", "."], None),
 ('R 12.0b', "Let's pad every bony prominence.", ["Let's", "pad", "every bony prominence", "."], None),
 ('R 13.0', "Keep the joints in a natural, neutral range.", ["Keep the joints", "in a natural, neutral range", "."], None),
 ('R 13.0b', "Keep the joints in a natural, neutral range.", ["Keep", "the joints", "in a natural, neutral range", "."], None),
 ('R 13.2', "Support the limb so it doesn't hang.", ["Support the limb", "so it doesn't hang", "."], None),
 ('R 13.2b', "Support the limb so it doesn't hang.", ["Support", "the limb", "so it doesn't hang", "."], None),
 ('R 14.0', "It's been a while — let's reassess the pressure points.", ["It's been a while", "—", "let's reassess", "the pressure points", "."], None),
 ('R 14.2', "I'll document the position check.", ["I'll document", "the position check", "."], None),
 ('R 14.2b', "I'll document the position check.", ["I'll", "document", "the position check", "."], None),
 ('R 18.1', "Don't move until we all have a firm hold.", ["Don't move", "until", "we all have", "a firm hold", "."], None),
 ('R 18.2', "Lock the bed and the table before we transfer.", ["Lock the bed", "and the table", "before", "we transfer", "."], None),
 ('R 6.2', "Protect the face and eyes with proper padding.", ["Protect", "the face and eyes", "with proper padding", "."], None),
 ('R 15.2keep', "I'll grab fluids and let anesthesia know.", ["I'll grab fluids", "and", "let anesthesia know", "."], None),
 ('R 17.0', "The airway looks displaced and his sats are falling.", ["The airway", "looks displaced", "and his sats", "are falling", "."], None),
 # 비KP 다시 자르기
 ('r 8.4', "Let's check that the down arm has enough support.", ["Let's check", "that", "the down arm", "has enough support", "."], None),
 ('r 14.5', "I'll record what we corrected and who checked it.", ["I'll record", "what we corrected", "and", "who checked it", "."], None),
 ('r 16.4', "Let's watch for any swelling before it gets worse.", ["Let's watch", "for any swelling", "before", "it gets worse", "."], None),
 ('r 18.5', "Everybody needs a firm hold before we transfer him.", ["Everybody needs", "a firm hold", "before", "we transfer him", "."], None),
 ('r 6.4', "Make sure we have enough staff before we turn him prone.", ["Make sure", "we have enough staff", "before", "we turn him prone", "."], None),
 ('r 10.5', "Make sure we have enough staff before we turn a patient this size.", ["Make sure", "we have enough staff", "before we turn", "a patient this size", "."], None),
 ('r 1.5', "I'll check the strap again once the legs are positioned.", ["I'll check", "the strap again", "once", "the legs are positioned", "."], None),
]
print('## 대안 문장 검증')
for key, en, ch, words in ALT:
    fl = []
    if not V.assembles_to(ch, en): fl.append('V5')
    m, need = V.meaningful_chunks(ch), V.min_chunks_for(en)
    if m < need: fl.append(f'V8({m}<{need})')
    if V.dangling_chunks(ch): fl.append(f'V9{V.dangling_chunks(ch)}')
    for w in words or []:
        if not V.word_appears(en, W[w]['en']): fl.append(f'WORD-MISS:{w}')
    print(f"{key}: {'OK' if not fl else fl}  meaningful={m} min={need}  | {' / '.join(ch)}")

print('\n## 헤드워드 notice')
print('  word_appears(19.4 새 문장, notice):', V.word_appears("I just noticed the pressure on his arm.", "notice"))
print('\n## slider 고친 뒤 정답 위치·가장 긴 정답')
import copy, collections
SL = {1: (["Is it snug but not too tight?", "Is it tight enough that he can't move?", "Pull it as tight as it goes, okay?"], 0),
      5: (None, 1),
      9: (["Is he all set for the tilt?", "Is he secured against sliding on the table?", "Secured, arms tucked, pad under him: tilt?"], 2),
      10: (["Do we have enough people?", "Enough people, and a table rated for him?", "Staff, rated table, straps, and lift: all set?"], 0),
      13: (["Is his neck in a neutral range?", "Neck neutral, shoulders down, arms under 90?", "Let's recheck every joint from head to toe."], 0),
      15: (["His pressure dropped right after we repositioned.", "Pressure dropped after the turn — I'll start fluids.", "Pressure's crashing — I'm putting him flat and running fluids wide."], 0),
      17: (["Something's wrong with the airway.", "The tube looks shifted and sats are falling.", "Tube shifted, sats falling — I'll re-tape the tube."], 1),
      19: (["His arm slipped off the board and was compressed.", "Arm's compressed — should I wait to move it?", "Arm's compressed — let's leave it till we close."], 0)}
pos = collections.Counter(); longest = 0; n = 0
for i, s_ in enumerate(D['situations']):
    for nu in s_['nuance']:
        if nu['kind'] != 'slider': continue
        sc, at = list(nu['scale']), nu['answerAt']
        if i in SL:
            if SL[i][0]: sc = SL[i][0]
            at = SL[i][1]
        n += 1; pos[at] += 1
        if len(sc[at]) >= max(len(x) for x in sc) and len(set(len(x) for x in sc)) > 1:
            longest += 1; print(f'  정답이 가장 긴 slider: {i} {sc[at]!r}')
print(f'  위치 {dict(sorted(pos.items()))} · 정답이 가장 긴 것 {longest}/{n}')
