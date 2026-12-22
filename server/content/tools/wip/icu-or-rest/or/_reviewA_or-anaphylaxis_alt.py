"""A 검토 1단계(or-anaphylaxis) — 대안 en·chunks 검증(V5·V8·V9, words 유지). 읽기 전용(base만 읽음)."""
import sys, pathlib, yaml
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'base-or-anaphylaxis.yaml'))
W = {w['id']: w for w in D['words']}
S = {f'{i}.{j}': t for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences'])}
use = Counter(w for t in S.values() for w in t['words'])
K = {  # 바꾸기·선택지 대안: 키 → (en, chunks, 더할 words)
 '1.1': ("Latex is a less common cause now, but still a risk.", ["Latex is", "a less common cause", "now", ", but still a risk", "."], []),
 '2.1alt': ("Do you want a syringe drawn up and labeled?", ["Do you want", "a syringe", "drawn up", "and labeled", "?"], []),
 '4.2alt': ("Skin signs can be the first clue, or never show.", ["Skin signs", "can be", "the first clue", ", or never show", "."], []),
 '5.0': ("Set up for 100 percent oxygen in case we need it.", ["Set up", "for 100 percent oxygen", "in case", "we need it", "."], []),
 '6.1': ("I'll tell the surgeon — want me to open the fluids?", ["I'll tell", "the surgeon", "— want me", "to open the fluids", "?"], []),
 '7.2': ("I'm worried about bronchospasm, let's escalate.", ["I'm worried", "about bronchospasm", ", let's escalate", "."], []),
 '7.1altC': ("Is it getting hard to ventilate her?", ["Is it getting", "hard", "to ventilate her", "?"], []),
 '8.1': ("Clamp the antibiotic and swap the IV tubing.", ["Clamp the antibiotic", "and swap", "the IV tubing", "."], ['w-iv']),
 '8.2alt': ("Get any latex away from her too.", ["Get any latex", "away from her", "too", "."], []),
 '9.1': ("I'm stopping the infusion and noting the dose and time.", ["I'm stopping", "the infusion", "and noting", "the dose and time", "."], []),
 '9.2': ("Should we start the anaphylaxis pathway?", ["Should we", "start", "the anaphylaxis pathway", "?"], []),
 '12.1': ("She has severe hypotension, so this is at least grade three.", ["She has", "severe hypotension", ", so this is", "at least grade three", "."], []),
 '12.1alt': ("She has hypotension, so this is at least grade two.", ["She has hypotension", ", so this is", "at least", "grade two", "."], []),
 '12.2alt': ("The grade helps guide the epi dose.", ["The grade", "helps guide", "the epi dose", "."], []),
 '13.2': ("Squeeze the bags and get pressure bags ready.", ["Squeeze the bags", "and get", "pressure bags ready", "."], []),
 '15.0': ("Anesthesia says it's anaphylactic shock — get the epi drawn.", ["Anesthesia says", "it's anaphylactic shock", "— get", "the epi drawn", "."], ['w-anesthesia']),
 '15.1': ("Stop all triggers while anesthesia goes to 100 percent oxygen.", ["Stop", "all triggers", "while anesthesia goes", "to 100 percent oxygen", "."], ['w-anesthesia']),
 '16.0': ("Tell me when you push epi, and I'll note the dose and time.", ["Tell me", "when you push epi", ", and I'll note", "the dose and time", "."], ['w-tell']),
 '16.1': ("Do you want to repeat it every few minutes if she doesn't respond?", ["Do you want", "to repeat it", "every few minutes", "if she doesn't respond", "?"], []),
 '16.2': ("I'll read the dose back so we're closed-loop.", ["I'll read", "the dose back", "so we're closed-loop", "."], []),
 '17.0alt': ("Pulse is fading, get on the chest for compressions.", ["Pulse", "is fading", ", get on the chest", "for compressions", "."], ['w-chest']),
 '17.2': ("Let's assign roles — anesthesia owns the airway.", ["Let's assign roles", "— anesthesia", "owns the airway", "."], ['w-anesthesia']),
 '18.2': ("Be ready for a surgical airway in case we can't intubate.", ["Be ready", "for a surgical airway", "in case", "we can't intubate", "."], []),
 '19.0': ("If she's refractory, do you want an epi or norepi drip?", ["If she's refractory", ", do you want", "an epi", "or norepi drip", "?"], []),
 '19.1': ("Should we consider glucagon if she's on beta blockers?", ["Should we", "consider", "glucagon", "if she's on beta blockers", "?"], []),
 '19.2': ("I'll keep the fluids running alongside the pressor.", ["I'll keep", "the fluids running", "alongside the pressor", "."], []),
 '20.1': ("Keep the drips running while anesthesia keeps the airway secured.", ["Keep", "the drips running", "while anesthesia", "keeps the airway secured", "."], ['w-anesthesia']),
 # (나) 상대를 바꾸지 않을 때 쓰는 en
 '15.0na': ("Should I get the epi drawn for anaphylactic shock?", ["Should I", "get", "the epi drawn", "for anaphylactic shock", "?"], []),
 '15.1na': ("I'm stopping all triggers — are we at 100 percent oxygen?", ["I'm stopping", "all triggers", "— are we", "at 100 percent oxygen", "?"], []),
 '15.2na': ("I'm calling for help and starting the algorithm.", ["I'm calling for help", "and starting", "the algorithm", "."], []),
 '17.0na': ("Pulse is fading, I'm ready to start compressions.", ["Pulse is fading", ", I'm ready", "to start compressions", "."], ['w-start', 'w-ready']),
 '17.1na': ("I'm getting the defibrillator pads on now.", ["I'm getting", "the defibrillator pads", "on now", "."], []),
 '17.2na': ("Can you assign roles and say who owns the airway?", ["Can you", "assign roles", "and say", "who owns the airway", "?"], []),
 '18.1na': ("I'm getting the difficult airway cart and a smaller tube.", ["I'm getting", "the difficult airway cart", "and", "a smaller tube", "."], []),
 '18.2na': ("Do you want a surgical airway set up in case we can't intubate?", ["Do you want", "a surgical airway set up", "in case", "we can't intubate", "?"], ['w-set']),
 '20.1na': ("I'll keep the drips running while you keep the airway secured.", ["I'll keep", "the drips running", "while you keep", "the airway secured", "."], []),
 '20.2na': ("I'll bring epi and the transport monitor for the trip.", ["I'll bring", "epi", "and the transport monitor", "for the trip", "."], []),
 '5.1na': ("Are the circuit and the bag ready?", ["Are", "the circuit", "and the bag", "ready", "?"], []),
 '13.0na': ("Both IVs are wide open.", ["Both IVs", "are", "wide open", "."], []),
 '5.0na': ("Are we set up for 100 percent oxygen in case we need it?", ["Are we set up", "for 100 percent oxygen", "in case", "we need it", "?"], []),
 '7.2na': ("I'm worried about bronchospasm — should we escalate?", ["I'm worried", "about bronchospasm", "— should we escalate", "?"], []),
}
C = {  # en 그대로, chunks만
 '2.0': ["Where's", "the epi", "if we need it fast", "?"],
 '2.2': ["The code cart", "is", "right outside the door", "."],
 '4.1': ["Check", "areas", "the drapes are hiding", "."],
 '5.1': ["Check", "the circuit and the bag", "are ready", "."],
 '6.0': ["Pressure's", "falling", "and heart rate's climbing", "."],
 '7.0': ["There's", "wheezing", "and rising airway pressures", "."],
 '7.1': ["It's getting", "hard", "to ventilate her", "."],
 '8.0': ["Stop", "whatever", "we just started", "."],
 '14.2': ["Have", "epi and fluids", "stay", "at the bedside", "."],
 '18.0': ["The airway", "is edematous", "and closing", "."],
 '20.1': ["Keep", "the drips running", "and the airway secured", "."],
 '3.2': ["Early recognition", "buys", "us time", "."],
 '16.1': ["Repeat", "every few minutes", "if she doesn't respond", "."],
 '17.1': ["Get", "the defibrillator pads", "on now", "."],
 '18.2': ["Be ready", "for a surgical airway", "if", "we can't intubate", "."],
 '16.2': ["Read", "the dose back", "so we're closed-loop", "."],
 '19.1': ["Consider", "glucagon", "if she's on beta blockers", "."],
}
def chk(en, ch):
    p = []
    if not V.assembles_to(ch, en): p.append('V5 ' + V.chunks_join(ch))
    if V.meaningful_chunks(ch) < V.min_chunks_for(en): p.append(f'V8 {V.meaningful_chunks(ch)}<{V.min_chunks_for(en)}')
    if V.dangling_chunks(ch): p.append(f'V9 {V.dangling_chunks(ch)}')
    return p
print('== 대안 en')
for k, (en, ch, add) in K.items():
    base = '.'.join([k.split('.')[0], k.split('.')[1][0]])
    t = S[base]; p = chk(en, ch)
    bad = [w for w in add if w not in W or not V.word_appears(en, W[w]['en'])]
    lost = [f"{w}(남는 쓰임 {use[w]-1})" for w in t['words'] if not V.word_appears(en, W[w]['en'])]
    keep = [w for w in t['words'] if V.word_appears(en, W[w]['en'])] + add
    print(k, 'OK' if not p else p, '| words', keep, '| 빠짐', lost, '| 더할 것 문제', bad)
print('== chunks만')
for k, ch in C.items():
    p = chk(S[k]['en'], ch); print(k, 'OK' if not p else p, S[k]['chunks'], '->', ch)
