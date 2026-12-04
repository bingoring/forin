"""A 검토(or-surgical-fire) 대안 문장 검증 — 읽기 전용. 대안 chunks(V5·V8·V9)·words(word_appears)와 모의 반영(V3·V15·고아) 확인."""
import sys, json, pathlib, collections, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-surgical-fire.yaml'))
W = {w['id']: w for w in D['words']}

# (상황, 문장, en, chunks, words)
NONKP = [
 (4, 4, "I'll check that the drapes are tented before we start.", ["I'll check", "that the drapes", "are tented", "before we start", "."], ['w-check', 'w-drape', 'w-tent', 'w-start']),
 (6, 4, "Let's share the plan with the surgeon before cautery.", ["Let's share", "the plan", "with the surgeon", "before cautery", "."], ['w-share', 'w-plan', 'w-surgeon', 'w-cautery']),
 (8, 3, "Let's wait to hear it's safe before cautery starts.", ["Let's wait", "to hear", "it's safe", "before cautery starts", "."], ['w-wait', 'w-safe', 'w-start', 'w-cautery']),
 (10, 4, "I'll watch the field carefully while you manage the FiO2.", ["I'll watch", "the field carefully", "while you manage", "the FiO2", "."], ['w-watch', 'w-field', 'w-carefully', 'w-manage', 'w-fio2']),
 (12, 3, "I'll call it out every time before you activate it.", ["I'll call it out", "every time", "before", "you activate it", "."], ['w-call', 'w-activate']),
 (16, 3, "I'll call for help while you stop ventilation and disconnect the circuit!", ["I'll call for help", "while you", "stop ventilation", "and disconnect the circuit", "!"], ['w-call', 'w-help', 'w-stop', 'w-ventilation', 'w-disconnect', 'w-circuit']),
 (16, 4, "Let's check the tube for any missing pieces once it's out.", ["Let's check the tube", "for any missing pieces", "once", "it's out", "."], ['w-check', 'w-tube']),
 (18, 3, "While you shut off the gas, I'll pull the burning drapes away!", ["While you", "shut off the gas", ", I'll pull", "the burning drapes away", "!"], ['w-shut', 'w-off', 'w-gas', 'w-pull', 'w-burn', 'w-drape']),
]
CHUNK_ONLY = [
 (7, 3, ["I'll", "check", "under the patient's back", "for any pooling", "."]),
 (7, 4, ["Let's", "make sure", "nothing is wet", "before we start", "."]),
 (8, 4, ["Let's speak up", "so the whole team", "hears", "."]),
 (8, 4, ["Let's speak up", "so", "the whole team hears", "."]),
 (9, 4, ["Let's put on", "eye protection", "before", "the laser fires", "."]),
 (9, 4, ["Let's put on", "eye protection", "before the laser fires", "."]),
 (12, 3, ["I'll call it out", "every time", "before", "I activate it", "."]),
 (13, 4, ["Let's share", "this risk", "with the whole team", "."]),
 (14, 3, ["During time-out", ", let's score", "this case's fire risk", "."]),
 (20, 4, ["Let's watch", "closely", "for any signs of swelling", "."]),
]
KP = [
 ('16.0', "Airway fire — there are flames in the tube!", ["Airway fire", "— there are flames", "in the tube", "!"], ['w-airway', 'w-fire', 'w-flame', 'w-tube']),
 ('16.1', "Saline's ready for the airway once you remove the tube.", ["Saline's ready", "for the airway", "once you", "remove the tube", "."], ['w-saline', 'w-airway', 'w-remove', 'w-tube']),
 ('16.2', "What do you need to re-establish the airway?", ["What", "do you need", "to re-establish the airway", "?"], ['w-reestablish', 'w-airway']),
 ('18.0', "Is the oxygen to the patient shut off?", ["Is the oxygen", "to the patient", "shut off", "?"], ['w-oxygen', 'w-shut', 'w-off']),
 ('20.2', "Do we need early intubation and ICU transfer?", ["Do we need", "early intubation", "and ICU transfer", "?"], ['w-early', 'w-intubation', 'w-icu', 'w-transfer']),
 ('13.0', "Surgery above the xiphoid is higher fire risk.", ["Surgery above the xiphoid", "is higher", "fire risk", "."], ['w-surgery', 'w-xiphoid', 'w-high', 'w-fire', 'w-risk']),
]
KPCH = [  # KP chunks 구 경계(보고만)
 ('0.3', ["Let's stay aware", "of the fire triangle", "throughout the case", "."]),
 ('2.1', ["Let's wait", "the full dry time", "the manufacturer recommends", "."]),
 ('11.2', ["A minute of airflow", "lowers", "the concentration", "."]),
 ('13.0', ["Surgery above the chest", "is higher fire risk", "."]),
 ('18.1', ["Cutting the oxidizer", "starves", "the fire", "."]),
]
def chk(en, ch):
    out = []
    if not V.assembles_to(ch, en): out.append('V5✗')
    if V.meaningful_chunks(ch) < V.min_chunks_for(en): out.append(f'V8✗({V.meaningful_chunks(ch)}<{V.min_chunks_for(en)})')
    if V.dangling_chunks(ch): out.append(f'V9✗{V.dangling_chunks(ch)}')
    return out or ['V5·V8·V9 ✓']
def wchk(en, ws):
    miss = [w for w in ws if w not in W or not V.word_appears(en, W[w]['en'])]
    return f"words ✓" if not miss else f"words✗{miss}"
print('## 비KP 대안')
for i, j, en, ch, ws in NONKP:
    print(f"{i}.{j} {en!r} {chk(en, ch)} {wchk(en, ws)}")
print('## chunks만')
for i, j, ch in CHUNK_ONLY:
    en = D['situations'][i]['sentences'][j]['en']
    print(f"{i}.{j} {ch} {chk(en, ch)}")
print('## KP 대안')
for k, en, ch, ws in KP:
    print(f"{k} {en!r} {chk(en, ch)} {wchk(en, ws)}")
print('## KP chunks(보고만)')
for k, ch in KPCH:
    i, j = map(int, k.split('.'))
    en = D['situations'][i]['sentences'][j]['en']
    print(f"{k} {ch} {chk(en, ch)}")

def mock(apply_kp):
    S = [[list(t['words']) for t in s['sentences']] for s in D['situations']]
    for i, j, en, ch, ws in NONKP: S[i][j] = ws
    if apply_kp:
        for k, en, ch, ws in KP:
            if k == '13.0': continue
            i, j = map(int, k.split('.')); S[i][j] = ws
    used = collections.Counter(w for s in S for t in s for w in t)
    removed = {'w-right'}
    print(f"\n## 모의 반영 (KP 대안 {'적용' if apply_kp else '미적용'}, w-right 삭제)")
    for i, s in enumerate(D['situations']):
        ids = {w for t in S[i] for w in t} - removed
        bad15 = [(n['kind'], w) for n in s['nuance'] for w in n['words'] if w not in ids]
        if len(ids) < 8 or bad15:
            print(f"  {i}: {len(ids)} words, V15 miss={bad15}")
    print('  orphan:', sorted(w for w in W if used[w] == 0 and w not in removed))
    # example이 바뀌는 문장을 가리키는 단어
    changed = {(i, j) for i, j, *_ in NONKP} | ({tuple(map(int, k.split('.'))) for k, *_ in KP if k != '13.0'} if apply_kp else set())
    ens = {D['situations'][i]['sentences'][j]['en']: (i, j) for i, j in changed}
    print('  example on changed sentence:', sorted((w['id'], ens[w['example']]) for w in D['words'] if w['example'] in ens))
mock(False); mock(True)
