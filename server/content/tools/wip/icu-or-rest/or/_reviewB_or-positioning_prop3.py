# 검토 B 새 값 — 상황 10~14
PB = "관형절+「부터」 앞 단계 꼴(오답에만 몰린 모양)"
MIS = "어느 청크 자리에 넣어도 문장이 안 됨"
P = {
'10.0': {
  'd0': '인력이 모이면 옮길 순서를 정할게요.',
  'c': {'d0': ('기타', f"「인력을 확보할 연락처부터 찾을게요」 — {PB}. 인력을 모은 뒤의 일(뒤 단계)을 같은 약속 꼴로")},
  'shape': 'NF'},
'10.2': {
  'd0': '체중을 분산했으면 압력점 패딩을 보세요.',
  'c': {'d0': ('기타', f"「체중 분산할 침대부터 보세요」 — {PB}. 분산한 뒤의 확인(뒤 단계)을 같은 요청 꼴로")},
  'shape': 'NF'},
'10.3': {
  'd0': '체구가 크시니 자세 잡기 전에 인력과 침대를 확보할게요.',
  'c': {'d0': ('기타', f"「인력과 장비를 확보할 계획부터 세울게요」 — {PB}이고 길이 30(정답 27). 같은 틀에서 장비(the right supports)만 침대로 바꿈")},
  'shape': 'SF'},
'10.4': {
  'd0': '체중을 고르게 분산하려면 젤 패드를 쓸게요.',
  'c': {'d0': ('기타', f"「체중을 고르게 분산할 침대부터 확인할게요」 — {PB}. 같은 약속 틀에서 쓰는 물건(the bariatric bed)만 젤 패드로 바꿈")},
  'shape': 'SF'},
'10.5': {
  'd0': '이 정도 체구는 돌리기 전에 인력을 두 배로 늘리세요.',
  'blank': ('enough', ['enough', 'local', 'night', 'junior']),
  'decoy': 'a bed this size',
  'c': {'d0': ('기타', f"「인력을 확인할 책임자부터 정하세요」 — {PB}. 같은 요청 틀에서 더 엄격한 범위(두 배)로 — enough와 들어서 구별됨"),
        'blank': ('정답둘', "extra·spare — 'Make sure we have extra staff before we turn a patient this size'는 10.0과 같은 말로 장면에서 맞음. 장면에서 틀린 인력(local·night·junior)으로"),
        'decoy': ('기타', f"'for a short case' — {MIS}(…before we turn for a short case). 마지막 자리와 같은 모양으로")},
  'shape': 'WF'},
'11.1': {
  'd0': 'IV 라인이랑 유치도뇨관이 꼬이지 않게 살펴보세요.',
  'c': {'d0': ('기타', f"「살펴볼 동료부터 불러 주세요」 — {PB}이고 정답(살펴보세요)과 어미도 다름. 같은 요청 틀에서 목적(pulls)만 꼬임으로")},
  'shape': 'SF'},
'11.2': {
  'decoy': 'gets cold',
  'c': {'decoy': ('기타', f"'if any lamp gets hot' — {MIS}(Call out if any line if any lamp gets hot). 마지막 자리와 같은 모양으로")},
  'shape': 'SF'},
'11.3': {
  'blank': ('turn', ['feed', 'bathe', 'dress', 'turn']),
  'c': {'blank': ('안전', "chest tube·drain tube·suction tube — 넣어 읽으면 'who's got the chest tube and who's got the IV lines?'로 돌리는 순간 기관튜브 담당이 빠지고 장면에서도 그럴듯한 질문(4.1·4.4와 같은 갈래). 빈칸을 turn으로 옮김. decoy 'and who's got the bed'는 어느 자리에도 맞지 않지만, 관·라인 자리(2·4번)에 맞는 조각은 모두 담당 하나를 빼므로 그대로 둠")},
  'shape': 'PF'},
'11.0': {
  'blank': ('turn', ['visit', 'rounds', 'turn', 'handoff']),
  'c': {'blank': ('안전', "pump·bed rail·IV pole — 넣어 읽으면 'Who's securing the IV pole during the turn?'으로 돌리는 순간 기도 담당이 빠지고 장면에서도 그럴듯한 질문(4.1과 같은 갈래). 빈칸을 turn으로 옮김")},
  'shape': 'SF'},
'11.4': {
  'd0': '옮기기 전에 기도는 누가 볼지 물을게요.',
  'blank': ('move', ['bathe', 'feed', 'dress', 'move']),
  'c': {'d0': ('기타', f"「기도를 볼 분부터 찾을게요」 — {PB}. 같은 약속 틀에서 정하는 길(decide)만 묻기로"),
        'blank': ('안전', "circuit·bed·cuff — 넣어 읽으면 'Let's decide who watches the cuff before we move him'으로 기도 담당이 빠짐(4.4와 같은 갈래). 빈칸을 move로 옮김")},
  'shape': 'SF'},
'12.0': {
  'd0': '튀어나온 곳을 패딩하고 나서 적을게요.',
  'c': {'d0': ('기타', f"「패딩할 패드부터 꺼낼게요」 — {PB}. 패딩한 뒤의 일(기록, 뒤 단계)을 같은 약속 꼴로")},
  'shape': 'NF'},
'12.1': {
  'd0': '팔꿈치, 발꿈치, 엉치뼈를 봤으면 기록하세요.',
  'blank': ('sacrum', ['navel', 'knuckle', 'sacrum', 'wrist']),
  'c': {'d0': ('기타', f"「엉치뼈를 볼 곳부터 정하세요」 — {PB}. 본 뒤의 일(기록, 뒤 단계)을 같은 요청 꼴로"),
        'blank': ('정답둘', "scalp — 앙와위 압력점에는 뒤통수(occiput)가 들어가 'Check the elbows, heels, and the scalp'도 장면에서 맞는 말. 앙와위 압력점이 아닌 배꼽(navel)으로")},
  'shape': 'NF'},
'12.2': {
  'd0': '패딩이 제자리면 수술포를 덮으세요.',
  'c': {'d0': ('기타', "문형 단서 — 정답은 요청인데 오답 둘 다 사실문(오답 둘 다 사실문 11문장 가운데 하나). 확인한 뒤의 일(수술포, 뒤 단계)을 같은 요청 꼴로")},
  'shape': 'NF'},
'12.4': {
  'd0': '엉치뼈 패딩이 밀렸으면 제자리로 옮길게요.',
  'blank': ('shifted', ['shifted', 'warmed', 'dried', 'faded']),
  'c': {'d0': ('기타', f"「확인할 때 쓸 손전등부터 켤게요」 — {PB}. 확인한 뒤의 일(뒤 단계)을 같은 약속 꼴로"),
        'blank': ('정답둘', "bunched·soaked — 패딩이 뭉치거나 소독액에 젖지 않았는지도 실제로 보는 것이라 넣어 읽어도 장면에서 맞는 말. 패딩 점검과 상관없는 변화(warmed·dried·faded)로")},
  'shape': 'NF'},
'12.5': {
  'd0': '압력점 패딩이 얇아지면 새 패드로 바꿀게요.',
  'c': {'d0': ('안전', "「모든 압력점을 패딩할 패드가 남았는지 확인할게요」 — 압력점이 패딩돼 있는지 대신 남은 패드를 확인하는 말(확인 대상 바꾸기·빠뜨린 확인). 확인한 뒤의 일(뒤 단계)을 같은 약속 꼴로")},
  'shape': 'NF'},
'13.0': {
  'd0': '관절이 중립 범위면 받침을 고정하세요.',
  'decoy': 'fixed angle',
  'c': {'d0': ('기타', f"「유지할 받침부터 확인하세요」 — {PB}. 범위를 본 뒤의 일(뒤 단계)을 같은 요청 꼴로"),
        'decoy': ('기타', f"'at a fixed angle' — {MIS}(Keep the joints in a natural, at a fixed angle). 2번 자리와 같은 모양으로")},
  'shape': 'NF'},
'13.1': {
  'd0': '목과 어깨가 과하게 꺾이면 안 돼요.',
  'c': {'d0': ('기타', f"「늘어나지 않을 받침부터 보세요」 — {PB}이고 정답(안 돼요)과 문형도 다름. 같은 금지 틀에서 방향(over-extended)만 꺾임으로 — 과하게 굽히는 것도 피할 일이라 해가 없고, en에서 extended가 들림")},
  'shape': 'SF'},
'13.2': {
  'd0': '사지를 지지한 다음에 맥박을 봐 주세요.',
  'decoy': 'beep',
  'c': {'d0': ('기타', f"「사지를 지지할 패드부터 가져와 주세요」 — {PB}. 지지한 뒤의 확인(뒤 단계)을 같은 요청 꼴로"),
        'decoy': ('기타', f"'so it doesn't leak' — {MIS}(Support the limb so it doesn't so it doesn't leak). 3번 자리와 같은 모양의, 뜻이 서지 않는 동사로 — 'drag'는 hang과 뜻이 가까워 정답 둘이 됨")},
  'shape': 'NF'},
'13.3': {
  'd0': '이 자세에서 어깨와 목이 과신전됐으면 받침을 다시 댈게요.',
  'c': {'d0': ('기타', f"「확인할 곳부터 둘러볼게요」 — {PB}. 확인한 뒤의 일(뒤 단계)을 같은 약속 꼴로")},
  'shape': 'NF'},
'13.4': {
  'd0': '수술 내내 모든 관절을 30분마다 살펴볼게요.',
  'c': {'d0': ('기타', f"「살필 간격부터 정할게요」 — {PB}. 같은 약속 틀에서 하는 일(keep in a neutral range)만 주기적으로 살피기로")},
  'shape': 'SF'},
'14.0': {
  'd0': '시간이 좀 지났으니 압력점을 보려고 손전등을 켤게요.',
  'c': {'d0': ('기타', f"「평가할 기록부터 펼칠게요」 — {PB}. 앞 단계는 남기되 표지를 「~려고」로")},
  'shape': 'PF'},
'14.2': {
  'd0': '자세 확인 내용을 구두로 전할게요.',
  'decoy': 'the supply',
  'c': {'d0': ('기타', "「적을 서식을 열게요」 — 관형절 앞 단계 꼴. 같은 약속 틀에서 남기는 길(document)만 구두 전달로"),
        'decoy': ('기타', f"'the supply check' — {MIS}(I'll document the position the supply check). 2번 자리와 같은 모양으로")},
  'shape': 'SF'},
'14.4': {
  'd0': '패딩이 있던 자리에 발적이 보이면 기록할게요.',
  'blank': ('padding', ['suction', 'monitor', 'padding', 'light']),
  'decoy': 'where the light',
  'c': {'d0': ('기타', f"「확인할 거울부터 켤게요」 — {PB}. 확인한 뒤의 일(기록, 뒤 단계)을 같은 약속 꼴로"),
        'blank': ('정답둘', "tape·gauze — 테이프·거즈 자리 발적도 실제로 보는 것이라 넣어 읽어도 장면에서 맞는 말. 피부에 닿지 않는 장비로"),
        'decoy': ('기타', f"'where the tape was' — {MIS}(…where the padding where the tape was). 2번 자리에 넣어 해가 없는 조각으로 — 'where the strap'처럼 피부에 닿는 물건은 빈칸 tape·gauze와 같은 이유로 장면에서 맞는 말이 됨")},
  'shape': 'NF'},
'14.5': {
  'd0': '무엇을 바로잡았고 언제 확인했는지 기록할게요.',
  'c': {'d0': ('기타', f"「적을 서식부터 열게요」 — {PB}. 같은 약속 틀에서 기록 항목(who checked)만 시각으로")},
  'shape': 'SF'},
}
ORD = {
'10': {'lines': {1: {'en': "So let's use the bariatric bed to spread his weight evenly.",
                     'ko': '그러니 체중을 고르게 분산하도록 고체중용 침대를 쓸게요', 'note': '침대', 'icon': 'shield'},
                 2: {'en': "For that bed, we'll need bariatric-rated supports and straps.",
                     'ko': '그 침대에는 고체중 환자용 지지대와 끈이 필요해요', 'note': '장비', 'icon': 'gear'},
                 3: {'en': "Once that's all in place, let's confirm we have enough staff to turn him."}},
       'why': '체구를 이유로 인력을 먼저 모으고, 그래서 고체중용 침대를 정하고, 그 침대에 맞는 지지대와 끈을 말한 뒤, 모두 갖춰지면 인력이 충분한지 확인해요.',
       'c': ('기타', "2↔3 교환('Let's use the bariatric bed…' → 'We'll need … supports and straps for that.')이 자연스러움 — for that이 침대에도 붙음. 또 4줄이 16단어(15단어 상한 넘음). 침대를 2줄 'So …'로 1줄에 묶고, 지지대를 3줄 'For that bed'로 2줄에 묶고, 4줄을 14단어로")},
'12': {'lines': {2: {'en': "After you check those three, make sure the padding stays in place.",
                     'ko': '그 세 곳을 본 뒤에는 패딩이 제자리에 유지되는지 확인하세요'}},
       'why': '수술포 전에 패딩할 곳을 말하고, 세 부위에 패딩이 있는지 보고, 그 세 곳의 패딩이 유지되는지 확인한 뒤, 확인했다고 기록해요.',
       'c': ('기타', "2↔3 교환('Make sure it stays in place.' → 'Check that the elbows, heels, and sacrum all have it.')이 자연스러움 — it이 1줄의 패딩에도 붙음. 3줄이 2줄의 세 부위를 가리키게")},
'13': {'lines': {1: {'en': "That goes for his neck and shoulder too — don't over-extend them.",
                     'ko': '목과 어깨도 마찬가지예요 — 과하게 젖히지 마세요'}},
       'why': '먼저 관절 범위의 원칙을 말하고, 목과 어깨에도 같은 원칙을 짚고, 사지를 받친 뒤, 수술 내내 그 범위를 지키겠다고 약속해요.',
       'c': ('기타', "1↔2 교환(목·어깨 확인 → 관절 범위 원칙)이 자연스러움 — 둘 다 독립된 지시라 순서가 갈리지 않음. 2줄이 1줄의 원칙을 가리키게(That goes for)")},
}
