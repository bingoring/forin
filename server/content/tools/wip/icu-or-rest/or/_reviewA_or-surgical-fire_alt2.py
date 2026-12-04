"""A 검토(or-surgical-fire) chunks 대안 2차 검증 — 읽기 전용."""
import sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-surgical-fire.yaml'))
ALT = {
 '0.3': ["Let's", "stay aware", "of the fire triangle", "throughout the case", "."],
 '1.4': ["We should confirm", "this", "before", "the surgeon starts cutting", "."],
 '4.3': ["Let's leave", "a small gap", "so", "oxygen can vent", "."],
 '5.3': ["I'll point out", "the extinguisher", "on my way in", "."],
 '6.3': ["This is", "an airway case", ", so", "let's be extra careful", "."],
 '7.3': ["I'll", "check", "under the patient's back", "for any pooling", "."],
 '7.4': ["Let's", "make sure", "nothing is wet", "before we start", "."],
 '8.4': ["Let's speak up", "so", "the whole team hears", "."],
 '9.4': ["Let's put on", "eye protection", "before", "the laser fires", "."],
 '10.3': ["This is", "a head and neck case", "near the oxygen source", "."],
 '12.3': ["I'll call it out", "every time", "before", "I activate it", "."],
 '13.4': ["Let's share", "this risk", "with the whole team", "."],
 '14.3': ["During time-out", ", let's score", "this case's fire risk", "."],
 '19.4': ["I'll call for help", "while", "you pull", "the alarm", "."],
 '19.4b': ["I'll", "call for help", "while you", "pull the alarm", "."],
 '20.4': ["Let's watch", "closely", "for any signs of swelling", "."],
 # KP 보고만
 '1.0': ["What's", "the current oxygen concentration", "?"],
 '2.1': ["Let's", "wait", "the full dry time", "the manufacturer recommends", "."],
 '5.0': ["Let's confirm", "where the saline and extinguisher", "are", "."],
 '5.1': ["Everyone", "should know", "our fire response plan", "."],
 '6.0': ["Airway cases", "carry", "a high fire risk", "with oxygen", "."],
 '9.1': ["Can we lower", "the oxygen", "before", "the laser fires", "?"],
 '9.2': ["Everyone", "should wear", "the right eye protection", "."],
 '12.0': ["Announcing:", "cautery", "is going active now", "."],
 '13.0': ["Surgery", "above the chest", "is higher fire risk", "."],
 '13.1': ["Oxygen tends", "to collect", "near the head and neck", "."],
 '17.2': ["Cool the area", "with saline", "once the fire's out", "."],
 '19.0': ["If we can't control it", ", we evacuate", "the patient", "."],
}
EXTRA = {
 '20.2alt': ("Do we need early intubation and ICU transfer?", ["Do we need", "early intubation", "and ICU transfer", "?"]),
}
for k, ch in ALT.items():
    i, j = map(int, k.rstrip('b').split('.'))
    en = D['situations'][i]['sentences'][j]['en']
    r = []
    if not V.assembles_to(ch, en): r.append('V5✗')
    if V.meaningful_chunks(ch) < V.min_chunks_for(en): r.append(f'V8✗')
    if V.dangling_chunks(ch): r.append(f'V9✗{V.dangling_chunks(ch)}')
    print(k, ch, r or '✓')
for k, (en, ch) in EXTRA.items():
    r = []
    if not V.assembles_to(ch, en): r.append('V5✗')
    if V.meaningful_chunks(ch) < V.min_chunks_for(en): r.append('V8✗')
    if V.dangling_chunks(ch): r.append(f'V9✗{V.dangling_chunks(ch)}')
    print(k, en, ch, r or '✓', 'words:', [w for w in ['early','intubation','ICU','transfer'] if not V.word_appears(en, w)])
print('tail list sample:', sorted(V.DANGLING_TAIL)[:60])
