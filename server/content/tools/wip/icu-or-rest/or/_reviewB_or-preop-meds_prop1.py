# or-preop-meds B 검토 — 새 값 (S0~S6)
# d0/d1 = 새 distractorsKo, blank = (answer, [options]), decoy, tag, icon, why
# c = {필드: (분류, 사유)}  분류: 안전 / 정답둘 / 기타 · sh = 고친 뒤 오답 두 칸 모양(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실문)
P = {}
ORD = {}

# ---- S0 항응고제 종류 확인 (환자 Harold, routine)
P['0.0'] = dict(blank=('name', ['price', 'supplier', 'name', 'expiry']),
  c={'blank': ('정답둘', "color·size — 환자가 이름을 모르는 장면(tagline)이라 약의 색·크기를 묻는 것도 실제로 하는 질문(넣어 읽으면 이 장면에서 맞음)")})
P['0.3'] = dict(d0='수술실로 들어가시기 전에 정확한 이름을 찾아볼게요.', d1='약병 라벨에도 정확한 이름이 적혀 있어요.',
  blank=('exact', ['exact', 'short', 'partial', 'old']), sh='SF',
  c={'d0': ('정답둘', "정확한 철자가 필요해요 — 약 이름의 철자는 곧 정확한 이름이라 뜻이 거의 같음"),
     'd1': ('안전', "정확한 설명이 필요해요 — 필요한 것(약 이름)을 설명으로 바꿈(확인 대상 바꾸기)"),
     'blank': ('기타', "new·local — 약 이름에 붙지 않는 말이라 읽기만 해도 걸러짐")})
P['0.5'] = dict(d0='약국 답은 시작 전에 알려 드릴게요.', d1='약국은 이름과 용량을 함께 살펴요.',
  blank=('confirm', ['confirm', 'reserve', 'ship', 'bill']), decoy='by phone', sh='NF',
  c={'d0': ('안전', "약국에 들러 볼게요 — 확인을 '들르기'로 바꿈(빠뜨린 확인). 저작자 표는 사실문으로 셌지만 같은 틀"),
     'd1': ('기타', "약국은 이 건물 안에 있답니다 — 장면과 동떨어진 말, 오답에만 있는 ~답니다"),
     'blank': ('안전', "cancel·reorder — 넣어 읽으면 간호사가 약국과 항응고제를 취소·재주문(처방자 몫)"),
     'decoy': ('안전', "`with the doctor` — 조립하면 약국 대신 의사와 확인(확인 대상 바꾸기)")})
ORD['0'] = dict(lines={2: dict(en="Let me copy the name from there onto your medication record.", ko="거기 적힌 이름을 투약 기록에 옮겨 적을게요"),
                       3: dict(en="Once it's on your record, I'll confirm it with the pharmacy before we start.", ko="기록에 옮기면 시작 전에 약국에 확인할게요")},
  why="약 이름을 묻고, 어디에 적혀 있는지 묻고, 거기 적힌 이름을 기록에 옮긴 뒤, 옮긴 것을 시작 전에 약국에 확인해요.",
  c=('기타', "2↔3 교환이 자연스러움(이름을 듣고 'let me write that down' 한 뒤 약병에 적혀 있는지 물어도 됨). 3줄이 2줄의 '거기'를, 4줄이 3줄의 기록을 가리키게"))

# ---- S1 마지막 복용 시각 확인 (환자 Nancy, routine)
P['1.0'] = dict(d0='마지막 복용 시각을 적어 두셨어요?', d1='복용 시각은 수술팀이 봐요.',
  blank=('take', ['refill', 'pick up', 'take', 'buy']), sh='SF',
  c={'d0': ('기타', "마지막 복용은 메모에 남거든요 — 질문 문장에 서술 오답 둘(물음표만 보고 고름), 오답에만 있는 ~거든요, 두 오답 모두 정답보다 김"),
     'd1': ('기타', "복용은 사람마다 간격이 다르답니다 — 장면과 동떨어진 말, ~답니다"),
     'blank': ('정답둘', "receive — 'When did you receive your last dose?'도 마지막 투여를 묻는 맞는 말. lose는 동떨어짐")})
P['1.1'] = dict(d0='그게 오늘 아침이었나요, 아니면 어젯밤이었나요?', d1='아침인지 어제인지에 따라 준비가 달라져요.',
  blank=('yesterday', ['last year', 'yesterday', 'last spring', 'last winter']), sh='SF',
  c={'d0': ('기타', "오늘 아침이든 어제든 모두 남겨 둬요 — 선택 의문문에 서술 오답 둘. 보기 하나(어제→어젯밤)만 바꾼 같은 질문으로"),
     'd1': ('기타', "이건 대기실에서 늘 드리는 질문입니다 — 동떨어진 말, ~니다"),
     'blank': ('정답둘', "Monday — 요일은 ko 없이 못 정함(어제가 월요일일 수 있음). tomorrow는 시제, today는 this morning과 겹쳐 걸러짐. 같은 분야(지난 때)지만 '오늘 아침/어제' 대비에 안 맞는 말로")})
P['1.2'] = dict(d1='적어 둘 시각을 천천히 떠올려 보세요.', blank=('exact', ['rough', 'exact', 'usual', 'planned']), decoy='the pill color', sh='SP',
  c={'d1': ('기타', "정확한 시각을 그려 둘게요 — 시각을 '그리다'는 장면과 동떨어진 동사"),
     'blank': ('기타', "early·late time — 어색한 짝이라 읽기만 해도 걸러짐"),
     'decoy': ('기타', "`the room number` — 병실 번호는 이 장면과 무관하고 decoy의 room이 주제에서 4번")})
P['1.3'] = dict(d0='그러면 약국에서 마지막 복용이 정확히 언제였는지 알 수 있어요.', d1='복용 시각에 따라 수술 시작이 늦어질 수도 있어요.',
  blank=('exactly', ['quickly', 'roughly', 'exactly', 'sooner']), decoy='when your first dose', sh='SF',
  c={'d0': ('정답둘', "정확한 복용 때를 팀도 함께 알아보게 돼요 — 팀'도' 알게 된다는 정답에 하나 더한 말, '복용 때'는 어색"),
     'd1': ('기타', "복용 사실을 확인하는 속도가 한결 빨라져요 — 묻는 까닭과 동떨어진 주장(속도)"),
     'blank': ('기타', "rarely·barely — 넣으면 비문이라 걸러짐"),
     'decoy': ('기타', "`why you're here` — 어느 청크 자리에도 맞지 않음(넣으면 비문)")})
P['1.4'] = dict(d1='확실하지 않으시면 마지막 산책도 함께 떠올려 보세요.', blank=('sure', ['ready', 'hungry', 'busy', 'sure']), sh='SS',
  c={'d1': ('기타', "마지막 식사도 따로 말씀해 주세요 — 오답1(먼저 말씀해 주세요)과 뜻이 거의 같음"),
     'blank': ('정답둘', "visit·walk·call — 기억을 떠올릴 단서로 넣어 읽어도 장면에서 맞는 말. 빈칸을 sure(w-sure)로 옮김")})
ORD['1'] = dict(lines={2: dict(en="If you can't pick one, think about your last meal too.", ko="둘 중 고르기 어려우시면 마지막 식사도 떠올려 보세요", note="단서", icon="bulb"),
                       3: dict(en="Once you remember, let me write down the exact time.", ko="떠오르시면 정확한 시각을 적어 둘게요", note="기록", icon="pencil")},
  why="마지막 복용을 묻고, 오늘 아침인지 어제인지 좁혀 묻고, 고르기 어려우면 식사를 떠올리게 한 뒤, 떠오르면 정확한 시각을 적어요.",
  c=('기타', "3↔4 교환이 자연스러움(식사를 떠올리게 한 뒤 시각을 적는 쪽이 오히려 흔함). 3줄이 2줄의 두 보기를, 4줄이 3줄의 단서를 가리키게"))

# ---- S2 경구 혈당약 중단 확인 (환자 Frank, worried)
P['2.0'] = dict(d0='아침에 드신 당뇨약 이름이 뭔가요?', d1='일부 당뇨약은 굶을 때 위험해요.', decoy='last night', sh='SF',
  c={'d0': ('기타', "당뇨약 종류가 여러 가지랍니다 — 질문에 서술 오답 둘, ~랍니다"),
     'd1': ('기타', "아침 약은 꼭 살펴보는 항목입니다 — 동떨어진 말, ~니다"),
     'decoy': ('기타', "`for lunch` — decoy에 lunch가 주제에서 9번(낱말만 보고 걸러짐)")})
P['2.1'] = dict(d0='중단하셨는지 여쭙기 전에 약봉지를 보여 주시겠어요?', d1='당뇨약을 거르는 건 저혈당을 막기 위해서예요.', decoy='to bring them', sh='PF',
  c={'d0': ('기타', "중단하는 약의 종류는 병원마다 조금씩 달라요 — 질문에 서술 오답 둘"),
     'd1': ('기타', "중단하기로 한 약은 목록으로 정리되어 있었어요 — 서술, 장면 사실과도 무관"),
     'decoy': ('정답둘', "`to hold it` — 'The plan was to hold it today'는 ko(중단하기로 되어 있었는데)에 그대로 맞음")})
P['2.2'] = dict(d1='목록을 쓰신 건 잘하신 거예요.', blank=('skipping', ['skipping', 'sorting', 'counting', 'labeling']), decoy='by asking first', sh='SS',
  c={'d1': ('기타', "약을 챙겨 오신 건 — 오답1(가져오신 건)과 뜻이 같고, 두 오답 모두 정답보다 김"),
     'blank': ('정답둘', "bringing — 수술 전 대기실에서 약을 가져온 것도 잘한 일이라 넣어 읽어도 맞는 말"),
     'decoy': ('정답둘', "`by waiting` — '복용을 미루고 기다린 것'은 거른 것과 같은 뜻이라 ko에 맞음")})
P['2.3'] = dict(d0='수술 당일에 어떤 약을 중단해야 하는지 같이 적어 봐요.', d1='수술 당일 중단할 약은 약마다 기준이 달라요.', sh='SF',
  c={'d0': ('기타', "약마다 규칙이 따로 있답니다 — 제안 문장에 서술 오답 둘, ~답니다"),
     'd1': ('기타', "수술 당일 약 목록은 이미 정리되어 있어요 — 확인을 건너뛰게 하는 말에 가까움(이미 정리됨)")})
P['2.4'] = dict(d0='제대로 중단하신 걸로 표시하고 날짜를 기록해 둘게요.', d1='제가 표시한 시각은 마취팀도 입실할 때 확인해요.',
  blank=('correctly', ['partly', 'poorly', 'correctly', 'wrongly']), decoy='and circle', sh='SF',
  c={'d0': ('기타', "수술팀도 나란히 볼 수 있습니다 — 약속 문장에 서술 오답 둘, ~니다. 기록 항목(시각→날짜)만 바꾼 같은 틀로(판정 ②)"),
     'd1': ('기타', "이 칸은 약 중단 여부를 쓰는 용도의 칸입니다 — ~니다, 어색한 말"),
     'blank': ('기타', "early held — 비문이라 걸러짐"),
     'decoy': ('기타', "`and sign` — 5.0과 같은 decoy, 넣으면 시각을 서명한다는 어색한 말")})
ORD['2'] = dict(lines={2: dict(en="Let's compare what you did with your pill list.", ko="하신 걸 복용약 목록과 비교해 봐요", note="비교")},
  why="아침에 먹었는지 묻고, 중단 계획을 말하며 그랬는지 확인하고, 하신 것을 약 목록과 비교한 뒤, 확인한 것을 기록해요.",
  c=('기타', "2↔3 교환이 자연스러움(어떤 약을 중단하는지 먼저 보고 '그렇게 하셨나요?'를 물어도 됨). 3줄이 2줄의 답('하신 것')을 가리키게"))

# ---- S3 수술일 인슐린 조정 (환자 Gloria, anxious)
P['3.0'] = dict(d0='오늘 아침에 맞으신 인슐린 양을 메모해 두셨어요?', d1='아침 인슐린 양은 몇 단위인지로 말해요.',
  blank=('insulin', ['heparin', 'aspirin', 'insulin', 'steroid']), sh='SF',
  c={'d0': ('기타', "인슐린은 냉장고에 보관하는 약이랍니다 — 질문에 서술 오답 둘, ~랍니다, 동떨어짐"),
     'd1': ('기타', "인슐린은 종류가 여러 가지인 약이에요 — 동떨어진 말"),
     'blank': ('기타', "How long/often/soon — 'How long insulin did you take'처럼 셋 다 비문이라 걸러짐. 빈칸을 insulin(w-insulin)으로")})
P['3.1'] = dict(d0='평소 용량인지 줄인 용량인지 펜에 기록돼 있나요?', d1='줄인 용량은 처방한 선생님이 미리 정해 드려요.',
  blank=('smaller', ['later', 'smaller', 'cheaper', 'newer']), sh='SF',
  c={'d0': ('기타', "오늘 아침 인슐린 용량은 평소와 다를 때가 많아요 — 선택 의문문에 서술 오답 둘"),
     'd1': ('기타', "맞으신 양은 정확하게 꼭 알려 주셔야 한답니다 — ~답니다, 3.3 정답(정확히 몇 단위인지 말씀해 주세요)과 겹침"),
     'blank': ('기타', "earlier — 'a earlier one' 관사로 걸러짐. second — 'or a second one'(한 번 더 맞았는지)도 장면에서 묻는 말이라 정답 둘에 가까움")})
P['3.2'] = dict(d0='그걸 의사 선생님이 주신 안내문에서 찾아봐요.', d1='수술 날 인슐린 양은 사람마다 다르게 정해져요.', decoy='you to eat', sh='SF',
  c={'d0': ('기타', "그 지시는 의사 선생님이 미리 정해 두셨어요 — 제안 문장에 서술 오답 둘"),
     'd1': ('기타', "지시와 비교하는 건 흔한 절차랍니다 — ~랍니다"),
     'decoy': ('기타', "`with the nurse` — 'with what' 자리에 넣으면 비문, 어느 청크 자리에도 맞지 않음")})
P['3.4'] = dict(d0='그건 의사 선생님이 지시하신 줄인 용량보다 많아요.', decoy='the brand name', sh='SF',
  c={'d0': ('기타', "맞는지 비교한 결과를 지금 바로 알려 드릴게요 — 결과를 말할 자리에 '알려 드릴게요'로 미룸. 정답이 안심 쪽이라 덜 안심되는 쪽(줄인 용량보다 많음)으로 같은 틀(판정 ①)"),
     'decoy': ('기타', "`your own plan` — 어느 청크 자리에 넣어도 비문")})
ORD['3'] = dict(lines={2: dict(en="Whichever it was, please tell me exactly how many units.", ko="어느 쪽이든 정확히 몇 단위였는지 말씀해 주세요")},
  why="얼마나 맞았는지 묻고, 평소 양인지 줄인 양인지 좁힌 뒤, 어느 쪽이든 정확한 단위를 묻고, 의사 지시와 비교해요.",
  c=('기타', "2↔3 교환이 자연스러움('그게 몇 단위였는지'를 먼저 묻고 평소 양인지 물어도 됨). 3줄이 2줄의 두 보기('어느 쪽이든')를 가리키게"))

# ---- S4 항혈소판제 복용 확인 (환자 Walter, worried)
P['4.0'] = dict(d0='복용약 목록에 아스피린이나 다른 항혈소판제가 있나요?', d1='아스피린은 처방 없이 사서 드시는 분도 많아요.', decoy='sleeping pill', sh='SF',
  c={'d0': ('기타', "처방전 없이 사는 약도 이 질문에 들어가요 — 질문에 서술 오답 둘. 같은 항목을 목록으로 묻는 질문으로"),
     'd1': ('기타', "아스피린은 동네 약국에서도 쉽게 사요 — 장면과 동떨어진 말"),
     'decoy': ('기타', "`or any tea` — 'or any other' 자리에 넣으면 'or any tea blood-thinning pill' 비문, 어느 자리에도 안 맞음")})
P['4.1'] = dict(d0='그 베이비 아스피린은 심장내과에서 처방받으셨나요?', d1='베이비 아스피린은 보통 하루에 한 알 드세요.', decoy='for your joints', sh='SF',
  c={'d0': ('안전', "무릎을 위한 … 아스피린인가요 — 용도(심장)를 확인하는 질문에서 용도를 바꿈. 심장 때문에 먹는 약인지(끊으면 심장 위험) 확인이 빠짐"),
     'd1': ('안전', "두통을 위한 … 아스피린인가요 — 같은 이유"),
     'decoy': ('기타', "`for your lunch` — lunch 몰림(9번)")})
P['4.2'] = dict(d0='마지막 복용일을 가족분도 아세요?', d1='아스피린도 출혈을 늘려요.', decoy='the first dose', sh='SF',
  c={'d0': ('기타', "마지막 복용 때는 중요한 정보랍니다 — 질문에 서술 오답 둘, ~랍니다"),
     'd1': ('기타', "복용 여부는 메모에도 남아요 — 동떨어진 말"),
     'decoy': ('기타', "`this month` — 어느 청크 자리에도 맞지 않음('When was this month you took it')")})
P['4.3'] = dict(d0='어떤 분들은 열이 아니라 심장 때문에 이걸 드세요.', blank=('heart', ['heart', 'skin', 'teeth', 'lungs']), sh='SF',
  c={'d0': ('기타', "아스피린은 열을 내릴 때에도 쓰는 약품이에요 — 같은 틀로 쓸 수 있는데 사실문, '약품' 되풀이. 대비하는 쪽(통증→열)만 바꾼 같은 틀로"),
     'blank': ('정답둘', "fever·cough·rash — 'not for X'는 무엇을 넣어도 참이 되고 fever는 아스피린의 흔한 용도라 정답 둘. 빈칸을 heart(w-heart)로")})
P['4.4'] = dict(d0='아스피린을 마지막으로 드신 시각을 약봉투에 적어 둘게요.', d1='아스피린 효과는 약을 끊어도 일주일쯤 남아요.', decoy='your vitamins', sh='SF',
  c={'d0': ('기타', "적은 내용은 담당 팀과 나눠서 보게 돼요 — 약속 문장에 서술 오답 둘. 기록 위치만 바꾼 같은 틀로(판정 ②)"),
     'd1': ('기타', "적은 내용은 입원 서류에도 그대로 들어가요 — 동떨어진 말"),
     'decoy': ('기타', "`for your chart` — 'your aspirin' 자리에 넣으면 'you last took for your chart' 비문")})

# ---- S5 입실 전 혈당 측정 (환자 Ruth, neutral)
P['5.0'] = dict(d0='재기 전에 손가락을 소독솜으로 닦을게요.', d1='손끝 혈당 결과는 몇 초 만에 나와요.',
  blank=('blood sugar', ['cholesterol', 'vitamin D', 'blood sugar', 'bone density']), decoy='your sugar log', sh='PF',
  c={'d0': ('기타', "혈당 기계는 아주 작은 편이에요 — 약속 문장에 서술 오답 둘, 동떨어진 말"),
     'd1': ('기타', "결과는 몇 초 만에 바로 나온답니다 — ~답니다"),
     'blank': ('정답둘', "blood pressure·temperature·pulse — 입실 전에 실제로 재는 활력징후라 넣어 읽어도 장면에서 맞음"),
     'decoy': ('기타', "`and sign` — 어느 청크 자리에도 맞지 않고 2.4와 같은 decoy")})
P['5.1'] = dict(blank=('poke', ['burn', 'tickle', 'chill', 'poke']),
  c={'blank': ('정답둘', "squeeze — 손가락 채혈은 실제로 손가락을 짜서 피를 모으므로 'a quick little squeeze'도 맞는 말")})
P['5.2'] = dict(d0='수치가 조금 높아 보이네요 — 뭔지 말씀드릴게요.', d1='혈당 수치는 기계 작은 화면에 금방 떠요.',
  blank=('tell', ['ask', 'teach', 'remind', 'tell']), decoy='looks high', sh='SF',
  c={'d0': ('기타', "숫자는 기계 화면에 곧바로 나타나요 — 같은 틀로 쓸 수 있는데 사실문. 정답이 안심 쪽이라 덜 안심되는 쪽으로(판정 ①)"),
     'd1': ('기타', "측정한 숫자는 화면에 크게 표시되어요 — '표시되어요' 어색"),
     'blank': ('기타', "guess·change·hide — 'let me guess you what it is'처럼 셋 다 비문이라 걸러짐(hide는 결과를 숨긴다는 말)"),
     'decoy': ('기타', "`on the screen` — 'looks good' 자리에 넣으면 술어 없는 조각, 어느 자리에도 잘 맞지 않음")})
P['5.3'] = dict(d0='손가락 채혈에는 피 한 방울로 충분해요.', d1='채혈한 자리는 솜으로 잠깐 눌러 드려요.', decoy='a quick blood draw', sh='FN',
  c={'d0': ('기타', "채혈은 한 방울만 있으면 충분하답니다 — ~답니다"),
     'd1': ('기타', "손가락 끝에서 아주 적은 양만 쓰거든요 — ~거든요, 오답1과 같은 내용"),
     'decoy': ('기타', "`in the room` — 어느 청크 자리에도 맞지 않음, 주제에서 3번")})
P['5.4'] = dict(d0='오늘 혈당 수치는 정상 범위보다 조금 높아요.', d1='혈당은 금식하는 동안에도 오르내려요.', decoy='at home', sh='SF',
  c={'d0': ('기타', "오늘 혈당은 하루 중에도 오르내려요 — 같은 틀로 쓸 수 있는데 사실문. 정답이 안심 쪽이라 덜 안심되는 쪽으로(판정 ①)"),
     'd1': ('기타', "정상 범위는 사람마다 조금씩 다르죠 — ~죠"),
     'decoy': ('기타', "`for lunch` — lunch 몰림")})

# ---- S6 와파린 중단 브릿징 (환자 Donald, anxious)
P['6.0'] = dict(d0='와파린 마지막 복용, 달력에 표시하셨어요?', d1='와파린은 피가 굳는 걸 늦춰요.', decoy='vitamin dose', sh='SF',
  c={'d0': ('기타', "와파린은 정기적으로 살피며 쓰는 약입니다 — 질문에 서술 오답 둘, ~니다"),
     'd1': ('기타', "와파린 복용 때는 큰 정보예요 — 어색한 말"),
     'decoy': ('기타', "`your last meal` — 어느 청크 자리에 넣어도 'your last your last meal'처럼 비문")})
P['6.1'] = dict(d0='계획대로 놓으신 헤파린 주사 날짜를 말씀해 주실래요?', d1='헤파린은 와파린을 끊은 사이 혈전을 막아요.', sh='SF',
  c={'d0': ('기타', "헤파린은 배에 놓는 주사 약으로 맞아요 — 질문에 서술 오답 둘, 어색한 말"),
     'd1': ('기타', "주사 일정을 사전에 확인하곤 한답니다 — ~답니다")})
P['6.2'] = dict(d0='주사 시각, 휴대폰에 있나요?', d1='주사 시각은 차트에 남겨요.', decoy='flu shot', sh='SF',
  c={'d0': ('기타', "주사 때도 메모로 남겨요 — 질문에 서술 오답 둘"),
     'd1': ('기타', "마지막 주사 때는 중요하답니다 — ~답니다"),
     'decoy': ('기타', "`from home` — 'injection' 자리에 넣으면 'your last from home' 비문")})
P['6.3'] = dict(decoy='when you refilled',
  c={'decoy': ('기타', "`how much` — 어느 청크 자리에 넣어도 비문('Tell me exactly how much the warfarin')")})
P['6.4'] = dict(d0='마지막 주사 시각을 대조할 지시서를 꺼낼게요.', d1='헤파린은 와파린보다 효과가 빨리 사라져요.', sh='PF',
  c={'d0': ('기타', "담당 팀이 함께 훑어봐요 — 약속 문장에 서술 오답 둘. 정답 동사(대조)를 남긴 바로 앞 단계로"),
     'd1': ('기타', "지시서는 보관함에서 꺼내서 같이 열람해요 — 어색하고 장면과 동떨어진 말")})

# ---- 마무리 대조에서 고친 것(판정 일관성): 아래 값이 위 값을 덮어씀
ORD['0']['lines'][2] = dict(en="If you have it, let me copy the name onto your medication record.", ko="가지고 계시면 이름을 투약 기록에 옮겨 적을게요")
ORD['0']['why'] = "약 이름을 묻고, 어디에 적혀 있는지 묻고, 가지고 계시면 그 이름을 기록에 옮긴 뒤, 옮긴 것을 시작 전에 약국에 확인해요."
ORD['0']['c'] = ('기타', "2↔3 교환이 자연스러움(이름을 듣고 'let me write that down' 한 뒤 약병에 적혀 있는지 물어도 됨). 3줄이 2줄의 약병·목록을(가지고 있으면 — 답을 '예'로 전제하지 않게), 4줄이 3줄의 기록을 가리키게")
P['2.0']['d0'] = '아침 당뇨약, 약통에 남아 있나요?'
P['3.0']['blank'] = ('take', ['store', 'waste', 'take', 'order'])
P['3.0']['c']['blank'] = ('기타', "How long/often/soon — 'How long insulin did you take'처럼 셋 다 비문이라 걸러짐. 빈칸을 take로(다른 약 이름 보기는 같은 대기실에서 실제로 묻는 말이라 피함)")
P['3.2']['blank'] = ('compare', ['mail', 'share', 'staple', 'compare'])
P['3.2']['c']['blank'] = ('기타', "count·copy·combine — 정답 compare와 첫 소리(co-)만 닮은 보기 넷이라 소리로 걸러짐")
P['4.1']['d1'] = '베이비 아스피린은 일반 아스피린보다 양이 적어요.'
P['4.2']['decoy'] = 'the first time'
P['6.1']['d0'] = '계획대로 헤파린 주사를 놓으셨는지 기록이 있으세요?'
P['6.3']['blank'] = ('stopped', ['stopped', 'started', 'refilled', 'bought'])
P['6.3']['c']['blank'] = ('기타', "stored·shared — stopped·started와 첫 소리(st-·s-)만 닮은 보기")
P['2.0']['blank'] = ('take', ['take', 'drop', 'sort', 'refill'])
P['2.0']['c']['blank'] = ('정답둘', "heart·allergy·thyroid — 수술 당일 아침 다른 약(특히 심장약)을 먹었는지도 대기실에서 실제로 묻는 말이라 넣어 읽어도 맞음(5.0·3.0과 같은 판정). 빈칸을 take로")
