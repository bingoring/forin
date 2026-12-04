"""독립 리뷰(Fable, REVIEW-fable-or-latex-allergy.md) 반영 — kp_or-latex-allergy.py 다음에 돌린다(다시 돌려도 같음).

받아들인 값(리뷰어 제안 그대로):
  HIGH  order 15(새 tagline이 이미 에피네프린·수액을 지시 — 요청받은 약 준비를 먼저, 줄 넷·why), 16.2 decoy(`all nitrile items` 반대말 → 장소 자리)
  MEDIUM 15.4 오답②, 19.5 오답(같은 모양 하나), 18.3 빈칸(대명사 → 구동사 `bottoming out`의 out), 10.5 en(`add it` → `add the dose`, 빈칸 정답 하나로),
         18.4 오답①(18.1과 겹치던 오답 — 리뷰어의 「유지할 때」 값), 16.1 오답①, 사실문 3.2
  LOW   order 19 why, 19.3 오답①, 사실문 17.5, decoy 15.4·13.3·8.4·19.5·20.5·17.1·19.1, slider 4·0 cue
  seed  persona 16 speakingStyle(오너 확인으로 올라온 값이지만 DECISIONS 2026-12-04 기준 — 상대 말투가 학습자의 감별을 먼저 하지 않게)
        → seed-or-latex-allergy-r2.yaml, _apply_canon.py seed r2
메인 세션이 쓴 값(리뷰어 제안과 다름 → 재확인 대상):
  order 14 줄 4 — 리뷰어 값 `Until you do, …`는 「알려 주면 지켜보기를 멈춘다」로도 읽혀 `Even if you don't, …`로 줄 3의 조건에 묶음(why 끝도)
  15.4 오답① — 리뷰어 값 「에피네프린을 더 뽑아 둘까요?」는 `get more epinephrine`의 뜻(가져오다·준비하다)과 겹칠 수 있어 묻는 물건(수액)을 바꿈
  18.5 빈칸 — 리뷰어가 값을 못 찾음. 대명사 자리는 두고 장면에서도 맞는 `his`만 `its`로
  20.5 빈칸(LOW, 같은 이유) — 단수 they로 맞는 `them`과 `him`을 `us`·`you`로
  19.4 빈칸(LOW) — 장면과 동떨어진 `Appendicitis`·`Hernia` → 같은 분야에서 라텍스로 생길 수 없는 `Pneumothorax`·`Atelectasis`
그대로 둔 것:
  8.4 빈칸 `examined` — 리뷰어도 같은 분야의 틀린 동사를 찾지 못함, 빈칸 카드 머리에 문장 ko 「진찰할 때」가 보임(SentPrompt.tsx sheetKo)
  17.0 decoy `every plastic item` — 반대말이 아니고(플라스틱은 중립), 장소 구로 바꾸면 제거 범위를 좁히는 말이 됨(리뷰어도 대안 없음)
  19.2 빈칸 `by` — 리뷰어 통과 판정
  14.5 goal 2 — order 14 줄 4를 고친 것으로 충분(리뷰어)
  뉘앙스 14 세 장의 청자(마취과 의사) — 따로 선 장면이라 모순 없음(리뷰어), cue에 한 구절을 더하면 길이만 늘어남
  15.3 빈칸 `appendicitis`·`hernia` — 검토 B 통과 값, 리뷰어는 19.4만 권함
  NIT 검토 입력 파일의 keyPhrases 줄이 옛 값 — _review_input.py가 in-json이 아니라 정본 keyPhrases를 읽음(정본·merge는 새 값 확인됨)
오너 확인으로 넘김: tagline 6(`…related to my latex allergy?`가 알레르기를 이미 정해 6.2·6.4의 「위험 가늠」과 살짝 어긋남 —
  리뷰어 제안 `…could that have anything to do with latex?`), keyPhrase 18.1·18.4가 같은 보고(18.2·18.5와 같은 짝 구조라 오답만 갈라 둠).
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump, join_chunks

T = 'or-latex-allergy'
P = os.path.join(HERE, f'{T}.yaml')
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


# ---- HIGH
# order 15 — 새 tagline `Her pressure's tanking — get me epinephrine and open the fluids wide!`에 응답하는 순서로
O15_OLD = ["She's flushed and wheezing — this looks like anaphylaxis.",
           "So I'm calling for help and removing all latex from the field now.",
           'Epinephrine is drawn up and ready for your order.',
           "I'll keep her pressure and skin in view and chart everything after this."]
O15_NEW = [
    {'en': 'Epinephrine is drawn up and ready.', 'icon': 'pill', 'ko': '에피네프린을 뽑아 올려 준비했어요', 'note': '준비'},
    {'en': "With that ready, I'm opening fluids wide and calling for help.", 'icon': S[15]['sentences'][1]['icon'],
     'ko': '그게 준비됐으니 수액을 활짝 열고 도움을 부를게요', 'note': '조치'},
    {'en': "While help comes, I'm removing all latex from the field.", 'icon': 'run',
     'ko': '도움이 오는 동안 필드에서 라텍스를 전부 제거할게요', 'note': '제거'},
    {'en': "Once it's all off, I'll keep her pressure and skin in view.", 'icon': 'monitor',
     'ko': '다 치우면 혈압과 피부를 계속 볼게요', 'note': '감시'},
]
o = S[15]['order']
if [l['en'] for l in o['lines']] != [l['en'] for l in O15_NEW]:
    assert [l['en'] for l in o['lines']] == O15_OLD, [l['en'] for l in o['lines']]
    o['lines'] = O15_NEW
owhy(15, '증상을 보고 아나필락시스 같다고 알리고, 그래서 도움을 부르며 노출원을 제거한 뒤, 마취과 지시에 맞춰 에피네프린을 준비해 두고, 계속 지켜봐요.',
     '요청받은 에피네프린이 준비됐다고 먼저 알리고, 수액을 열며 도움을 부르고, 도움이 오는 동안 노출원을 치운 뒤, 다 치우면 계속 지켜봐요.')
assert S[15]['sentences'][0]['en'] == O15_NEW[0]['en']

setv(s(16, 2, "I'll pull all latex items off the field"), 'decoy', 'all nitrile items', 'out of the room')

# ---- MEDIUM
x = s(15, 4, 'Her pressure is still tanking')
dk(x, 0, '맥박이 계속 급격히 빨라져요 — 에피네프린을 더 가져올까요?', '혈압이 계속 급격히 떨어져요 — 수액을 더 가져올까요?')  # 메인 값
dk(x, 1, '호흡이 계속 급격히 거칠어져요 — 에피네프린을 더 가져올까요?', '혈압이 계속 급격히 떨어져요 — 방금 잰 값이 화면에 떴어요.')
setv(x, 'decoy', 'The room is cold,', 'is still cycling')

x = s(19, 5, "Here's the bronchodilator")
if x['distractorsKo'] != ['기관지 확장제 여기 있어요, 어댑터도 끼워 뒀어요.', '기관지 확장제는 기관 튜브로 뿌려 넣어요.']:
    assert x['distractorsKo'] == ['기관지 확장제는 기관 튜브로 뿌려 넣어요.', '기관지 확장제는 보통 호흡 회로로 들어가요.'], x['distractorsKo']
    x['distractorsKo'] = ['기관지 확장제 여기 있어요, 어댑터도 끼워 뒀어요.', '기관지 확장제는 기관 튜브로 뿌려 넣어요.']
setv(x, 'decoy', 'is out of date', 'is on the phone')

# 18.3 — 대명사 빈칸(His도 맞음) → 구동사 조각. 정답 자리(넷째)는 그대로
x = s(18, 3, "Her pressure's bottoming out")
NEW183 = {'answer': 'out', 'options': [{'en': 'up'}, {'en': 'off'}, {'en': 'over'}, {'en': 'out'}]}
if x['blank'] != NEW183:
    assert x['blank'] == {'answer': 'Her', 'options': [{'en': 'His'}, {'en': 'My'}, {'en': 'Your'}, {'en': 'Her'}]}, x['blank']
    x['blank'] = NEW183

blank(s(18, 5, "I'll cycle her blood pressure"), {'his': 'its'})  # 메인 값
blank(s(20, 5, "I'll watch her for the rest"), {'him': 'you', 'them': 'us'})  # 메인 값(LOW)

# 10.5 — `add it to the bag`의 it이 약병이라 tape·clamp도 정답이 됨 → `add the dose`
OLD105 = "This vial is latex-free, so I'll add it to the bag."
NEW105 = "This vial is latex-free, so I'll add the dose to the bag."
x = S[10]['sentences'][5]
if x['en'] == OLD105:
    assert x['chunks'] == ['This vial', 'is latex-free,', "so I'll add it", 'to the bag', '.'], x['chunks']
    x['en'] = NEW105
    x['chunks'][2] = "so I'll add the dose"
    for w in d['words']:
        if w.get('example') == OLD105:
            w['example'] = NEW105
assert x['en'] == NEW105 and join_chunks(x['chunks']) == NEW105 and x['blank']['answer'] == 'vial'

dk(s(18, 4, 'The fluid bolus is running wide open'), 0,
   '대구경 라인으로 수액 볼루스가 천천히 들어가고 있어요.', '대구경 라인으로 수액 볼루스를 방금 새 백으로 바꿨어요.')
dk(s(16, 1, 'Should we hold any new medications'), 0,
   '케이스가 끝날 때까지 새 약물은 보류할까요?', '조사한 내용은 마취 기록에 함께 남겨요.')
dk(s(3, 2, "I'll set aside anything we're unsure about"), 0,
   '성분을 알아낸 뒤 빼 둔 건 돌려놓을게요.', '성분을 알아낸 뒤 빼 둔 건 알려 드릴게요.')  # 사실문

# order 14 줄 4 — 학습자의 덧붙임이라 자리가 풀림(3↔4) → 줄 3의 조건에 묶음(메인 값)
line(14, 3, "I'm watching her pressure and skin closely right now.",
     {'en': "Even if you don't, I'm watching her pressure and skin closely too.", 'ko': '안 보이더라도 저도 혈압과 피부를 가까이서 지켜보고 있어요'})
owhy(14, '무엇을 지켜볼지 먼저 말하고, 혈압 저하도 그런 이른 징후일 수 있다고 덧붙인 뒤, 그 저하를 포함해 무엇이든 보이면 바로 말해 달라고 하고, 나도 지금 가까이서 지켜보고 있다고 알려요.',
     '무엇을 지켜볼지 먼저 말하고, 혈압 저하도 그런 이른 징후일 수 있다고 덧붙인 뒤, 그 저하를 포함해 무엇이든 보이면 바로 말해 달라고 하고, 보이지 않더라도 나도 가까이서 지켜보고 있다고 알려요.')

# ---- LOW
owhy(19, '라텍스로 인한 기관지 경련이라 알리며 라텍스 물품을 치우겠다고 하고, 그래서 도움을 부르고, 도움이 오는 동안 기관지 확장제를 준비하고, 에피네프린도 준비됐다며 지금 쓸지 물어요.',
     '라텍스로 인한 기관지 경련이라 알리며 라텍스 물품을 치우겠다고 하고, 그래서 도움을 부르고, 도움이 오는 동안 기관지 확장제를 준비하고, 에피네프린이 1차 약이라 미루지 않고 지금 쓸지 물어요.')
dk(s(19, 3, 'You can barely ventilate her'), 0, '맥박이 겨우 잡히네요 — 도움을 부를게요.', '환기가 겨우 되고 있네요 — 백이 뻑뻑해요.')
dk(s(17, 5, "I'm wiping down everything"), 1, '닦은 물품은 다 마르면 다시 써요.', '닦은 물품은 한쪽에 모아 둘게요.')  # 사실문
setv(s(13, 3, "Yes, that's true"), 'decoy', 'is a spinal', 'on the morning list')
setv(s(8, 4, 'Were they wearing latex gloves'), 'decoy', 'your throat', 'a paper mask')
setv(s(20, 5, "I'll watch her for the rest"), 'decoy', 'is stable', 'of this shift')
setv(s(17, 1, 'Everyone re-glove'), 'decoy', 'at the sink', 'with clean hands')
setv(s(19, 1, 'Should we increase oxygen'), 'decoy', 'the room lights', 'the suction')
blank(s(19, 4, 'Bronchospasm from the latex'), {'Appendicitis': 'Pneumothorax', 'Hernia': 'Atelectasis'})  # 메인 값

sl = S[4]['nuance'][0]
assert sl['kind'] == 'slider'
setv(sl, 'cue', '동료가 "표지는 왜 문에 붙여요?" 하고 물어요. 표지의 목적을 말하려면?',
     '동료가 "누구한테까지 알려야 해요?" 하고 물어요. 들어오는 사람까지 닿게 하려면?')

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
assert 'all nitrile items' not in raw and 'add it to the bag' not in raw and 'drawn up and ready for your order' not in raw
# changes(V16) — kp 스크립트의 append_changes는 MARK 꼬리를 떼므로 따로 표시해 이어 붙인다.
TAG = '독립 리뷰 반영(2026-12-04, 묶음 11)'
CH = os.path.join(HERE, f'changes-{T}.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG not in raw:
    ent = [
        {'kind': 'sentence', 'situation': S[10]['title'], 'index': 5, 'fields': ['en', 'chunks'],
         'why': "so I'll add it → so I'll add the dose(it이 약병이라 영어만으로는 약을 수액백에 섞는다는 뜻이 드러나지 않고 빈칸 tape·clamp도 맞는 말이 됨; 독립 리뷰 MEDIUM)"},
        {'kind': 'word', 'id': 'w-bag', 'fields': ['example'], 'why': '예문을 바꾼 10.5 문장으로'},
    ]
    for c in ent:
        c['why'] = f"{TAG}: {c['why']}"
    if not raw.endswith('\n'):
        raw += '\n'
    io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(ent, allow_unicode=True, sort_keys=False, width=10000))
    print('changes', len(ent))
print('ok')
