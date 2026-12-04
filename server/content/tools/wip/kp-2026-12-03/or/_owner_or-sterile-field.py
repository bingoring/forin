"""결과 검토 오너 답(2026-12-04 「추천대로」, 중재자 경유) — 상황 10의 일상복 차림 전제를 고친다.
kp_or-sterile-field.py → _fable_or-sterile-field.py 다음에 돌린다(다시 돌려도 같음).

근거: 독립 리뷰(REVIEW-fable-or-sterile-field.md §5, MEDIUM·기억) — 미국 수술실의 제한 구역에는 수술 복장으로만 들어온다.
상대(persona)는 「수술복은 입었지만 스크럽하지 않은 견학자」(seed-or-sterile-field-r2.yaml). keyPhrase 10.0~10.2는 그대로 맞으므로 두고,
비keyPhrase 10.3·slider 10·context 10·1 장면 1·order 10 줄 2와 그 오답을 맞춘다. 값은 메인 세션이 씀(다른 모델 재확인 대상).
  10.3 `Street clothes can't come this close…` → `Unscrubbed observers can't come this close to the field.`
       태그 w-street(street clothes)는 어느 문장에도 남지 않아 은행에서 지우고, 있는 단어 w-observer(참관자)를 태그한다.
재확인(Fable, 2026-12-04 — 조건부 통과) 반영, 모두 재확인자 제안 값 그대로:
  MEDIUM context 10·1 why — 장면 1(ok)이 된 `Unscrubbed observers…`가 「쉬운 말로」 why와 부딪힘 → (나)안: why만 맞춤.
         (가)안(10.3을 2인칭 `You're not scrubbed in, so you can't come this close to the field.`로)은 오너가 승인한 문형을 바꾸므로 후속 후보로 넘김.
  LOW 10.3 tag 「복장 기준」 → 「접근 규칙」(평상복 전제의 마지막 흔적), 10.3 오답① → 같은 틀(필드 → 마취기, 거짓 규칙).
  NIT persona.sub는 오너 표현 그대로(seed-or-sterile-field-r3.yaml).
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump, join_chunks

P = os.path.join(HERE, 'or-sterile-field.yaml')
d = load(P)
S = d['situations']
s10 = S[10]
assert s10['title'] == '비멸균자 필드 접근'

OLD = "Street clothes can't come this close to the field."
OLD_KO = '일상복 차림으로는 이렇게 가까이 올 수 없어요.'
NEW = "Unscrubbed observers can't come this close to the field."
NEW_KO = '스크럽하지 않은 참관자는 필드에 이렇게 가까이 올 수 없어요.'

x = s10['sentences'][3]
if x['en'] == OLD:
    assert x['ko'] == OLD_KO and x['words'] == ['w-street', 'w-close', 'w-field']
    x['en'], x['ko'] = NEW, NEW_KO
    x['chunks'] = ['Unscrubbed observers', "can't come", 'this close', 'to the field', '.']
    x['words'] = ['w-observer', 'w-close', 'w-field']
    x['why'] = ('수술복을 입었어도 손을 씻고 멸균 가운·장갑을 갖추지 않았으면 멸균이 아니에요. '
                "can't는 개인 판단이 아니라 규칙이라는 느낌을 줘서, 상대를 탓하지 않고 기준을 전해요.")
    x['distractorsKo'] = ['스크럽하지 않은 참관자는 마취기에 이렇게 가까이 올 수 없어요.',
                          '스크럽하지 않은 참관자는 이 방에 들어올 수 없어요.']
    assert x['tag'] == '복장 기준', x['tag']
    x['tag'] = '접근 규칙'
assert x['en'] == NEW and join_chunks(x['chunks']) == NEW
assert x['tag'] == '접근 규칙' and x['distractorsKo'][0].startswith('스크럽하지 않은 참관자는 마취기에')

ids = {w['id'] for w in d['words']}
assert 'w-observer' in ids
d['words'] = [w for w in d['words'] if w['id'] != 'w-street']
for w in d['words']:
    if w.get('example') == OLD:
        assert w['id'] == 'w-close', w['id']
        w['example'], w['exKo'] = NEW, NEW_KO

sl = s10['nuance'][0]
assert sl['kind'] == 'slider'
sl['cue'] = '스크럽하지 않은 참관자가 멸균 필드 쪽으로 다가와요.'
sl['why'] = ("수술복을 입었어도 스크럽하지 않은 사람은 멸균이 아니니 필드에서 물러나 달라고 분명히 말해요. "
             "정중하게 하되 '그냥 계셔도 된다'는 식으로 흐리면 안 돼요.")

sc = s10['nuance'][1]['scenes'][0]
assert s10['nuance'][1]['kind'] == 'context' and sc['en'] in (OLD, NEW)
sc['who'] = '스크럽 → 수술복 차림 견학자'
sc['en'] = NEW
CX_OLD = "뜻은 셋 다 '가까이'예요. 견학 온 사람에게는 전문어로 위험 구역을 설명하기보다 어디로 물러나면 되는지 쉬운 말로 부탁해요."
CX_NEW = "뜻은 셋 다 '가까이'예요. 견학 온 사람에게는 위험 구역을 길게 설명하기보다, 규칙 한마디와 함께 어디까지 올 수 있는지 짧게 말해요."
cx = s10['nuance'][1]
assert cx['why'] in (CX_OLD, CX_NEW), cx['why']
cx['why'] = CX_NEW

ln = s10['order']['lines'][1]
assert ln['en'] in ("Please step back — street clothes can't come this close.",
                    "Please step back — unscrubbed observers can't come this close.")
ln['en'] = "Please step back — unscrubbed observers can't come this close."
ln['ko'] = '물러서 주세요, 스크럽하지 않은 참관자는 이렇게 가까이 올 수 없어요'

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
for bad in ('treet clothes', '일상복', 'w-street'):
    assert bad not in raw, bad

TAG = '결과 검토 오너 답 반영(2026-12-04, 묶음 10)'
CH = os.path.join(HERE, 'changes-or-sterile-field.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG not in raw:
    ent = [
        {'kind': 'sentence', 'situation': s10['title'], 'index': 3, 'fields': ['en', 'ko', 'chunks', 'words'],
         'why': "Street clothes can't come this close… → Unscrubbed observers can't come this close to the field.(미국 수술실 제한 구역은 수술 복장으로만 — 상대를 수술복 차림 견학자로; 독립 리뷰 §5 MEDIUM); −w-street, +w-observer 태그"},
        {'kind': 'word-remove', 'id': 'w-street', 'why': '10.3을 바꿔 어느 문장도 태그하지 않게 됨(일상복 전제를 뺌)'},
        {'kind': 'word', 'id': 'w-close', 'fields': ['example'], 'why': '예문을 바꾼 10.3 문장으로'},
    ]
    for c in ent:
        c['why'] = f"{TAG}: {c['why']}"
    if not raw.endswith('\n'):
        raw += '\n'
    io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(ent, allow_unicode=True, sort_keys=False, width=10000))
    print('changes', len(ent))
print('ok')
