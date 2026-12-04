"""독립 리뷰(Fable, REVIEW-fable-or-surgical-fire-1.md 상황 0~10 · -2.md 상황 11~20) 반영 — kp_or-surgical-fire.py 다음에 돌린다(다시 돌려도 같음).

받아들인 값(리뷰어 제안 그대로):
  리뷰 1 HIGH  7.4 decoy `before the case`(`before we start` 조각을 그대로 대신해 정답 둘)
  리뷰 1 MEDIUM 9.1 오답②(새 상대가 순회간호사라 정답과 같은 요청), 5.3 오답 둘, order 9 줄 2·3, order 6 줄 2·4, 3.3 오답 둘,
               4.4 빈칸 `sealed`, 6.4 오답①, 8.4 decoy, swap 8·2 보기 `so I'll start`, decoy 5.1·9.2·6.4(이번에 새로 쓴 것)
  리뷰 1 LOW   7.0 오답①, 0.1 오답②, order 7 줄 3, order 1 줄 3, order 8 줄 3, 10.4 오답①, 8.3 빈칸 `refuse`(리뷰어 후보 `offer`),
               6.0 빈칸·decoy, 9.0 오답①(「챙기」 꼴), 4.0 오답①(상황 4의 「열」 되풀이)
  리뷰 1 NIT   고친 ko가 퍼지지 않은 곳(order 0 줄 1, order 1 줄 2, order 3 줄 2·slider 3·0의 holster → 홀스터)
  리뷰 2 MEDIUM order 16 줄 3(새 16.2 why와 맞게 마취과 처치를 일러 주지 않고 묻는 꼴로), 18.4·order 18 why(「관문」 — 불 끄기는 확인을 기다리지 않음),
               15.0 빈칸(새 tagline이 연기라고 해서 `Smoke`도 맞음), 18.3 decoy·빈칸, order 11(새 tagline 뒤라 요청부터 — 리뷰어 (가)안)
  리뷰 2 LOW   16.1 오답②·18.3 오답①(같은 모양 하나), 19.4 오답②, 사실문 19.1②, 20.2 오답①, 다시 자른 chunks에 decoy 모양 맞춤 13.4·14.3·19.4·20.4,
               16.3 decoy, 빈칸 16.3·18.0·16.4, 16.4 en(`once it's out`의 it이 튜브·불 둘로 읽힘), 18.1 ko(why의 「공기 중 산소는 남아서」와 어긋남 — w-starve exKo도)
  리뷰 2 NIT   사실문 20.1②·15.1①·11.3②, order 20 줄 3 `any of those`
  seed  tagline 19(리뷰 2 MEDIUM (가)안 — 학습자의 order 줄 1·19.3을 먼저 말함, DECISIONS 2026-12-03 기준) → seed-or-surgical-fire-r2.yaml
메인 세션이 쓴 값(Opus 재확인, RECHECK-opus-b11.md):
  order 6·7·1·8·9·16·20의 새 줄 ko(줄 ko는 순서 카드에 그리지 않음 — SentPrompt.tsx OrderPrompt), order 6·9 why, 16.4 why — 통과,
  order 9 줄 2 ko·why만 「그게 준비됐으니」 → 「그게 준비되면」(줄 1은 쓰자고 정하는 말, 재확인 LOW)
  tagline 19는 오너가 승인한 seed를 바꾼 것이라 결과 검토 「정할 것」에 올림(재확인 — DECISIONS 2026-12-03의 「고칠 범위는 오너가 정함」)
재확인으로 더 고친 것(둔 이유가 서지 않음 — 재확인자 값): 19.1 decoy `in the hall` → `by phone`(조립하면 도움 요청이 빠진 지시, 리뷰어 값 `and call for lunch`는
  위기 장면의 우스개라 받지 않음), 7.3 `Can you check under the patient's back for any pooling?`(멸균 상태의 스크럽이 환자 등 아래를 직접 볼 수 없음 —
  같은 상황 slider·swap과 맞춤, ko·tag·why·오답①), NIT 16.4 ko 「빼시면」(튜브 제거는 마취과 몫)
그대로 둔 것:
  3.3과 order 3 줄 3 `I set it down`(리뷰 1 LOW) — 스크럽도 소작기를 건네받고 내려놓아, 자기 습관으로 모범을 보이는 말(재확인 통과)
  나머지 장면과 동떨어진 decoy 15곳(리뷰 1 묶음 19곳 가운데 5.1·6.4·9.2·8.4를 뺀 것) — 묶음 10과 같이 OR 전 주제 일괄 정비로 넘김.
      16.4 decoy `for the label`(조각 확인을 라벨 확인으로)·16.3·19.4 decoy가 둘 다 `until`인 것(재확인 NIT)도 함께
  16.2 오답①(묻는 항목 바꿈, 리뷰어도 대안 없음·해 없음, 재확인 통과), order 20 줄 1의 tagline 되풀이(리뷰어 「둬도 됨」),
  order 6 줄 2↔3이 약하게 열림(재확인 LOW 선택 — 반영 전부터 같던 상태), NIT 6.4 ko 직역 투·8.3 오답② 겹침·12.0 오답①·label·lobby 되풀이
오너 확인으로 넘김: keyPhrase 18.1 `starves the fire` 과장(오너 유지 결정, ko만 고침), 9.0 튜브를 스크럽이 순회간호사에게 가져오게 하는 꼴(리뷰 1 §3, 위험 없음).
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump, join_chunks

T = 'or-surgical-fire'
P = os.path.join(HERE, f'{T}.yaml')
d = load(P)
S = d['situations']


def s(i, j, en_head):
    x = S[i]['sentences'][j]
    assert x['en'].startswith(en_head), (i, j, x['en'])
    return x


def setv(x, key, old, new):
    """old는 값 하나 또는 거쳐 온 값들의 tuple(재확인으로 한 번 더 바꾼 곳 — 어느 단계에서 돌려도 같음)."""
    if x[key] == new:
        return
    assert x[key] in (old if isinstance(old, tuple) else (old,)), (key, x[key])
    x[key] = new


def dk(x, k, old, new):
    if x['distractorsKo'][k] == new:
        return
    assert x['distractorsKo'][k] in (old if isinstance(old, tuple) else (old,)), (x['en'], k, x['distractorsKo'][k])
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
    assert l['en'] in (old_en, new.get('en', old_en)), (oi, li, l['en'])
    l.update(new)


def owhy(oi, old, new):
    o = S[oi]['order']
    if o['why'] == new:
        return
    assert o['why'] in (old if isinstance(old, tuple) else (old,)), (oi, o['why'])
    o['why'] = new


# =========================== 리뷰 1 — 상황 0~10
setv(s(7, 4, "Let's make sure nothing is wet"), 'decoy', 'before the case', 'nothing is kinked')

dk(s(9, 1, 'Can we lower the oxygen before the laser fires'), 1,
   '레이저 전에 산소를 낮춰 달라고 마취과에 말할까요?', '레이저를 쏘기 전에 산소 수치를 볼 수 있을까요?')

x = s(5, 3, "I'll point out the extinguisher")
dk(x, 0, '들어오면서 소화기 위치를 팀에 전할게요.', '들어오면서 비상구 위치를 짚어 드릴게요.')
dk(x, 1, '들어오면서 소화기 위치를 크게 말해 드릴게요.', '들어오면서 경보기 위치를 짚어 드릴게요.')

line(9, 1, 'Now can we lower the oxygen before the laser fires?',
     {'en': 'With those ready, can we lower the oxygen before the laser fires?', 'ko': '그게 준비되면 레이저를 쏘기 전에 산소를 낮출 수 있을까요?'})  # 재확인 LOW: 줄 1은 쓰자고 정하는 말
line(9, 2, "With that done, let's put on eye protection before it fires.",
     {'en': "While anesthesia adjusts that, let's put on eye protection before it fires.", 'ko': '마취과에서 맞추는 동안 쏘기 전에 눈 보호 장비를 착용합시다'})
owhy(9, ('레이저 안전 물품을 먼저 정하고, 산소를 낮출 수 있는지 묻고, 켜지기 전에 보호 장비를 착용한 뒤, 모두 착용했는지 확인하고 시작해요.',
         '레이저 안전 물품을 먼저 정하고, 그게 준비됐으니 산소를 낮출 수 있는지 묻고, 마취과에서 맞추는 동안 보호 장비를 착용한 뒤, 모두 착용했는지 확인하고 시작해요.'),
     '레이저 안전 물품을 먼저 정하고, 그게 준비되면 산소를 낮출 수 있는지 묻고, 마취과에서 맞추는 동안 보호 장비를 착용한 뒤, 모두 착용했는지 확인하고 시작해요.')

line(6, 1, 'Can we titrate the FiO2 down before cautery?',
     {'en': 'With that risk, can we titrate the FiO2 down before cautery?', 'ko': '그런 위험이 있으니 소작 전에 FiO2를 낮출 수 있을까요?'})
line(6, 3, "With that settled, let's be extra careful with every cautery use.",
     {'en': "Once the surgeon knows, let's be extra careful with every cautery use.", 'ko': '집도의가 알고 나면 소작할 때마다 각별히 조심합시다'})
owhy(6, '위험을 먼저 밝히고, 산소를 낮출 수 있는지 묻고, 집도의에게 정해진 값을 알린 뒤, 그에 맞춰 소작에 각별히 조심해요.',
     '위험을 먼저 밝히고, 그 위험 때문에 산소를 낮출 수 있는지 묻고, 집도의에게 정해진 값을 알린 뒤, 집도의가 알고 나면 소작에 각별히 조심해요.')

x = s(3, 3, "I'll holster the Bovie")
dk(x, 0, '집어 들 때마다 보비를 홀스터에서 꺼낼게요.', '내려놓을 때마다 보비 선을 정리할게요.')
dk(x, 1, '보비 출력은 말씀하시는 대로 맞출게요.', '보비 출력은 말씀하시는 대로 전할게요.')

blank(s(4, 4, "I'll check that the drapes are tented"), {'sealed': 'wrinkled'})

x = s(6, 4, "Let's share the plan with the surgeon")
dk(x, 0, '소작 전에 이 계획을 집도의와 함께 점검합시다.', '절개 전에 이 계획을 집도의와 함께 나눕시다.')
setv(x, 'decoy', 'for the invoice', 'with the family')

setv(s(8, 4, "Let's speak up so the whole team hears"), 'decoy', 'so the front desk', 'the whole floor hears')

sw = S[8]['nuance'][[n['kind'] for n in S[8]['nuance']].index('swap')]
OLD82, NEW82 = 'The monitor looked fine earlier, so I\'ll start.', 'The monitor looked fine earlier, so we can start.'
if OLD82 in sw['options']:
    assert sw['answer'] != OLD82 and OLD82 not in sw['before']
    sw['options'][sw['options'].index(OLD82)] = NEW82
    sw['notes'] = {(NEW82 if k == OLD82 else k): v for k, v in sw['notes'].items()}
assert NEW82 in sw['options'] and NEW82 in sw['notes']

setv(s(5, 1, 'Everyone should know our fire response plan'), 'decoy', 'The wall clock', 'our fire drill dates')
setv(s(9, 2, 'Everyone should wear the right eye protection'), 'decoy', 'the right room number', 'the right lead apron')

# LOW
dk(s(7, 0, "There's prep pooling under the patient"), 0, '환자 아래와 옆에 소독제가 고여 있습니다.', '환자 아래 세척액이 고여 있습니다.')
dk(s(0, 1, 'High oxygen plus the Bovie'), 1,
   '고농도 산소, 보비, 알코올 소독제가 이 자리의 주된 화재 위험입니다.', '고농도 산소와 레이저가 이 자리의 주된 화재 위험입니다.')
line(7, 2, "So let's blot it out before we drape.",
     {'en': "Since it can ignite, let's blot it out before we drape.", 'ko': '발화할 수 있으니 드레이프를 덮기 전에 흡수시켜 제거합시다'})
line(1, 2, "With that number, can we lower the FiO2 if it's clinically safe?",
     {'en': "With that number confirmed, can we lower the FiO2 if it's clinically safe?", 'ko': '그 수치가 확인되면 임상적으로 안전할 때 FiO2를 낮출 수 있을까요?'})
line(8, 2, "Let's verbalize when it's safe.",
     {'en': "Either way, let's verbalize when it's safe.", 'ko': '어느 쪽이든 안전해지면 말로 알립시다'})
dk(s(10, 4, "I'll watch the field carefully"), 0,
   '선생님이 FiO2를 관리하시는 동안 저는 수술 필드를 잘 닦을게요.', '선생님이 모니터를 관리하시는 동안 저는 수술 필드를 잘 지켜볼게요.')
blank(s(8, 3, "Let's wait to hear it's safe"), {'refuse': 'offer'})
x = s(6, 0, 'Airway cases carry a high fire risk')
blank(x, {'gauze': 'saline'})
setv(x, 'decoy', 'a long fire risk', 'a high fall risk')
dk(s(9, 0, "Let's use laser-safe drapes"), 0, '레이저 안전 드레이프와 적절한 튜브를 챙깁시다.', '레이저 안전 드레이프와 적절한 튜브를 주문합시다.')
dk(s(4, 0, "Let's tent the drapes"), 0, '열이 고이지 않도록 드레이프를 텐트처럼 세웁시다.', '연기가 고이지 않도록 드레이프를 텐트처럼 세웁시다.')

# NIT — 문장 ko를 고친 것을 카드에 퍼뜨림
line(0, 0, "Let's identify our oxidizer, ignition source, and fuel.", {'ko': '산화제, 발화원, 가연물을 하나씩 짚어 봅시다'})
line(1, 1, "I'll check the monitor and confirm that number.", {'ko': '모니터를 살펴보고 그 수치를 확인할게요'})
line(3, 1, "So let's return the cautery to its holster between uses.", {'ko': '그러니 쓰지 않을 때는 소작기를 홀스터에 돌려놓읍시다'})
sl = S[3]['nuance'][0]
assert sl['kind'] == 'slider'
setv(sl, 'exKo', '소작기는 holster에 넣어 주세요.', '소작기는 홀스터에 넣어 주세요.')
setv(sl, 'why', '소작기는 쓰지 않을 때 holster에 넣어 두는 것이 수술실의 기본 관행이에요. 평소 상기는 부드럽게, 활성 팁이 드레이프 위에 있을 때만 급하게 외쳐요.',
     '소작기는 쓰지 않을 때 홀스터에 넣어 두는 것이 수술실의 기본 관행이에요. 평소 상기는 부드럽게, 활성 팁이 드레이프 위에 있을 때만 급하게 외쳐요.')

# =========================== 리뷰 2 — 상황 11~20
line(16, 2, 'Once the fire is out, the airway has to be re-established.',
     {'en': 'Once the fire is out, what do you need to re-establish the airway?', 'ko': '불이 꺼지면 기도를 다시 확보하는 데 무엇이 필요하세요?', 'note': '필요'})
owhy(16, '튜브 안의 불을 먼저 알리고, 그 튜브를 빼시면 바로 기도에 부을 식염수가 준비됐다고 말하며, 불이 꺼진 뒤 기도 재확보, 그다음 흡입 손상 평가로 닫아요.',
     '튜브 안의 불을 먼저 알리고, 그 튜브를 빼시면 바로 기도에 부을 식염수가 준비됐다고 말하며, 불이 꺼지면 기도 재확보에 무엇이 필요한지 묻고, 그다음 흡입 손상 평가로 닫아요.')

x = s(18, 4, "Let's make sure the gas is off")
setv(x, 'why', 'make sure ... is off로 끝났다고 믿지 않고 확인한 결과를 요구하고, before we go further로 다음 단계로 넘어가기 전의 관문을 세워요.',
     'make sure ... is off로 끝났다고 믿지 않고 확인한 결과를 요구해요. before we go further는 수술을 다시 이어 가기 전이라는 뜻이고, 불을 끄고 타는 것을 치우는 일은 이 확인을 기다리지 않아요.')
owhy(18, '환자에게 가는 산소가 차단됐는지 먼저 묻고, 닫혔으면 가스가 꺼졌다고 소리 내어 확인받고, 그 말을 들은 뒤에야 화재가 산화제를 잃었다고 보고, 그 상태가 유지되는지 보며 다음 단계로 가요.',
     '환자에게 가는 산소가 차단됐는지 먼저 묻고, 닫혔으면 가스가 꺼졌다고 소리 내어 확인받고, 그 말을 들은 뒤에야 화재가 산화제를 잃었다고 보고, 그 상태가 유지되는지 보며 수술을 이어 갈지 정해요. 불을 끄는 일은 이 확인을 기다리지 않아요.')

blank(s(15, 0, 'Fire on the drapes'), {'Smoke': 'Blood', 'Sparks': 'Fluid'})

x = s(18, 3, 'While you shut off the gas')
setv(x, 'decoy', 'the supply boxes away', 'the burning towels away')
blank(x, {'sterile': 'spare'})
dk(x, 0, '가스를 차단하면 환자 쪽으로 가던 가스 흐름이 끊겨요.', '선생님이 가스를 차단하시는 동안 제가 타는 거즈를 치울게요!')

# order 11 — 새 tagline(집도의가 보비를 집으려 함) 뒤라 멈추고 환기하자는 요청부터
O11_OLD = ['Trapped oxygen needs a path to escape.', "So let's ventilate under the drapes before we start.",
           "To do that, let's open up the drapes a bit for airflow.", "I'll check that airflow before we begin."]
O11_NEW = [
    {'en': "Hold on — let's ventilate under the drapes before we start.", 'icon': 'compass', 'ko': '잠깐만요 — 시작 전에 드레이프 아래를 환기시킵시다', 'note': '요청'},
    {'en': 'Trapped oxygen under there needs a path to escape.', 'icon': 'bulb', 'ko': '그 아래 갇힌 산소는 빠져나갈 경로가 필요합니다', 'note': '이유'},
    {'en': "To give it that path, let's open up the drapes a bit.", 'icon': 'chevronUp', 'ko': '그 경로를 만들도록 드레이프를 조금 열어 둡시다', 'note': '방법'},
    {'en': "I'll check the airflow through that gap before we begin.", 'icon': 'magnify', 'ko': '시작 전에 그 틈으로 공기가 통하는지 확인할게요', 'note': '점검'},
]
o = S[11]['order']
if [l['en'] for l in o['lines']] != [l['en'] for l in O11_NEW]:
    assert [l['en'] for l in o['lines']] == O11_OLD, [l['en'] for l in o['lines']]
    assert [l['icon'] for l in o['lines']] == ['bulb', 'compass', 'chevronUp', 'magnify']
    o['lines'] = O11_NEW
owhy(11, '갇힌 산소가 문제라는 원리를 먼저 말하고, 환기하자고 정하고, 드레이프를 조금 열고, 그 공기 흐름을 확인해요.',
     '먼저 멈추고 환기하자고 말하고, 갇힌 산소라는 이유를 대고, 드레이프를 조금 열어 길을 만들고, 그 틈의 공기 흐름을 확인해요.')

# LOW
dk(s(16, 1, "Saline's ready for the airway"), 1, '불붙은 튜브를 빼면 기도 안의 불길도 약해져요.', '튜브를 빼시면 바로 기도에 부을 물 준비됐어요.')
x = s(19, 4, "I'll call for help while you pull the alarm")
dk(x, 1, '병원 비상 번호는 전화기에 붙어 있어요.', '도움이 오면 환자를 옮길 손이 늘어요.')
setv(x, 'decoy', 'while you mop', 'until')
dk(s(19, 1, 'Pull the alarm and call for help now'), 1, '경보를 울리면 병원 전체에 화재가 알려져요.', '경보를 울리면 방 밖에도 화재가 알려져요.')
dk(s(20, 2, 'Do we need early intubation'), 0, '조기 삽관과 중환자실 협진이 필요할까요?', '조기 삽관과 중환자실 이송이 결정됐나요?')
setv(s(13, 4, "Let's share this risk with the whole team"), 'decoy', 'with the front', 'with the front office')
setv(s(14, 3, "During time-out, let's score"), 'decoy', "the parking garage's", "the parking garage's fire risk")
setv(s(20, 4, "Let's watch closely for any signs of swelling"), 'decoy', 'of the lobby', 'for any signs of the lobby')
x = s(16, 3, "I'll call for help while you stop ventilation")
setv(x, 'decoy', 'the front desk', 'until')
blank(x, {'pager': 'warmer', 'chart': 'camera'})
blank(s(18, 0, 'Is the oxygen to the patient shut off'), {'monitor': 'fluid', 'pager': 'suction', 'phone': 'irrigation'})

# 16.4 — once it's out의 it이 튜브·불 둘로 읽힘 → 튜브를 주어로 앞에
OLD164 = "Let's check the tube for any missing pieces once it's out."
NEW164 = "Once the tube is out, let's check it for any missing pieces."
x = S[16]['sentences'][4]
if x['en'] == OLD164:
    assert x['chunks'] == ["Let's check the tube", 'for any missing pieces', 'once', "it's out", '.'], x['chunks']
    assert not [w for w in d['words'] if w.get('example') == OLD164]
    x['en'] = NEW164
    x['chunks'] = ['Once', 'the tube is out', ", let's check it", 'for any missing pieces', '.']
    x['ko'] = '튜브를 빼시면 떨어져 나간 조각이 없는지 같이 확인해요.'
    x['why'] = ('Once the tube is out으로 튜브가 빠진 뒤라는 시점을 먼저 걸고, for any missing pieces로 찾을 대상을 정해요. '
                '기도 화재 뒤에는 빼낸 튜브에서 떨어져 나간 조각이 기도에 남지 않았는지 살펴요.')
assert x['en'] == NEW164 and join_chunks(x['chunks']) == NEW164
setv(x, 'ko', '튜브를 빼면 떨어져 나간 조각이 없는지 같이 확인해요.', '튜브를 빼시면 떨어져 나간 조각이 없는지 같이 확인해요.')  # 재확인 NIT: 튜브 제거는 마취과 몫(16.1 「빼시면」)
blank(x, {'pages': 'needles'})

# 18.1 ko — why의 「공기 중 산소는 남아서」와 맞게(en은 오너 유지 결정)
OLD181, NEW181 = '산화제를 끊으면 불에 가는 산소가 끊겨 불길이 약해집니다.', '산화제를 끊으면 불을 키우던 산소가 줄어 불길이 약해집니다.'
x = s(18, 1, 'Cutting the oxidizer starves the fire')
setv(x, 'ko', OLD181, NEW181)
for w in d['words']:
    if w.get('example') == x['en']:
        setv(w, 'exKo', OLD181, NEW181)

# NIT
dk(s(20, 1, 'Watch for soot, stridor'), 1, '협착음은 들이쉴 때 나는 높은 소리예요.', '협착음은 주로 들이쉴 때 나는 높은 소리예요.')
dk(s(15, 1, 'Smother it and pull'), 0, '덮어 끌 때는 젖은 수건을 주로 써요.', '덮어 끌 때는 젖은 수건을 쓰기도 해요.')
dk(s(11, 3, "Let's open up the drapes a bit"), 1, '조금만 열어도 갇힌 기체가 빠집니다.', '조금만 열어도 갇힌 기체가 덜 고입니다.')
line(20, 2, 'If you see those, do we need early intubation and ICU transfer?',
     {'en': 'If you see any of those, do we need early intubation and ICU transfer?', 'ko': '그중 하나라도 보이면 조기 삽관과 중환자실 이송이 필요할까요?'})

# =========================== 재확인(Opus, RECHECK-opus-b11.md) 반영
# 19.1 decoy — 메인은 `in the hall`을 뒀으나 조립하면 도움 요청이 빠진 지시(재확인 LOW). 리뷰어 값 `and call for lunch`는 위기 장면의 우스개라 받지 않고
# 재확인자 값(`now` 자리와 같은 부사구 — 두 행동이 다 남음)
setv(s(19, 1, 'Pull the alarm and call for help now'), 'decoy', 'in the hall', 'by phone')

# 7.3 — 멸균 상태의 스크럽이 환자 등 아래를 직접 보겠다는 말(같은 상황 slider·swap은 순회간호사에게 부탁하게 가르침). 둔 이유가 서지 않음(재확인 LOW) → 재확인자 값
OLD73 = "I'll check under the patient's back for any pooling."
NEW73 = "Can you check under the patient's back for any pooling?"
x = S[7]['sentences'][3]
if x['en'] == OLD73:
    assert x['chunks'] == ["I'll", 'check', "under the patient's back", 'for any pooling', '.'], x['chunks']
    assert not [w for w in d['words'] if w.get('example') == OLD73]
    x['en'] = NEW73
    x['chunks'] = ['Can you', 'check', "under the patient's back", 'for any pooling', '?']
    x['ko'] = '환자 등 아래 고인 곳이 없는지 확인해 주실래요?'
    x['tag'] = '점검 부탁'
    x['why'] = ('Can you check ...?로 멸균 가운을 입은 스크럽이 손댈 수 없는 환자 등 아래를 순회간호사에게 부탁해요. '
                "under the patient's back처럼 눈에 안 띄는 곳을 짚어 고인 곳을 놓치지 않게 해요.")
    assert x['distractorsKo'] == ['환자 등 아래 고인 곳을 닦을 수건을 챙길게요.', '환자 등 아래 고인 곳은 눈에 잘 안 띄어요.'], x['distractorsKo']
    x['distractorsKo'][0] = '환자 등 아래 고인 곳을 바로 닦아 주실래요?'
assert x['en'] == NEW73 and join_chunks(x['chunks']) == NEW73 and OLD73 not in str(d)

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
assert 'decoy: before the case' not in raw and 'so I\'ll start' not in raw and 'the airway has to be re-established' not in raw
assert 'holster에' not in raw and OLD164 not in raw and OLD181 not in raw
# changes(V16: en·ko·chunks) — kp 스크립트의 append_changes는 MARK 꼬리를 떼므로 따로 표시해 이어 붙인다.
TAG = '독립 리뷰 반영(2026-12-04, 묶음 11)'
CH = os.path.join(HERE, f'changes-{T}.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG not in raw:
    ent = [
        {'kind': 'sentence', 'situation': S[16]['title'], 'index': 4, 'fields': ['en', 'chunks', 'ko'],
         'why': "Let's check the tube … once it's out → Once the tube is out, let's check it …(it이 튜브인지 불인지 흐림 — 같은 주제의 once it's out은 불을 가리킴; ko 「빼면 빠진 조각」 겹침도; 독립 리뷰 LOW)"},
        {'kind': 'sentence', 'situation': S[18]['title'], 'index': 1, 'fields': ['ko'],
         'why': 'ko 「불에 가는 산소가 끊겨」 → 「불을 키우던 산소가 줄어」(같은 문장 why의 「공기 중 산소는 남아서」와 어긋남; en은 오너 유지 결정 그대로; 독립 리뷰 LOW)'},
    ]
    for c in ent:
        c['why'] = f"{TAG}: {c['why']}"
    if not raw.endswith('\n'):
        raw += '\n'
    io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(ent, allow_unicode=True, sort_keys=False, width=10000))
    print('changes', len(ent))
TAG2 = '재확인 반영(2026-12-04, 묶음 11)'
raw = io.open(CH, encoding='utf-8').read()
if TAG2 not in raw:
    ent = [{'kind': 'sentence', 'situation': S[7]['title'], 'index': 3, 'fields': ['en', 'chunks', 'ko'],
            'why': f"{TAG2}: I'll check under the patient's back … → Can you check …?(멸균 상태의 스크럽은 환자 등 아래를 직접 볼 수 없음 — 같은 상황 slider·swap처럼 순회간호사에게 부탁; 재확인 LOW)"}]
    io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(ent, allow_unicode=True, sort_keys=False, width=10000))
    print('changes', len(ent))
print('ok')
