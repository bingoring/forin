"""독립 리뷰(Fable, REVIEW-fable-or-sterile-field.md) 반영 — kp_or-sterile-field.py 다음에 돌린다(다시 돌려도 같음).
2026-12-04 오너 답(중재자 경유): 정지 전에 완결된 결과 파일을 그대로 쓰고, 리뷰어 제안과 다르게 두는 값만 Opus로 재확인한다.

받아들인 값(리뷰어 제안 그대로):
  MEDIUM 16.4 오답①·빈칸, 17.0 오답①, 0.4 오답①, 11.1 오답①, order 4 줄 3·4
  LOW 16.4 decoy, 2.4 빈칸, 4.4 `you` → `we`(en·chunks, w-need 예문, 뉘앙스 4·1 fix), 17.3·17.0 빈칸, 17.2 decoy,
      13.2 오답②, 7.2 오답②, 16.1 오답②(사실문), 0.4 오답②(사실문)
  tagline 0·4(HIGH·LOW)는 seed 쪽(seed-or-sterile-field.yaml)에서 리뷰어 값으로 적용한다.
메인 세션이 쓴 값(Opus 재확인 통과, 2026-12-04):
  NIT order 0 줄 3 ko — en `the sterile side`에 맞춰 「테이블의」를 뺌(재확인 NIT로 「떨어져 있어」까지)
  NIT 뉘앙스 2·2 swap ko — 2.3 문장 ko(「점검할게요」)에 맞춤(재확인 NIT로 order 2 줄 1 ko도)
재확인자(Opus) 제안 값:
  order 4 줄 3·why — 리뷰어 값 줄 3이 줄 2를 가리키지 않아 2↔3 교환이 성립(재확인 LOW), 줄 3이 스탠드를 가리키게 함
그대로 둔 것:
  0.0 빈칸 — 빈칸 카드 머리에 문장 ko가 함께 보인다(mobile/src/components/lesson/SentPrompt.tsx 머리 SL:116-122, sheetKo). 리뷰어의 「유지」 조건
  장면과 동떨어진 decoy 15곳(LOW, 리뷰어가 메인 세션 판단으로 넘김) — 값은 묶음 10에서 썼지만 같은 부류가 다른 OR 주제에도 있어
      OR 전 주제 일괄 정비로 넘김(재확인: 위험하거나 ko에 맞는 조립 0건, 이 주제의 같은 부류는 22곳과 장소 구 20.4)
  NIT 2.0 ko 「멸균 팩을」 — 주제 단어 w-pack의 뜻이 「멸균 팩」(재확인)
  NIT 뉘앙스 10·1 장면 3 who — 순회간호사가 견학자를 안내하는 장면이라 역할 모순 아님, 상황 10 답과 무관(재확인)
  NIT 뉘앙스 2·2 why·notes의 「봉인」 — 뜻은 같음
오너 확인으로 넘김(§5): 상황 10 평상복 전제(MEDIUM), keyPhrase 2.1을 들을 사람이 없음, tagline 17이 17.0을 먼저 말함.
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump, join_chunks

P = os.path.join(HERE, 'or-sterile-field.yaml')
d = load(P)
S = d['situations']


def s(i, j, en_head):
    x = S[i]['sentences'][j]
    assert x['en'].startswith(en_head), (i, j, x['en'])
    return x


def setv(x, key, old, new):
    if x[key] == new:
        return
    assert x[key] == old, (key, x[key])
    x[key] = new


def dk(x, k, old, new):
    if x['distractorsKo'][k] == new:
        return
    assert x['distractorsKo'][k] == old, (x['en'], k, x['distractorsKo'][k])
    x['distractorsKo'][k] = new


def blank(x, swap):
    """빈칸 오답만 제자리에서 바꾼다(정답 자리는 그대로)."""
    opts = x['blank']['options']
    for o in opts:
        if o['en'] in swap:
            o['en'] = swap[o['en']]
    got = [o['en'] for o in opts]
    assert x['blank']['answer'] in got and set(swap.values()) <= set(got) and not set(swap) & set(got), (x['en'], got)


def line(oi, li, old_en, new):
    l = S[oi]['order']['lines'][li]
    if l['en'] == new.get('en', old_en) and all(l.get(k) == v for k, v in new.items()):
        return
    assert l['en'] == old_en, (oi, li, l['en'])
    l.update(new)


def owhy(oi, old, new):
    o = S[oi]['order']
    if o['why'] == new:
        return
    assert o['why'] == old, (oi, o['why'])
    o['why'] = new


# ---- §1 메인 세션이 표시한 값
x = s(16, 4, "We'll pull a verified set")
dk(x, 0, '검증된 세트를 바로 반납할게요.', '검증된 세트를 바로 열게요.')
blank(x, {'heavy': 'smaller', 'crowded': 'borrowed', 'narrow': 'labeled'})
setv(x, 'decoy', 'at the front desk', 'a spare drape')

x = s(17, 0, 'Can we immediate-use steam sterilize')
dk(x, 0, '이걸 즉시 사용 증기멸균할 시간이 있을까요?', '이걸 즉시 사용 증기멸균한 적이 있을까요?')
blank(x, {'organize': 'disinfect', 'stabilize': 'rinse', 'deliver': 'package'})

blank(s(2, 4, "I'll hold the wrapper steady"), {'gown': 'box', 'stand': 'cart'})

# ---- §3 seed가 바뀐 상황
x = s(0, 4, 'Please keep clear of the sterile side of the table')
dk(x, 0, '테이블과 침대의 멸균된 쪽에서 떨어져 있어 주세요.', '스탠드의 멸균된 쪽에서 떨어져 있어 주세요.')
dk(x, 1, '세팅된 멸균 테이블은 비워 두지 않아요.', '세팅된 멸균 테이블은 혼자 두고 나가지 않아요.')  # §6 사실문

dk(s(11, 1, 'Only the front from chest to waist'), 0,
   '가슴에서 허리까지의 앞면도 멸균으로 보지 않아요.', '가운의 등 쪽은 처음부터 멸균으로 보지 않아요.')

# 줄 3: 리뷰어 값 `Once the count is done…`은 줄 2를 가리키지 않아 2↔3 교환이 성립했다(재확인 LOW) → 재확인자 제안 값으로 줄 2에 묶음
line(4, 2, 'Once the stand is counted, everything on the field is accounted for.',
     {'en': "Once what's on the stand is counted, everything on the field is accounted for.", 'ko': '스탠드 위 물품을 세고 나면 필드 위 물품이 전부 파악돼요'})
# (재확인 2차 NIT: `the count includes the stand`는 스탠드를 센다는 말로 읽힐 여지 → 세는 대상을 스탠드 위 물품으로)
line(4, 3, "Then I'll share the layout with the team before we start.",
     {'en': "With all of that accounted for, I'll share the layout with the team.", 'ko': '전부 파악됐으니 배치를 팀과 공유할게요'})
owhy(4, '기구를 사용 순서로 배열하고, 스탠드를 손 닿는 곳에 둔 뒤, 스탠드까지 센 다음 필드 위 물품을 확인하고, 시작 전에 팀과 배치를 공유해요.',
     '기구를 배열하고 스탠드까지 놓아야 카운트가 필드 전체를 담고, 그렇게 전부 파악된 뒤에 팀과 배치를 공유해요.')

# 4.4(비keyPhrase) — 상대가 순회간호사라 `you`가 맞지 않음
OLD44 = 'Everything you need should be within easy reach.'
NEW44 = 'Everything we need should be within easy reach.'
x = S[4]['sentences'][4]
if x['en'] == OLD44:
    assert x['chunks'][0] == 'Everything you need'
    x['en'] = NEW44
    x['chunks'][0] = 'Everything we need'
    for w in d['words']:
        if w.get('example') == OLD44:
            w['example'] = NEW44
assert x['en'] == NEW44 and join_chunks(x['chunks']) == NEW44
sc = S[4]['nuance'][1]['scenes'][2]
setv(sc, 'fix', OLD44, NEW44)

blank(s(17, 3, 'Immediate-use sterilization works'), {'chance': 'cycle', 'change': 'case', 'check': 'load'})
setv(s(17, 2, 'If not,'), 'decoy', 'If so,', 'Either way,')

# NIT(메인 세션 값)
line(0, 2, 'Please keep clear of the sterile side while I do it.',
     {'ko': '제가 그 일을 하는 동안 멸균된 쪽에서 떨어져 있어 주세요'})  # 재확인 NIT: 0.4 ko와 같은 「떨어져 있어」
line(2, 0, "I'll check the seal before I peel it open.", {'ko': '벗겨 열기 전에 밀봉 상태를 점검할게요'})  # 재확인 NIT: 2.3 ko와 맞춤
sw = S[2]['nuance'][2]
assert sw['kind'] == 'swap' and sw['answer'] == 'check'
setv(sw, 'ko', '벗겨 열기 전에 밀봉 상태를 확인할게요', '벗겨 열기 전에 밀봉 상태를 점검할게요')

# ---- §4 그 밖에 검토 B 뒤 바뀐 값
dk(s(13, 2, "I'll open a sterile replacement"), 1,
   '카운트 결과는 모두가 들을 수 있게 소리 내어 말해요.', '카운트 결과는 다 듣게 소리 내어 말해요.')
dk(s(7, 2, "Let's re-check that section"), 1,
   '그 부분을 새 멸균포로 다시 덮읍시다.', '한번 오염된 부분은 닦아도 멸균이 아니에요.')

# ---- §6 사실문 오답
dk(s(16, 1, "This tray can't be considered sterile"), 1, '같이 돌린 것도 멸균이 아니에요.', '같이 돌린 것도 살펴봐야 해요.')

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
assert 'Everything you need' not in raw and 'Once the stand is counted' not in raw and '반납할게요' not in raw
# changes(V16: en·ko·chunks·words·goal) — kp 스크립트의 append_changes는 MARK 꼬리를 떼므로 따로 표시해 이어 붙인다.
TAG = '독립 리뷰 반영(2026-12-04, 묶음 10)'
CH = os.path.join(HERE, 'changes-or-sterile-field.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG not in raw:
    ent = [
        {'kind': 'sentence', 'situation': S[4]['title'], 'index': 4, 'fields': ['en', 'chunks'],
         'why': 'Everything you need → Everything we need(상대가 순회간호사라 you가 맞지 않음, 손 닿는 곳에 있어야 하는 사람은 소독간호사와 집도의; 독립 리뷰 LOW)'},
        {'kind': 'word', 'id': 'w-need', 'fields': ['example'], 'why': '예문을 바꾼 4.4 문장으로'},
    ]
    for c in ent:
        c['why'] = f"{TAG}: {c['why']}"
    if not raw.endswith('\n'):
        raw += '\n'
    io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(ent, allow_unicode=True, sort_keys=False, width=10000))
    print('changes', len(ent))
print('ok')
