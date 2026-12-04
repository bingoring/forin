"""독립 리뷰(Fable, REVIEW-fable-or-scrub-gowning.md) 반영 — kp_or-scrub-gowning.py 다음에 돌린다(다시 돌려도 같음).

받아들인 값(리뷰어 제안 그대로):
  HIGH 19.0(순회간호사에게 장갑을 끼워 달라고 함 → 가운 입기를 도와 달라고) · order 19 줄 1 · context 19 scene 0 fix
  MEDIUM order 15 줄 1·why, 15.2 오답①, 12.4 오답①, 17.4 오답①, 17.3 decoy, 6.3 why·오답②, 12.3 오답②
  LOW order 16 줄 3·4 ko·why, order 17 줄 1, 17.1·17.2·5.3·2.0 decoy, 15.0 오답②, order 6 줄 4,
      6.2 why·오답②, swap 7 정답 note, 7.1 오답②, 1.0 goal 2 → 1 / NIT slider 6 cue
제안과 다르게 넣은 값(같은 리뷰어 재확인 대상):
  16.1 오답① — 제안 「…세안대로 가고 있어요」는 노출 처치의 바로 앞 단계(이 주제의 안전 기준이 실패로 봄) → 튄 물질만 바꿈
  18.0 decoy — 리뷰어가 범위 밖 NIT로 남김(검토 B가 본 값), 조립하면 은폐를 돕는 말 → `that tear in the glove,`(같은 자리·같은 모양, 기법 위반↔장갑 찢어짐)
  19.0 why — 리뷰어가 값을 주지 않음, help me gown up이 무엇을 청하는지 한 문장 보탬(오답② 「가운 포장은 빨리 열되」와 겹치지 않게 뒤 묶기로)
오너 확인으로 돌린 것(seed·keyPhrase 범위): tagline 5·15, brief 0·4, 5.0 open-glove 용어, 6.3 keyPhrase를 순회간호사에게 하는 것.
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump, join_chunks

P = os.path.join(HERE, 'or-scrub-gowning.yaml')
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


# HIGH 19.0 — 상대가 순회간호사라 장갑을 끼워 달라는 말이 맞지 않음
OLD19 = "This is a crash open, gown and glove me fast but don't skip sterility."
NEW19 = "This is a crash open, help me gown up fast but don't skip sterility."
KO19 = '이건 응급 개복이에요, 가운 입는 걸 빨리 도와주되 멸균은 건너뛰지 마세요.'
x = S[19]['sentences'][0]
if x['en'] == OLD19:
    x['en'] = NEW19
    x['ko'] = KO19
    x['chunks'] = ['This is a crash open,', 'help me gown up', 'fast', "but don't skip sterility", '.']
    x['words'] = ['w-crash', 'w-gown', 'w-fast', 'w-skip', 'w-sterility']
    x['distractorsKo'][0] = '이건 응급 제왕절개예요, 가운 입는 걸 빨리 도와주되 멸균은 건너뛰지 마세요.'
    x['why'] = x['why'] + ' help me gown up은 가운 뒤를 묶어 주는 일처럼 순회간호사가 할 수 있는 도움을 청하는 말이에요.'
    for w in d['words']:
        if w.get('example') == OLD19:
            w['example'], w['exKo'] = NEW19, KO19
assert x['en'] == NEW19 and join_chunks(x['chunks']) == NEW19
# 재확인(같은 리뷰어): 새 정답 ko와 19.1 정답(가운과 장갑을 열어 주세요)에 가까워진 오답② — 리뷰어 제안 값
dk(x, 1, '이건 응급 개복이에요, 가운 포장은 빨리 열되 멸균은 건너뛰지 마세요.', '이건 응급 개복이에요, 가운 입는 걸 빨리 도와주되 카운트는 건너뛰지 마세요.')
line(19, 0, OLD19, {'en': NEW19, 'ko': '이건 응급 개복이에요, 빨리 입는 걸 도와주되 멸균은 건너뛰지 마세요'})
sc = S[19]['nuance'][1]['scenes'][0]
assert sc['who'] == '순회간호사에게'
if sc['fix'] != "Can you open my gown and gloves fast? I'll call out anything that touches.":
    assert sc['fix'] == "Can you gown and glove me fast? I'll call out anything that touches.", sc['fix']
    sc['fix'] = "Can you open my gown and gloves fast? I'll call out anything that touches."

# MEDIUM
line(15, 0, "My glove just tore against the retractor, so I'm stepping back.",
     {'en': 'My glove just tore against the retractor, so please open me a new pair.',
      'ko': '견인기에 장갑이 찢어졌으니 새 장갑을 열어 주세요', 'note': '요청'})
owhy(15, '찢어졌다고 알리며 물러나고, 교체하는 동안 상처에서 물러나 있고, 다시 낀 뒤 복귀하고, 복귀한 뒤 파손을 기록해요.',
     '찢어졌다고 알리며 새 장갑을 청하고, 교체하는 동안 상처에서 물러나 있고, 다시 낀 뒤 복귀하고, 복귀한 뒤 파손을 기록해요.')
dk(s(15, 2, "I'll step back"), 0, '교체하는 동안 저희 모두 상처에서 물러서 있을게요.', '교체하는 동안 저는 기구대에서 물러서 있을게요.')
dk(s(12, 4, 'If the policy says no'), 0, '시간상 안 된다고 하면 이번 케이스는 빠지셔야 해요.', '규정상 안 된다고 하면 오전 케이스는 빠지셔야 해요.')
dk(s(17, 4, "Let's wash it"), 0, '비누와 물로 씻고 지금 산업보건팀 번호를 찾읍시다.', '씻고 나면 산업보건팀이 다음 절차를 안내해 줘요.')
setv(s(17, 3, 'Page occupational health about'), 'decoy', 'the used needle', 'about scheduling')
x = s(6, 3, "Don't touch the field")
ADD63 = ' 순회간호사에게는 내가 다시 낄 때까지 필드에 새 물품을 올리거나 손대지 말아 달라는 뜻이에요.'
if not x['why'].endswith(ADD63):
    x['why'] = x['why'] + ADD63
dk(x, 1, '제가 장갑을 다시 낄 때까지 기구도 건네지 마세요.', '제가 장갑을 다시 낄 때까지 물품도 열지 마세요.')
dk(s(15, 1, 'My glove is torn'), 1, '다시 끼고 손에 상처가 있나 볼게요.', '벗은 손에 상처가 있나 먼저 볼게요.')
dk(s(12, 3, "Let's check policy"), 1, '규정에 맞춰 덮을지 빠질지 같이 정합시다.', '규정은 수술실 게시판에 붙어 있어요.')

# LOW
line(16, 2, "For that protocol, we need the source patient's labs.", {'ko': '그 프로토콜에는 노출원 환자 검사가 필요해요'})
line(16, 3, 'Along with those labs, bring the exposure form.', {'ko': '그 검사와 함께 노출 보고 양식도 가져와 주세요'})
owhy(16, '눈을 씻고 있다고 알리고, 씻는 동안 프로토콜을 같이 시작해 달라고 하고, 그 프로토콜에 쓸 검사 결과를 말한 뒤, 노출 양식도 가져오게 해요.',
     '눈을 씻고 있다고 알리고, 씻는 동안 프로토콜을 같이 시작해 달라고 하고, 그 프로토콜에 필요한 노출원 환자 검사를 말한 뒤, 노출 양식도 가져오게 해요.')
dk(s(16, 1, 'I had a blood splash'), 0, '눈에 혈액이 튀었는데 아직 세척을 못 했어요.', '눈에 소독약이 튀어서 지금 세척하고 있어요.')
line(17, 0, "I got a needlestick and it's contaminated, so I'm washing it with soap and water now.",
     {'en': "I got a needlestick, so I'm washing it with soap and water now.", 'ko': '바늘에 찔려서 지금 비누와 물로 씻고 있어요'})
setv(s(17, 1, 'Sharps injury'), 'decoy', 'under the light', 'at the scrub sink')
setv(s(17, 2, 'That needle was'), 'decoy', 'in the waste', 'in the sharps bin')
setv(s(5, 3, 'Now stretch the cuff'), 'decoy', 'under my gown sleeve', 'over my other glove')
dk(s(15, 0, 'My glove just tore'), 1, '견인기에 장갑이 젖었어요, 물러날 테니 지금 새 장갑을 주세요.', '견인기에 장갑이 끼었어요, 물러날 테니 지금 새 장갑을 주세요.')
line(6, 3, "Okay, I'm regloved, so we can go back to the field.",
     {'en': "Okay, I'm regloved, so I'm coming back to the field.", 'ko': '다시 꼈으니 필드로 돌아갈게요'})
x = s(6, 2, 'Open me a new glove')
x['why'] = x['why'].replace('수술 중에는 가운 소맷부리가', '가운을 입은 채 장갑만 바꿀 때는 가운 소맷부리가')
assert '가운을 입은 채 장갑만 바꿀 때는' in x['why']
dk(x, 1, '수술 중 장갑을 바꿀 때 가운 소맷부리는 멸균이 아니에요.', '가운을 입은 채 장갑만 바꿀 때 소맷부리는 멸균이 아니에요.')
sw = S[7]['nuance'][2]
k7 = "I'll start the scrub over, this hand isn't clean anymore."
assert sw['kind'] == 'swap' and sw['answer'] == k7
sw['notes'][k7] = '오염이 생기면 닿은 곳만 다시 하지 않고 처음부터 다시 씻는다.'
dk(s(7, 1, 'I touched the sink'), 1, '수도꼭지를 만졌으니 그건 오염된 걸로 칩니다.', '문틀을 만졌으니 그건 오염된 걸로 칩니다.')
setv(s(1, 0, 'Let me open the gown'), 'goal', 2, 1)
setv(s(2, 0, "I'll guide you through"), 'decoy', 'to the glove table', 'the open-glove technique')
# 리뷰어가 범위 밖 NIT로 남긴 18.0 decoy — 넣으면 `…and we can help just cover it up`(은폐를 돕는 말)이라 안전 기준에 걸림
setv(s(18, 0, 'I saw that break'), 'decoy', 'and we can help', 'that tear in the glove,')
sl = S[6]['nuance'][0]
assert sl['kind'] == 'slider'
sl['cue'] = sl['cue'].replace('on your glove fingertip', 'on the fingertip of your glove')
assert 'fingertip of your glove' in sl['cue']

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
assert 'gown and glove me' not in raw and '시간상 안 된다고' not in raw
# changes(V16: en·ko·chunks·words·goal) — kp 스크립트의 append_changes는 MARK 꼬리를 떼므로 따로 표시해 이어 붙인다.
TAG = '독립 리뷰 반영(2026-12-03, 묶음 10)'
CH = os.path.join(HERE, 'changes-or-scrub-gowning.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG not in raw:
    t19, t1 = S[19]['title'], S[1]['title']
    ent = [
        {'kind': 'sentence', 'situation': t19, 'index': 0, 'fields': ['en', 'ko', 'chunks', 'words'],
         'why': "gown and glove me → help me gown up(상대가 순회간호사라 장갑을 끼워 달라는 말이 맞지 않음, 멸균 장갑은 손을 씻은 사람이 끼움; 독립 리뷰 HIGH); −w-glove 태그"},
        {'kind': 'sentence', 'situation': t1, 'index': 0, 'fields': ['goal'],
         'why': '새 goals에서 가운 안쪽만 잡게 하는 문장은 goals[0]이라 goal 2 → 1(독립 리뷰 LOW)'},
    ] + [{'kind': 'word', 'id': w, 'fields': ['example'], 'why': '예문을 바꾼 19.0 문장으로'}
         for w in ('w-crash', 'w-fast', 'w-skip')]
    for c in ent:
        c['why'] = f"{TAG}: {c['why']}"
    if not raw.endswith('\n'):
        raw += '\n'
    io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(ent, allow_unicode=True, sort_keys=False, width=10000))
    print('changes', len(ent))
print('ok')
