"""A 검토(or-surgical-fire) 모의 반영 — 읽기 전용. 제안(W14·S1~S8·K1~K5·N2·N8)을 메모리에서 얹고 V3·V15·고아·example을 본다."""
import sys, copy, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D0 = yaml.safe_load(open(HERE / 'or-surgical-fire.yaml'))
S = {'4.4': ("I'll check that the drapes are tented before we start.", ['w-check','w-drape','w-tent','w-start']),
 '10.4': ("I'll watch the field carefully while you manage the FiO2.", ['w-watch','w-field','w-carefully','w-manage','w-fio2']),
 '16.3': ("I'll call for help while you stop ventilation and disconnect the circuit!", ['w-call','w-help','w-stop','w-ventilation','w-disconnect','w-circuit']),
 '18.3': ("While you shut off the gas, I'll pull the burning drapes away!", ['w-shut','w-off','w-gas','w-pull','w-burn','w-drape']),
 '6.4': ("Let's share the plan with the surgeon before cautery.", ['w-share','w-plan','w-surgeon','w-cautery']),
 '8.3': ("Let's wait to hear it's safe before cautery starts.", ['w-wait','w-safe','w-start','w-cautery']),
 '12.3': ("I'll call it out every time before you activate it.", ['w-call','w-activate']),
 '16.4': ("Let's check the tube for any missing pieces once it's out.", ['w-check','w-tube'])}
K = {'16.0': ("Airway fire — there are flames in the tube!", ['w-airway','w-fire','w-flame','w-tube']),
 '16.1': ("Saline's ready for the airway once you remove the tube.", ['w-saline','w-airway','w-remove','w-tube']),
 '16.2': ("What do you need to re-establish the airway?", ['w-reestablish','w-airway']),
 '18.0': ("Is the oxygen to the patient shut off?", ['w-oxygen','w-shut','w-off']),
 '20.2': ("Do we need early intubation and ICU transfer?", ['w-early','w-intubation','w-icu','w-transfer'])}
EXMOVE = {'w-spread': '19.3', 'w-anesthesia': '8.1'}
EXMOVE_K = {'w-stop': '16.3', 'w-disconnect': '16.3', 'w-circuit': '16.3'}
def run(withK):
    D = copy.deepcopy(D0)
    D['words'] = [w for w in D['words'] if w['id'] != 'w-right']
    W = {w['id']: w for w in D['words']}
    for s in D['situations']:
        for t in s['sentences']:
            t['words'] = [x for x in t['words'] if x != 'w-right']
    ch = dict(S); ch.update(K if withK else {})
    for k, (en, ws) in ch.items():
        i, j = map(int, k.split('.')); t = D['situations'][i]['sentences'][j]; t['en'] = en; t['words'] = ws
    for n in D['situations'][18]['nuance']:
        if 'scale' in n: n['words'] = ['w-gas','w-off','w-loud']
    for n in D['situations'][6]['nuance']:
        if n['kind'] == 'swap': n['words'] = ['w-cautery','w-oxygen']
    used = set(); out = []
    for i, s in enumerate(D['situations']):
        sw = {x for t in s['sentences'] for x in t['words']}; used |= sw
        if len(sw) < 8: out.append(f'V3 {i}: {len(sw)}')
        for t in s['sentences']:
            for x in t['words']:
                if not V.word_appears(t['en'], W[x]['en']): out.append(f'WORD-MISS {i} {x} {t["en"]}')
        for n in s['nuance']:
            for x in n.get('words', []):
                if x not in sw: out.append(f'V15 {i} {n["kind"]} {x}')
    orphan = sorted(set(W) - used)
    sents = {f'{i}.{j}': t['en'] for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences'])}
    allen = set(sents.values()); mv = dict(EXMOVE); mv.update(EXMOVE_K if withK else {})
    old2new = {D0['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en']: v[0] for k, v in ch.items()}
    for w in D['words']:
        ex = sents[mv[w['id']]] if w['id'] in mv else old2new.get(w['example'], w['example'])
        if ex not in allen or not V.word_appears(ex, w['en']): out.append(f'EXAMPLE {w["id"]}: {ex}')
    print('withK' if withK else 'noK', 'counts', [len({x for t in s['sentences'] for x in t['words']}) for s in D['situations']])
    print('  problems:', out or 'none', '| orphan:', orphan)
run(False); run(True)
