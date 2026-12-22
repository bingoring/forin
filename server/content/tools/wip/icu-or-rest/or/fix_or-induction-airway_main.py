"""메인 세션 보정(2026-12-22) — fix_or-induction-airway.py 뒤에 돌린다. 검토 B를 거치지 않은 새 값 가운데
정답이 둘로 읽히는 오답, 위기에서 역할을 나누는 오답, 장면과 동떨어진 새 decoy, 그럴듯한 다른 지시가 되는 빈칸을 고친다."""
import io, os, yaml
H = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(H, 'or-induction-airway.yaml')
raw = io.open(p, encoding='utf-8').read(); d = yaml.safe_load(raw)
W = 1000
assert yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=W) == raw, '저장 형식이 다름'
S = lambda i, j: d['situations'][i]['sentences'][j]
# 오답: (문장, 칸) → 값
S(15, 4)['distractorsKo'][1] = '두 번째 시도도 실패했어요 — 산소포화도가 떨어지고 있어요.'  # 옛 값은 위기에서 「누가 맡나요」로 역할을 나눔
S(16, 3)['distractorsKo'][0] = '기도로 넘어간 걸 빼내려고 지금 고개를 옆으로 돌리고 있어요.'  # 옛 값은 정답을 품고 「양이 많아요」를 더함
S(18, 4)['distractorsKo'][0] = '잠깐만요, 석시닐콜린을 곧 트레이에 놓아 드릴게요.'  # 옛 값은 「손에 건넨다」가 정답과 같음
# decoy: 검토 B 값으로 되돌림(새 조각에 넣어 다시 읽음)
DECOY = {(7, 4): 'the family', (8, 3): 'with the strap', (16, 3): 'from the left side', (17, 4): 'on the screen', (18, 5): 'stay on the screen',
         # 장면 낱말로 새로 씀
         (5, 4): 'to both nurses', (9, 5): "— I'll label", (10, 4): 'the blade', (12, 3): 'The drape', (15, 4): '— are we draping', (17, 5): 'you labeled',
         (18, 3): 'when the drape', (18, 4): 'on your tray', (20, 3): 'the whole tray', (20, 4): 'at the desk'}
for (i, j), v in DECOY.items(): S(i, j)['decoy'] = v
# 빈칸: 8.3 chart는 밀착 대신 기록을 돕겠다는 말이 됨 → 검토 B 값. 4.2 biopsy는 다른 시술의 약으로 읽힘
S(8, 3)['blank']['options'] = [{'en': x} for x in ('strap', 'tape', 'pad', 'seal')]
o = S(4, 2)['blank']['options']; k = [x['en'] for x in o].index('biopsy'); o[k] = {'en': 'drape'}
# order 18 줄 2: en이 진행형
l = d['situations'][18]['order']['lines'][1]; assert l['en'].startswith("With the seal tight, I'm adding")
l['ko'] = '꽉 밀착한 채 지시하신 대로 턱 밀어 올리기를 더하고 있어요'
io.open(p, 'w', encoding='utf-8').write(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=W))
