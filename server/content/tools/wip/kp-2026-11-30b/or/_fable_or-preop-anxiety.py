"""독립 리뷰(Fable, REVIEW-fable-or-preop-anxiety.md) 반영 — 메인 세션 판정(2026-11-30).

kp_or-preop-anxiety.py 다음에 돌린다(그 스크립트를 다시 돌리면 이것도 다시 돌린다).
    python3 _fable_or-preop-anxiety.py
수정 21건(재확인 뒤 order 7·19 줄 4 다시 고침), 반박 2건(LOW 7.2 빈칸 allowed·reminded — 넣어도 말이 됨, NIT 18.3 decoy Feeling nervous — 장면에 맞는 참인 문장),
고칠 것 없음 3건(NIT 7.1 빈칸·7.2 goal·상황 19 goals[1] 문장 — 리뷰어도 그대로 두거나 오너 확인 거리로 둠).
제안과 다른 값으로 고친 곳: 7.3 오답(제안 '곧'은 정답과 뜻이 거의 같음), 7.2 decoy(제안 fall asleep은 장면에서 맞는 문장),
13.0 빈칸(제안 interpreter/attendant/escort/orderly는 통역 자격 없는 사람을 부르는 말 — 검토 B의 호출 대상 기준).
"""
import io, os, re, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'or-preop-anxiety.yaml')
CHG = os.path.join(HERE, 'changes-or-preop-anxiety.yaml')
MARK = '독립 리뷰 반영(2026-11-30 Fable, 묶음 8)'
doc = yaml.safe_load(io.open(P, encoding='utf-8'))
S = doc['situations']


def kl(s):
    return len(re.sub(r'\s', '', s))


def sent(si, i, en):
    x = S[si]['sentences'][i]
    assert x['en'] == en, (si, i, x['en'])
    return x


def put(x, key, old, new):
    assert x[key] in (old, new), (x['en'], key, x[key])
    x[key] = new


def put_dk(x, j, old, new):
    assert x['distractorsKo'][j] in (old, new), (x['en'], j, x['distractorsKo'][j])
    x['distractorsKo'][j] = new


def put_opts(x, old, new):
    cur = [o['en'] for o in x['blank']['options']]
    assert cur in (old, new), (x['en'], cur)
    assert old.index(x['blank']['answer']) == new.index(x['blank']['answer'])
    x['blank']['options'] = [{'en': e} for e in new]


def len_ok(x):
    a = kl(x['ko'])
    for d in x['distractorsKo']:
        b = kl(d)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (x['ko'], d)
    assert min(kl(d) for d in x['distractorsKo']) <= a, ('하나는 정답 길이 이하', x['ko'], x['distractorsKo'])


def set_order(si, lines, why, old_first):
    o = S[si]['order']
    assert o['lines'][0]['en'] == old_first
    for k, (en, ko, icon, note) in enumerate(lines):
        assert len(en.split()) <= 15, en
        o['lines'][k].update({'en': en, 'ko': ko, 'icon': icon, 'note': note})
    o['why'] = why


# ── HIGH·MEDIUM: order 19(알림을 먼저, 답을 전제하지 않음, 순서 하나), why의 '붙잡아'와 저작 메모 문장 빼기
set_order(19, [
    ("I've got you — you're safe, just look at me.", '제가 잡고 있어요 — 안전해요, 저만 보세요', 'shield', '안심'),  # 줄 1은 그대로(문장 19.0 ko와 같게)
    ("Keep looking at me — I'm telling the anesthesia team you don't want the mask.",
     '저를 계속 보세요 — 마스크를 원치 않으신다고 마취팀에 알릴게요', 'speech', '알림'),
    ("While they sort that out, tell me what's scaring you.", '마취팀이 살피는 동안, 뭐가 무서운지 말씀해 주세요', 'faceWorried', '듣기'),
    # 재확인(Fable): 'Whatever that fear is'는 앞 줄 없이도 통해 3↔4가 약하게만 막힘 → 줄 3의 tell me에 매이는 말로
    ("Whatever you tell me, we're staying right beside you.", '무슨 말씀을 하시든 저희가 바로 곁에 있을게요', 'handshake2', '곁에'),
], '곁에서 받쳐 주겠다고 말하며 눈을 맞추게 하고, 마스크를 원치 않는다는 뜻을 마취팀에 바로 알린 뒤, '
   '마취팀이 살피는 동안 무엇이 무서운지 듣고, 무슨 말을 하든 곁에 있겠다고 맺어요.',
   "I've got you — you're safe, just look at me.")

# ── MEDIUM: order 18(3↔4 고정, which의 원인 단정 모호함 빼기)
o18 = S[18]['order']
assert o18['lines'][2]['en'] == 'Counting like that can slow fast breathing, which may be why your fingers tingle.' or \
    o18['lines'][2]['en'] == 'Counting like that can slow your fast breathing.'
o18['lines'][2].update({'en': 'Counting like that can slow your fast breathing.', 'ko': '그렇게 세면 빠른 숨이 느려질 수 있어요', 'note': '방법'})
o18['lines'][3].update({'en': 'As it slows, the tingling in your fingers should ease with it.',
                        'ko': '숨이 느려지면 손가락 저림도 함께 가라앉을 거예요', 'note': '전망'})
o18['why'] = ('곁에서 함께 속도를 낮추자고 말하고, 넷을 세는 호흡 박자를 알려 준 뒤, 그렇게 세면 빠른 숨이 느려질 수 있다고 하고, '
              '숨이 느려지면 손가락 저림도 함께 가라앉는다고 맺어요.')

# ── LOW: order 7 줄 3·4(감시가 안전을 지키는 방식은 마취팀이 설명 — 새 seed '마취팀 연결', 7.1·7.3과 맞춤)
o7 = S[7]['order']
assert o7['lines'][2]['en'] in ('Watching that closely is how they keep you safe.', 'They can explain how watching those two keeps you safe.')
o7['lines'][2].update({'en': 'They can explain how watching those two keeps you safe.',
                       'ko': '그 두 가지를 지켜보는 게 어떻게 안전을 지키는지 그분들이 설명해 드릴 수 있어요', 'icon': 'speech', 'note': '연결'})
# 재확인(Fable): 'explain that'은 줄 2의 감시도 받아 2 → 4 → 3이 자연스러움 → 줄 3의 설명이 앞에 있어야 가리킬 것이 생기는 말로
o7['lines'][3].update({'en': 'I can ask them to come give you that explanation now.',
                       'ko': '지금 와서 그 설명을 해 드리도록 부탁할 수 있어요', 'icon': 'speech', 'note': '부탁'})
o7['why'] = ('마취팀이 잠든 동안 매 순간 지켜본다고 시작하고, 심장과 호흡을 본다고 구체화한 뒤, 그 감시가 어떻게 안전을 지키는지는 '
             '마취팀이 설명할 수 있다고 잇고, 지금 와서 설명해 달라고 부탁하겠다고 맺어요.')

# ── MEDIUM·LOW: 오답(distractorsKo)
x = sent(0, 4, "I'll be right here with you until we go back.")
put_dk(x, 1, '수술 끝날 때까지 제가 바로 옆에 있을게요.', '마취팀이 올 때까지 제가 바로 옆에 있을게요.')  # 지킬 수 없는 약속 빼기
len_ok(x)
x = sent(4, 2, "Once you're settled in recovery, we'll bring him to see you.")
put_dk(x, 1, '회복실 면회 시간은 병원마다 달라요.', '회복실에서 안정되시면 남편분께 전화드릴게요.')  # 같은 모양(bring → 전화)
len_ok(x)
x = sent(7, 3, 'I can ask the anesthesia team to come talk with you about it.')
put_dk(x, 0, '마취팀이 전화로 그 이야기를 직접 해 드리도록 부탁할 수 있어요.', '마취팀이 전화로 그 이야기를 해 드리도록 부탁할 수 있어요.')  # 하나는 정답 길이 이하
put_dk(x, 1, '마취팀이 와서 그 이야기를 가족분께 해 드리도록 부탁할 수 있어요.', '마취팀이 와서 그 이야기를 직접 들어 드리도록 부탁할 수 있어요.')  # 환자를 빼지 않게(talk → 듣기)
len_ok(x)
x = sent(8, 2, "We'll listen to you closely and stay ahead of your pain this time.")
put_dk(x, 0, '귀 기울여 잘 지켜보고, 이번에는 통증이 심해지기 전에 미리 대비할게요.', '곁에서 잘 지켜보고, 이번에는 통증이 심해지기 전에 미리 대비할게요.')
len_ok(x)
x = sent(17, 2, "I'm going to stay with you and bring in someone who can help.")
put_dk(x, 1, '지금은 천천히 숨을 고르셔도 충분히 괜찮아요.', '말씀해 주신 덕분에, 어떻게 도울지 함께 찾을 수 있어요.')  # 겹치는 '지금 … 충분히' 틀 풀기
len_ok(x)
x = sent(19, 3, "It's okay to be scared — tell me what's scaring you.")
put_dk(x, 1, '울어도 괜찮아요 — 뭐가 무서운지 말씀해 주세요.', '우셔도 괜찮아요 — 뭐가 무서운지 말씀해 주세요.')  # 높임 맞춤
len_ok(x)

# ── LOW: 13.3 호칭 '환자분' → '환자님'(주제의 다른 문장과 같게) — 문장 ko는 v44 필드라 changes에 적고 exKo도 맞춤
x = sent(13, 3, "I'll explain everything, and the interpreter will tell you in your language.")
old_ko = '제가 모두 설명하면 통역사가 환자분 언어로 전해 드릴 거예요.'
new_ko = '제가 모두 설명하면 통역사가 환자님 언어로 전해 드릴 거예요.'
put(x, 'ko', old_ko, new_ko)
x['distractorsKo'] = [d.replace('환자분', '환자님') for d in x['distractorsKo']]
len_ok(x)
for w in doc['words']:
    if w.get('example') == x['en']:
        assert w['exKo'] in (old_ko, new_ko), w['id']
        w['exKo'] = new_ko
l = S[13]['order']['lines'][1]
assert l['en'] == x['en']
l['ko'] = l['ko'].replace('환자분', '환자님')

# ── MEDIUM·LOW·NIT: decoy(다시 자른 조각에 맞는 같은 모양, 조립하면 ko와 뜻이 다름)
for si, i, en, old, new in [
    (7, 2, "They're trained to help you wake up as smoothly as possible.", 'woke up', 'warm up'),  # 문법으로만 걸러지던 것
    (6, 4, 'Please tell us the moment something starts to hurt.', 'to itch', 'starts to itch'),
    (15, 4, 'Let your body relax with each breath out.', 'breath in', 'with each breath in'),
    (18, 4, "Let's slow everything down, one breath at a time.", 'the music down', 'write everything down'),
    (1, 4, 'I know waiting is the hardest part.', 'the best part', 'fasting'),
    (3, 5, 'Each breath will help your body relax a little more.', 'your hands', 'will help your hands'),
    (0, 5, "We'll take things one step at a time.", 'one day', 'one day at a time'),
]:
    x = sent(si, i, en)
    put(x, 'decoy', old, new)
    assert new not in x['chunks'] and new not in x['en']

# ── MEDIUM·LOW·NIT: 빈칸(정답 칸 그대로)
put_opts(sent(13, 0, "I'm going to bring an interpreter so we understand each other clearly."),
         ['barely', 'rarely', 'loudly', 'clearly'], ['partly', 'later', 'sometimes', 'clearly'])
put_opts(sent(7, 3, 'I can ask the anesthesia team to come talk with you about it.'),
         ['force', 'forbid', 'require', 'ask'], ['allow', 'teach', 'require', 'ask'])
put_opts(sent(19, 3, "It's okay to be scared — tell me what's scaring you."),
         ['tired', 'cold', 'scared', 'late'], ['tired', 'cold', 'scared', 'sleepy'])

with io.open(P, 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=10000)

# changes: 13.3 ko(v44) — 이번 표시가 붙은 꼬리를 떼고 다시 적음
raw = io.open(CHG, encoding='utf-8').read()
m = raw.find(MARK)
if m >= 0:
    raw = raw[:raw.rfind('\n- kind:', 0, m) + 1]
entry = [{'kind': 'sentence', 'situation': S[13]['title'], 'index': 3, 'fields': ['ko'],
          'why': f"{MARK}: 호칭 '환자분' → '환자님'(주제의 다른 문장과 같게)"}]
if not raw.endswith('\n'):
    raw += '\n'
io.open(CHG, 'w', encoding='utf-8').write(raw + yaml.safe_dump(entry, allow_unicode=True, sort_keys=False, width=10000))
print('ok')
