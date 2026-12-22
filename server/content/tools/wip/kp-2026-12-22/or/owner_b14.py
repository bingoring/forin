# -*- coding: utf-8 -*-
"""결과 검토 오너 결정 반영(2026-12-22, 오너 「추천대로·묶음 15 시작」, 중재자 경유) — recheck_b14.py 다음에 돌린다(다시 돌려도 같음).

정할 것 2의 7곳(검토 요약 표의 번호):
  1 regional 17.2 if → in case            2 regional 19.2 ko(+ order 19 줄 4 ko)
  3 regional 12.2 수분은 「유지」로만      4 regional 15.0(+ 15.3, order 15 줄 1) 본 것 먼저·걱정 뒤
  5 regional 20.0 마취과의 말로 전함(+ order 20 줄 1·2, slider 20 example)
  7 regional 상황 12 skills(seed r2)       8 induction 5.3
그대로 둠: 6 regional 9.0, 9 induction 상황 10의 문장 순서, 정할 것 3 여섯 곳.
15.3의 앞 절은 중재자의 지적과 오너의 답(2026-12-22 「추천대로 바꾸기」, 이 세션에서 직접)으로 다시 바꿨다.
en·chunks는 표와 RECHECK-opus-b14.md 4절의 값이다. 15.3 en과 아래의 why·오답·decoy·빈칸·order·예문은 작업 세션(Opus)이 썼고, 모두 Fable이 다시 리뷰했다(REVIEW-fable-owner-b14.md: CRITICAL·HIGH·MEDIUM 0, LOW 4·NIT 4).
재리뷰 반영(리뷰어 값 그대로): LOW 4(12.2 ko 「통증을」, 12.2②, 15.0①, context 15 장면 2), 7.0①의 대안, NIT 1(20.0 ko 「마취과 선생님 말씀으로는」). 그대로 둔 NIT 3: 16.4①, induction 5.3 ko, 15.3①.
"""
import io, json, os
import yaml
from _fable_lib import Doc, HERE

CH = {'or-regional-spinal': [], 'or-induction-airway': []}
EARLIER = {'15.3': 'Her breathing is struggling — could the block be too high?'}  # 이 스크립트가 처음 넣었던 값(c74f51c9)


def put(D, ref, old_en, fields, reason, /, **new):
    """문장 하나를 통째로 새 값으로 바꾼다. 이미 새 값이면 지나간다."""
    x = D.s(ref); assert x['en'] in (old_en, new.get('en', old_en), EARLIER.get(ref)), (ref, x['en'])
    for k, v in new.items():
        if x[k] != v: x[k] = v; D.n += 1
    b = x['blank']; assert b['answer'] in [o['en'] for o in b['options']] and len({o['en'] for o in b['options']}) == 4, ref
    i, j = map(int, ref.split('.'))
    CH[D.t].append({'kind': 'sentence', 'situation': D.S[i]['title'], 'index': j, 'fields': fields, 'why': reason})


def ex(D, wid, ref, log=False):
    """단어 카드 예문을 바뀐 문장에 맞춘다. 예문을 처음 바꾸는 카드는 변경 목록에도 적는다(log)."""
    if log: CH[D.t].append({'kind': 'word', 'id': wid, 'fields': ['example'], 'why': f'예문으로 쓰던 {ref}의 새 문장에 맞춤'})
    w, = [w for w in D.d['words'] if w['id'] == wid]; x = D.s(ref)
    if (w['example'], w['exKo']) != (x['en'], x['ko']): w['example'], w['exKo'] = x['en'], x['ko']; D.n += 1


D = Doc('or-regional-spinal')
# 1 — 17.2
put(D, '17.2', "I'll set up for pacing if the atropine doesn't work.", ['en', 'ko', 'chunks'], '`if`는 약이 듣지 않은 뒤에야 준비한다는 말로 들려 17.4·order 17과 같은 in case로',
    en="I'll set up for pacing in case the atropine doesn't work.", ko='아트로핀이 듣지 않을 때를 대비해 페이싱을 준비할게요.',
    chunks=["I'll set up", 'for pacing', 'in case', "the atropine doesn't work", '.'],
    why="in case the atropine doesn't work로 약이 듣지 않을 때를 미리 대비한다는 뜻을 붙여요. set up은 준비한다는 말이고, 페이싱을 시작할지는 마취과가 정해요.",
    distractorsKo=['아트로핀이 듣지 않을 때를 대비해 도움을 요청할게요.', '페이싱 패드가 피부에 잘 붙어 있는지 눌러 볼게요.'])
ex(D, 'w-pacing', '17.2')
# 2 — 19.2 ko
put(D, '19.2', "I'm calling for help — want me to draw up a benzodiazepine?", ['ko'], 'draw up은 약을 주사기에 뽑는다는 말이라 「준비할까요」를 「뽑아 둘까요」로(en 그대로)',
    ko='도움을 요청할게요 — 벤조디아제핀을 뽑아 둘까요?',
    why="I'm calling for help로 도움 요청을 먼저 알리고 want me to draw up으로 약을 주사기에 뽑아 둘지 물어요. 항경련제를 쓸지는 마취과가 정해서 간호사는 먼저 물어요.")
ex(D, 'w-benzodiazepine', '19.2')
D.line(19, 4, "With those ready, I'll draw up a benzodiazepine on your order.", ko='그게 준비되면 지시하시는 대로 벤조디아제핀을 뽑아 둘게요')
D.why(19, '지시에 따라 약을 준비하는 순서예요', '지시에 따라 약을 뽑아 두는 순서예요')
# 3 — 12.2
put(D, '12.2', 'If a headache starts, lying down and staying hydrated can ease it.', ['en', 'ko', 'chunks'], '2023 다학회 지침은 수분을 유지하라고만 하고 두통을 덜어 준다고 하지 않아, 덜어 주는 일은 눕기에만 붙임',
    en='If a headache starts, lying down can ease it — and stay hydrated.', ko='두통이 생기면 누워 있는 게 통증을 덜어 줄 수 있어요 — 수분도 잘 유지하세요.',
    chunks=['If a headache starts', ', lying down', 'can ease it', '— and stay hydrated', '.'],
    why='If a headache starts로 두통이 생긴 뒤의 이야기라고 먼저 밝혀요. can ease it은 없애 준다는 약속이 아니라 덜어 줄 수 있다는 말이고, 수분 이야기는 and stay hydrated로 따로 덧붙여요.',
    decoy='— and stay awake',
    distractorsKo=['두통이 생기면 누워 있는 게 통증을 덜어 줄 수 있어요 — 저희에게 알려 주세요.', '두통이 생기면 누워 있는 게 통증을 덜어 줄 수 있어요 — 편히 쉬고 계세요.'])
ex(D, 'w-hydrated', '12.2')
# 4 — 15.0·15.3·order 15 줄 1
put(D, '15.0', "The block level is too high — she's struggling to breathe.", ['en', 'ko', 'chunks'], '간호사가 원인을 먼저 단정하던 말 → 본 것을 먼저, 원인에 대한 걱정을 뒤에(새 tagline의 what are you seeing?에 답함)',
    en="She's struggling to breathe — I'm worried the block level is too high.", ko='호흡하기 힘들어하고 있어요 — 블록 레벨이 너무 높은 것 같아 걱정돼요.',
    chunks=["She's struggling", 'to breathe', "— I'm worried", 'the block level', 'is too high', '.'],
    why="She's struggling to breathe로 눈에 보이는 상태를 먼저 말하고, I'm worried로 원인에 대한 걱정을 이어요. 원인을 판단하는 사람은 마취과라 단정하지 않아요.",
    distractorsKo=['말하기 힘들어하고 있어요 — 블록 레벨이 너무 높은 것 같아 걱정돼요.', '호흡하기 힘들어하고 있어요 — 혈압도 떨어지는 것 같아 걱정돼요.'])
ex(D, 'w-struggle', '15.0', log=True)
put(D, '15.3', 'Her breathing is struggling — the block went too high.', ['en', 'ko', 'chunks', 'words'], '15.0과 같은 원인 단정 → 증상을 말하고 원인은 마취과에 묻는 말로. 앞 절은 breathing에 struggle을 써서 어색해 labored로(오너 2026-12-22 「추천대로 바꾸기」); −w-struggle',
    en='Her breathing looks labored — could the block be too high?', ko='호흡이 힘겨워 보여요 — 블록이 너무 높은 걸까요?',
    chunks=['Her breathing', 'looks labored', '— could the block', 'be too high', '?'], words=['w-breath', 'w-block', 'w-too', 'w-high'],
    why='looks labored로 숨을 힘들게 쉬는 모습을 본 대로 말하고, could the block be too high?로 원인은 단정하지 않고 물어요. 판단은 마취과 의사가 해요.',
    decoy='— could the monitor',
    distractorsKo=['호흡이 힘겨워 보여요 — 기도가 좁아진 걸까요?', '목소리가 작아졌어요 — 블록이 너무 높은 걸까요?'],
    blank={'answer': 'block', 'options': [{'en': 'block'}, {'en': 'tray'}, {'en': 'lamp'}, {'en': 'cuff'}]})
D.line(15, 1, "The block level is too high — she's struggling to breathe.", en=D.s('15.0')['en'], ko=D.s('15.0')['ko'].rstrip('.'))
# 5 — 20.0·order 20 줄 1·2·slider 20
put(D, '20.0', "The spinal didn't give us enough coverage.", ['en', 'ko', 'chunks'], '환자에게 실패를 간호사가 확정해 말하던 것 → 마취과 의사의 말로 전함(goal 1 「충분하지 않았음을 알리고」는 그대로)',
    en="The anesthesiologist says the spinal didn't give us enough coverage.", ko='마취과 선생님 말씀으로는 척추마취 범위가 충분하지 않았어요.',
    chunks=['The anesthesiologist says', 'the spinal', "didn't give us", 'enough coverage', '.'],
    why="The anesthesiologist says로 누가 판단했는지 먼저 밝혀, 간호사가 실패를 정하는 말이 되지 않아요. didn't give us처럼 us를 쓰면 환자 탓이 아니라 우리 쪽 결과라는 느낌이 들어요.",
    decoy='enough relaxation',
    distractorsKo=['마취과 선생님 말씀으로는 척추마취 시간이 충분하지 않았어요.', '마취과 선생님 말씀으로는 근육 이완이 충분하지 않았어요.'],
    blank={'answer': 'spinal', 'options': [{'en': 'spinal'}, {'en': 'monitor'}, {'en': 'sedative'}, {'en': 'tourniquet'}]})
ex(D, 'w-enough', '20.0', log=True)
D.line(20, 1, "The spinal didn't give us enough coverage.", en=D.s('20.0')['en'], ko='마취과 선생님 말씀으로는 척추마취 범위가 충분하지 않았어요')
D.line(20, 2, 'So the anesthesiologist will talk with you about general anesthesia.', en="So they'll talk with you about general anesthesia.", ko='그래서 선생님이 전신마취에 대해 말씀드릴 거예요')
D.why(20, '부족했다는 상황을 설명하고, 그래서 마취과 선생님이 전신마취를 설명할 거라고 알리고', '범위가 부족했다는 마취과 선생님의 말을 전하고, 그래서 선생님이 전신마취를 설명할 거라고 알리고')
s = D.nu(20, 'slider')
if (s['example'], s['exKo']) != (D.s('20.0')['en'], D.s('20.0')['ko']): s['example'], s['exKo'] = D.s('20.0')['en'], D.s('20.0')['ko']; D.n += 1
# 재리뷰(Fable, REVIEW-fable-owner-b14.md) 반영 — 옆 값 둘. 12.2·15.0①·20.0 ko는 위의 값에 바로 넣었다
D.dk('7.0', 0, '혈압과 심박수가 둘 다 너무 낮아요.', '혈압과 심박수가 둘 다 낮고 안색이 창백해요.')  # 「낮아요」는 떨어지는 중임을 가림(검토 B·묶음 13의 선)
c = D.nu(15, 'context')['scenes'][1]  # 차트 기록이 원인을 단정해 새 15.0·15.3과 어긋남(L4)
D._set(c, 'en', 'Help called when the block rose too high; airway support is in progress now.', 'Help called when her breathing became labored; airway support is in progress now.', 'context 15')
D.save()

I = Doc('or-induction-airway')
# 8 — 5.3
put(I, '5.3', "Tube's in — let's keep our voices down now.", ['en', 'ko', 'chunks', 'words'], '상대의 첫마디(Tube\'s in)를 되풀이하고 확인 중에 들어갔다고 단정함 → 확인하는 동안 조용히 하자는 말로; −w-tube, +w-confirm·w-placement',
    en="Let's keep our voices down while you confirm placement.", ko='위치를 확인하시는 동안 목소리를 낮춰요.',
    chunks=["Let's keep", 'our voices down', 'while you', 'confirm placement', '.'], words=['w-voice', 'w-confirm', 'w-placement'],
    why="Let's keep our voices down으로 조용히 하자고 함께 제안하고, while you로 위치를 확인하는 사람이 마취과 의사라는 것을 밝혀요. 조용해야 호흡음이 잘 들려요.",
    decoy='confirm the schedule',
    distractorsKo=['위치를 확인하시는 동안 음악 소리를 낮춰요.', '위치를 확인하시는 동안 의자를 낮춰요.'],
    blank={'answer': 'voices', 'options': [{'en': 'lights'}, {'en': 'voices'}, {'en': 'sleeves'}, {'en': 'charts'}]})
ex(I, 'w-voice', '5.3', log=True)
I.save()

# 정본 입력(in-json) — keyPhrase 4문장과 skills 12
P = os.path.join(HERE, 'in-or-regional-spinal.json'); inj = json.load(io.open(P, encoding='utf-8'))
for i, j in ((12, 2), (15, 0), (17, 2), (20, 0)): inj['situations'][i]['keyPhrases'][j] = D.S[i]['sentences'][j]['en']
inj['situations'][12]['skills'] = ['PDPH 설명', '두통 안내', '환자 안심']
io.open(P, 'w', encoding='utf-8').write(json.dumps(inj, ensure_ascii=False, indent=1))

# 변경 목록 — 이 표지의 항목은 늘 파일 끝에 있으므로 거기서부터 다시 쓴다
TAG = '오너 결정 반영(2026-12-22, 묶음 14 결과 검토)'
for t, ent in CH.items():
    p = os.path.join(HERE, f'changes-{t}.yaml'); raw = io.open(p, encoding='utf-8').read()
    if TAG in raw:
        L = raw.split('\n'); k = next(i for i, l in enumerate(L) if TAG in l)
        while not L[k].startswith('- '): k -= 1
        assert all(TAG in e['why'] for e in yaml.safe_load('\n'.join(L[k:]))), t; raw = '\n'.join(L[:k]) + '\n'
    if not raw.endswith('\n'): raw += '\n'
    io.open(p, 'w', encoding='utf-8').write(raw + yaml.safe_dump([dict(e, why=f"{TAG}: {e['why']}") for e in ent], allow_unicode=True, sort_keys=False, width=10000))
    print(t, 'changes +', len(ent))
