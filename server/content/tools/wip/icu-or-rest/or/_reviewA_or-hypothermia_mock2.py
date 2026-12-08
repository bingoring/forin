"""A 검토(or-hypothermia) 2차 모의 반영 — 뉘앙스·context·swap·cue 제안값을 메모리에서 얹고 검사기(check_nuance·check_word_v45)를 돌린다.
읽기 전용. 대상 파일은 바꾸지 않는다."""
import sys, re, copy, pathlib, difflib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = copy.deepcopy(yaml.safe_load(open(HERE / 'or-hypothermia.yaml')))
S = D['situations']
def nu(i, kind): return [x for x in S[i]['nuance'] if x['kind'] == kind][0]
def sim(a, b): return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()
# --- 뉘앙스 제안값
n = nu(3, 'slider'); n.update(cue='간호사 → 순회간호사: 환자가 들어오기 전, 실내 온도를 조금 올리자고 동료에게 가볍게 청한다.',
  scale=["Could we raise the room temperature a bit?", "Let's crank the heat way up for her.", "Turn the thermostat all the way up and leave it."], answerAt=0,
  example="Could we raise the room temperature a bit before she comes in?", exKo='환자가 들어오기 전에 실내 온도를 조금 올릴 수 있을까요?')
n = nu(10, 'slider'); n.update(cue='간호사 → 마취과 의사: 대량 수혈이 시작되는 순간이다. 가온기를 거치게 하는 일은 간호사가 맡으니, 하고 있다고 알린다.',
  scale=["Should we maybe warm the blood at some point?", "I'm running the blood through the warmer now.", "Nobody hangs a unit unless I've warmed it myself."], answerAt=1,
  example="I'm running the blood through the warmer now.", exKo='지금 혈액을 가온기에 거치고 있어요.')
nu(2, 'slider')['scale'][1] = "This bag has to go through the warmer first."
nu(13, 'slider')['scale'][1] = "We need to cover her up right now."
nu(12, 'slider')['scale'][1] = "Can we pre-warm her before induction?"
nu(20, 'slider')['scale'][1] = "Who left the warming on this high? Turn it down."  # N11
nu(19, 'slider')['cue'] = '간호사 → 마취과 의사: 환자의 체온이 아주 낮고 심박이 느려졌다. 위급함을 알리고 바로 와 달라고 한다.'
def swap_answer(i, new, ko=None):
    n = nu(i, 'swap'); old = n['answer']
    n['options'] = [new if o == old else o for o in n['options']]; n['answer'] = new
    n['notes'] = {(new if k == old else k): v for k, v in n['notes'].items()}
    if ko: n['ko'] = ko
swap_answer(3, "Let's raise the room temperature a bit before she comes in.", '환자가 들어오기 전에 실내 온도를 조금 올려요')
swap_answer(0, "Let's keep the core temperature on the monitor the whole case.")
swap_answer(14, "Let's set the target now and keep warming the whole case.")
n = nu(14, 'slider'); n['scale'] = [x.replace('all case', 'the whole case') for x in n['scale']]; n['example'] = n['example'].replace('all case', 'the whole case')
c = nu(0, 'context'); [sc.update(en=sc['en'].replace('all case', 'the whole case')) for sc in c['scenes']]
c = nu(19, 'context')
for sc in c['scenes']:
    if sc.get('ok') is False:
        sc.update(who='보호자에게', en="She's hypothermic and bradycardic, and her cold heart is irritable and prone to arrest.",
                  fix="She got very cold and her heartbeat slowed down, so the team is right with her, warming her up.")
for i, f in [(20, "Her temperature went up a little high, so we're turning the warming down and watching her closely."),
             (12, "We'll warm you first, because the medicine that puts you to sleep can make your body lose heat.")]:
    [sc.update(fix=f) for sc in nu(i, 'context')['scenes'] if sc.get('ok') is False]
# --- 문장 제안값(en·words만; v46 필드는 B가 새로 쓰므로 여기서는 뉘앙스 V15용)
def sent(k, en, words): i, j = map(int, k.split('.')); S[i]['sentences'][j].update(en=en, words=words)
sent('5.3', "Your temperature reads normal right now.", ['w-temperature', 'w-normal'])
sent('9.2', "Let's pre-warm him early, while he's still awake.", ['w-warm', 'w-early'])
sent('17.4', "I'll watch his saturation closely and ask about medication.", ['w-watch', 'w-saturation', 'w-closely', 'w-medication'])
S[3]['sentences'][1]['words'] = ['w-reduce', 'w-heatloss']
fail = 0
for i, s in enumerate(S):
    used = {w for t in s['sentences'] for w in t['words']}
    for r in V.check_nuance(s['nuance'], used, True):
        print('NU', i, r); fail += 1
# slider example == scale[answerAt]? (검사기는 강제하지 않음 — 관례 확인)
for i, s in enumerate(S):
    n = nu(i, 'slider')
    if n['example'] != n['scale'][n['answerAt']]:
        print('  note slider', i, 'example != scale[answerAt]:', n['example'][:60], '|', n['scale'][n['answerAt']][:60])
# 새 보기 ↔ 같은 상황 문장·order·다른 카드 보기 유사도
NEW = {3: nu(3, 'slider')['scale'], 10: nu(10, 'slider')['scale'], 2: [nu(2, 'slider')['scale'][1]], 13: [nu(13, 'slider')['scale'][1]],
       12: [nu(12, 'slider')['scale'][1]], 20: [nu(20, 'slider')['scale'][1]]}
for i, opts in NEW.items():
    pool = [(f'{i}.{j}', t['en']) for j, t in enumerate(S[i]['sentences'])] + [(f'order{k}', l['en']) for k, l in enumerate(S[i]['order']['lines'])] \
         + [('swap', o) for o in nu(i, 'swap')['options']] + [('ctx', sc['en']) for sc in nu(i, 'context')['scenes']]
    for o in opts:
        top = max(pool, key=lambda p: sim(o, p[1]))
        print(f'  slider {i} {o[:50]!r} top {sim(o, top[1]):.2f} {top}')
# S·K 대안 ↔ 같은 상황 오답 보기
ALT = {'5.3': "Your temperature reads normal right now.", '9.2': "Let's pre-warm him early, while he's still awake.",
       '17.4': "I'll watch his saturation closely and ask about medication.", '5.2': "We'll work to keep you warm and comfortable during surgery.",
       '12.2': "Let's warm her before she goes under.", '15.0': "Her hypothermia may be impairing coagulation.",
       '19.2': "I'll handle her gently — cold hearts are irritable."}
for k, en in ALT.items():
    i = int(k.split('.')[0])
    wrong = [('slider', x) for j, x in enumerate(nu(i, 'slider')['scale']) if j != nu(i, 'slider')['answerAt']] \
          + [('swap', o) for o in nu(i, 'swap')['options'] if o != nu(i, 'swap')['answer']] \
          + [('ctxBAD', sc['en']) for sc in nu(i, 'context')['scenes'] if sc.get('ok') is False]
    top = max(wrong, key=lambda p: sim(en, p[1]))
    print(f'  ALT {k} vs wrong: {sim(en, top[1]):.2f} {top}')
# W19 surgery 등 cue 재확인
W = {w['id']: w for w in D['words']}
CUE = {'w-surgery': '몸을 열거나 째서 고치는 치료 — 마취한 환자가 이 방에서 받는 것',
       'w-normothermic': '몸 온도가 기준 범위 안에 머물러 있는'}
for wid, cue in CUE.items():
    w = dict(W[wid]); w['cue'] = cue; core = re.sub(r'\(.*?\)', '', w['ko']).strip()
    bad = V.check_word_v45(w)
    print('  cue', wid, 'v45', bad, 'stem', core[:2] in cue, 'en', w['en'].lower() in cue.lower())
print('FAIL', fail)

# --- 2차 수정: S1 대안 바꿈, slider 3 example = scale[0]
print('\n## 2차 수정 확인')
en = "Your temperature reads normal, but let's still get you warm."
ch = ["Your temperature", "reads normal,", "but let's still", "get you warm", "."]
ws = ['w-temperature', 'w-normal', 'w-warm']
print('  S1 V5', V.assembles_to(ch, en) if hasattr(V, 'assembles_to') else None, 'V8', V.meaningful_chunks(ch), '>=', V.min_chunks_for(en),
      'V9', V.dangling_chunks(ch), 'words', [w for w in ws if not V.word_appears(en, W[w]['en'])])
wrong5 = [o for o in nu(5, 'swap')['options'] if o != nu(5, 'swap')['answer']] + [x for j, x in enumerate(nu(5, 'slider')['scale']) if j != nu(5, 'slider')['answerAt']]
print('  S1 vs wrong5', [(round(sim(en, o), 2), o) for o in wrong5])
sent('5.3', en, ws)
n = nu(3, 'slider'); n['example'] = n['scale'][0]; n['exKo'] = '실내 온도를 조금 올릴 수 있을까요?'
fail2 = 0
for i, s in enumerate(S):
    used = {w for t in s['sentences'] for w in t['words']}
    for r in V.check_nuance(s['nuance'], used, True):
        print('NU', i, r); fail2 += 1
print('  slider example==answer 전부:', all(nu(i, 'slider')['example'] == nu(i, 'slider')['scale'][nu(i, 'slider')['answerAt']] for i in range(21)))
print('FAIL2', fail2)
