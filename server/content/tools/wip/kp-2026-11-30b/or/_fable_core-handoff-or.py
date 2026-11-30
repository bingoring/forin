"""독립 리뷰(Fable, REVIEW-fable-core-handoff-or.md) 반영 — 메인 세션 판정(2026-11-30).

kp_core-handoff-or.py 다음에 돌린다(그 스크립트를 다시 돌리면 이것도 다시 돌린다).
    python3 _fable_core-handoff-or.py
31건 가운데 수정 23, 반박 4, 그대로 4.
- 반박: LOW 20.1 오답 제안(W19 '전에' 상한, 다른 같은 모양은 정답 둘), LOW 16.3 오답 제안('조절하기 전에 목표를 봐 주세요' — 불안정 환자에서 조절을 멈추게 읽힘, B의 사실문 둘 판정 유지),
  LOW 0.4 오답 제안('일정표와 대조' — 대조 대상 바꾸기, B 기준 실패; 시제 차이는 들어서 가르는 자리라 유지),
  LOW 4.3·7.1 크기 바꾼 오답(덜 안심되는 쪽이라 B 기준 통과, 4.3 제안 '표시하기 전에 다시 볼게요'는 보고 대신 다시 재기).
- 그대로: LOW 7.2 decoy(확인 문장이라 대안 없음), LOW 4.3 빈칸 high(같은 분야 반대 방향 허용),
  LOW order 16(줄 1은 받는 사람에게 넘기는 지시, 줄 4 인수와 어긋나지 않음), NIT 16.4 ko 분리/연결 해제.
- 제안과 다른 값: 20.1 decoy `to the team`은 ko에 받는 사람이 없어 정답 둘 → ko를 '저에게 되읽어 주세요'로(결정 11, ko만)
  고치고 채택(ko만 바꾸고 오답 둘은 사실문 그대로). 6.4 빈칸 counts는 'so our counts match'가 수술실에서 말이 돼 wristbands로.
"""
import io, os, re, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'core-handoff-or.yaml')
CHG = os.path.join(HERE, 'changes-core-handoff-or.yaml')
MARK = '독립 리뷰 반영(2026-11-30 Fable, 묶음 8)'
doc = yaml.safe_load(io.open(P, encoding='utf-8'))
S = doc['situations']
CH = []


def kl(s):
    return len(re.sub(r'\s', '', s))


def sent(si, i, en):
    x = S[si]['sentences'][i]
    assert x['en'] == en, (si, i, x['en'])
    return x


def put(x, key, old, new):
    assert x[key] in (old, new), (x['en'], key, x[key])
    x[key] = new


def put_opts(x, old_ans, old, new_ans, new):
    """빈칸 선택지 교체. 정답 낱말을 옮길 때도 정답 칸 번호는 그대로."""
    cur = [o['en'] for o in x['blank']['options']]
    if cur == new and x['blank']['answer'] == new_ans:
        return
    assert cur == old and x['blank']['answer'] == old_ans, (x['en'], cur, x['blank']['answer'])
    assert old.index(old_ans) == new.index(new_ans)
    assert any(new_ans in c.split() or new_ans == c for c in x['chunks']) or any(new_ans in c for c in x['chunks'])
    assert re.search(r'\b' + re.escape(new_ans) + r'\b', x['en']) and len(re.findall(r'\b' + re.escape(new_ans) + r'\b', x['en'])) == 1
    x['blank'] = {'answer': new_ans, 'options': [{'en': e} for e in new]}


def len_ok(x):
    a = kl(x['ko'])
    for d in x['distractorsKo']:
        b = kl(d)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (x['ko'], d)
    assert min(kl(d) for d in x['distractorsKo']) <= a, ('하나는 정답 길이 이하', x['ko'], x['distractorsKo'])


def set_ko(si, i, en, old, new, why):
    """문장 ko(v44)를 바꾸고 example로 쓰는 단어의 exKo, 같은 ko를 쓴 order 줄을 맞춘다."""
    x = sent(si, i, en)
    put(x, 'ko', old, new)
    for w in doc['words']:
        if w.get('example') == en:
            assert w['exKo'] in (old, new), w['id']
            w['exKo'] = new
    for l in S[si]['order']['lines']:
        if l['en'] == en and l.get('ko') in (old.rstrip('.'), old):
            l['ko'] = new.rstrip('.')
    CH.append({'kind': 'sentence', 'situation': S[si]['title'], 'index': i, 'fields': ['ko'], 'why': f'{MARK}: {why}'})
    return x


# ── HIGH 4.4 빈칸: glucose 자리는 다른 검사 이름도 모두 맞음(ko 없이 정답 넷) → noted 자리로(정답 칸 0번 그대로)
put_opts(sent(4, 4, 'Her glucose came back a bit high, so I noted it.'),
         'glucose', ['glucose', 'sodium', 'calcium', 'magnesium'], 'noted', ['noted', 'counted', 'draped', 'scrubbed'])

# ── MEDIUM 빈칸
put_opts(sent(20, 1, 'Epi drip at ten micrograms a minute, read that back to me.'),
         'read', ['sew', 'glue', 'tape', 'read'], 'read', ['drape', 'scrub', 'gown', 'read'])  # 장면 밖 말 → 수술실 동사
put_opts(sent(16, 3, 'Keep titrating the pressor to the ordered goal.'),
         'ordered', ['typical', 'ordered', 'average', 'minimal'], 'goal', ['form', 'goal', 'sheet', 'set'])  # 판단 기준 바꾸기 → 자리 옮김
put_opts(sent(15, 4, "Confirm the critical drips now, and we'll cover the rest at the bedside."),
         'bedside', ['bedside', 'pharmacy', 'laundry', 'lobby'], 'bedside', ['bedside', 'desk', 'doorway', 'elevator'])
put_opts(sent(6, 3, "Let's get on the same page before we go back."),
         'page', ['shift', 'floor', 'page', 'elevator'], 'page', ['chart', 'form', 'page', 'list'])  # same floor·elevator는 글자 그대로 맞음
put_opts(sent(6, 4, "I'll note the plan so our records match."),
         'records', ['shifts', 'records', 'badges', 'uniforms'], 'records', ['labels', 'records', 'consents', 'wristbands'])

# ── MEDIUM·LOW decoy(다시 자른 조각에 맞는 같은 모양, 조립하면 ko와 뜻이 다르고 해가 없음)
for si, i, en, old, new in [
    (4, 3, 'Let me flag that her potassium is a little low.', 'was repeated', 'from yesterday'),
    (4, 4, 'Her glucose came back a bit high, so I noted it.', 'sent it', 'I repeated it'),
    (5, 4, "I'll write down who gave the report and who took it.", 'printed it', 'and who printed it'),
    (7, 4, 'Confirm the pain med dose and the last time given.', 'allergy', 'the last time charted'),
    (9, 4, "I'll pass the key findings straight to the PACU nurse.", 'the front desk', 'to the front desk'),
    (11, 3, 'We counted the sponges and needles twice.', 'and towels twice', 'out loud'),
    (6, 3, "Let's get on the same page before we go back.", 'about the plan', 'we call the surgeon'),
    (6, 4, "I'll note the plan so our records match.", 'for the patient', 'the start time'),
    (16, 3, 'Keep titrating the pressor to the ordered goal.', 'to the family', 'on the pump'),
    (14, 0, "The unstable patient's handoff goes first.", 'on paper', 'to the ICU'),  # 말 인계를 글로 → 해 없는 자리
    (4, 1, 'Hemoglobin and coags are within range.', 'Sodium and potassium', 'Sodium and creatinine'),  # 낮다고 표시한 칼륨을 정상이라 함
    (0, 4, "I've confirmed her name and date of birth against the chart.", 'the door sign', 'against the schedule'),
    (20, 1, 'Epi drip at ten micrograms a minute, read that back to me.', 'to myself', 'to the team'),  # 문법으로만 걸러짐
]:
    x = sent(si, i, en)
    put(x, 'decoy', old, new)
    assert new not in x['chunks'] and new.lower() not in x['en'].lower(), (si, i, new)

# ── 20.1 ko: decoy to the team이 ko와 갈리도록 받는 사람을 넣음(KP ko만, 결정 11)
x = set_ko(20, 1, 'Epi drip at ten micrograms a minute, read that back to me.',
           '에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요.', '에피 점적은 분당 10마이크로그램이에요, 저에게 되읽어 주세요.',
           "read that back to me의 받는 사람(저에게)을 ko에 넣음 — decoy to the team과 뜻이 갈리게")
d0 = '에피 점적은 분당 10마이크로그램이고, 펌프로만 들어가요.'
# LOW 20.1 오답 제안('…, 되읽기 전에 이쪽을 봐 주세요')은 반박: 오답 전용 어간 '전에'가 6회로 W19 상한을 넘고,
# 다른 같은 모양(저를 보면서 되읽어·되읽고 나서 …)은 정답에 말을 덧붙여 정답 둘이 됨 — 사실문 둘 유지(2026-11-24 예외)
assert x['distractorsKo'][0] == d0
len_ok(x)
for n in S[20]['nuance']:
    if n['kind'] == 'context':
        for sc in n['scenes']:
            assert sc['en'] != '에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요.'

# ── NIT 15.4 ko: en에 only가 없으니 '만'을 뺌(오답 같은 틀도)
x = set_ko(15, 4, "Confirm the critical drips now, and we'll cover the rest at the bedside.",
           '지금은 중요한 약물만 확인하고, 나머지는 침상에서 이어서 넘길게요.', '지금은 중요한 약물을 확인하고, 나머지는 침상에서 이어서 넘길게요.',
           "en에 only가 없어 '만'을 뺌(옛 en의 Just가 빠진 자리)")
o = '지금은 중요한 약물만 확인하고, 나머지는 이송하는 동안 이어서 넘길게요.'
n_ = '지금은 중요한 약물을 확인하고, 나머지는 이송하는 동안 이어서 넘길게요.'
assert x['distractorsKo'][0] in (o, n_)
x['distractorsKo'][0] = n_
len_ok(x)

# ── LOW order 4 why(줄 4는 혈색소·응고만 말함 — 4.4 혈당 높음과 어긋나지 않게)
o4 = S[4]['order']
o4['why'] = ('활력징후를 먼저 알리고, 그에 이어 낮은 칼륨 수치를 말하고, 그것을 표시한 뒤, 혈색소와 응고 수치는 정상 범위라고 닫는 순서예요. '
             'those, that, that flag가 앞 줄을 가리켜요.')
# ── LOW order 6 줄 4(앞 세 줄이 이미 맞췄으니 닫는 줄은 확인으로)
l = S[6]['order']['lines'][3]
assert l['en'] in ("With that written, let's get on the same page before we go back.",
                   "With that written, we're on the same page before we go back.")
l.update({'en': "With that written, we're on the same page before we go back.",
          'ko': '적어 뒀으니 수술실에 들어가기 전에 서로 내용이 맞춰졌네요'})
S[6]['order']['why'] = S[6]['order']['why'].replace('서로 내용을 맞추며 닫아요', '서로 내용이 맞춰졌다고 닫아요')

# ── W18: 같은 decoy 4번 이상 없음
from collections import Counter
c = Counter(x['decoy'] for s in S for x in s['sentences'])
assert max(c.values()) <= 3, c.most_common(3)

with io.open(P, 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=10000)

raw = io.open(CHG, encoding='utf-8').read()
m = raw.find(MARK)
if m >= 0:
    raw = raw[:raw.rfind('\n- kind:', 0, m) + 1]
if not raw.endswith('\n'):
    raw += '\n'
io.open(CHG, 'w', encoding='utf-8').write(raw + yaml.safe_dump(CH, allow_unicode=True, sort_keys=False, width=10000))
print('ok', len(CH))
