# or-preop-meds B 검토 — 새 값 (S7~S13)
P = {}
ORD = {}

# ---- S7 DOAC 중단 시점 (환자 Sandra, worried)
P['7.0'] = dict(d1='어떤 항응고제를 드시고, 마지막 복용은 메모해 두셨나요?', decoy='did you buy', sh='FS',
  c={'d1': ('기타', "마지막으로 복용한 때는 서류에 남겨 둡니다 — 질문에 서술 오답 둘, ~니다. 둘째 항목을 메모라는 다른 길로 묻는 질문으로"),
     'decoy': ('기타', "`you took` — 'do you take' 자리에 넣으면 'Which blood thinner you took' 비문")})
P['7.1'] = dict(d0='신장 기능은 혈액 검사로 확인해요.', d1='약을 끊는 날은 처방한 분이 정해요.',
  blank=('timing', ['route', 'packaging', 'color', 'timing']), decoy=', the price',
  c={'d0': ('기타', "신장 상태는 피를 뽑아 알아봐요 — '피를 뽑아 알아봐요'는 어색, 오답2와 함께 다듬음"),
     'd1': ('기타', "성분이 빠지는 속도는 제각각이랍니다 — ~랍니다, 7.4 정답(신장 기능에 따라 약이 남는 시간이 달라져요)과 겹침"),
     'blank': ('정답둘', "brand — 신장 기능에 따라 DOAC 종류(약)마다 끊는 시점이 달라 'the brand matters'도 참. price·flavor는 동떨어짐"),
     'decoy': ('정답둘', "`too much` — 'the timing matters too much'는 ko(아주 중요해요)와 거의 같은 뜻")})
P['7.2'] = dict(d0='확인하기 전에 메모부터 할게요.', d1='마취팀이 끊은 시점을 봐요.',
  blank=('confirm', ['schedule', 'confirm', 'print', 'rush']), decoy='by email', sh='PF',
  c={'d0': ('기타', "마취팀은 곁을 지켜 줘요 — 약속 문장에 서술 오답 둘, 장면과 동떨어진 말. 정답 동사(확인)를 남긴 앞 단계로"),
     'd1': ('기타', "마취팀은 미리 얼굴을 보러 와요 — 장면과 동떨어진 말"),
     'blank': ('기타', "argue·bargain·dispute — 다투는 말 셋이라 장면과 동떨어져 걸러짐"),
     'decoy': ('안전', "`with the pharmacy` — 조립하면 마취팀 대신 약국과 확인(확인 대상 바꾸기), 11.2와 같은 decoy")})
P['7.3'] = dict(blank=('type', ['type', 'batch', 'shape', 'size']),
  c={'blank': ('기타', "flavor·weight — 항응고제 종류를 묻는 자리에 동떨어진 말")})
P['7.4'] = dict(d1='신장 기능에 따라 약물이 듣기 시작하는 시간이 달라져요.', sh='FS',
  c={'d1': ('기타', "신장 기능은 혈액 채취 결과로 가늠하곤 합니다 — ~니다. 남는 시간을 듣기 시작하는 시간으로만 바꾼 같은 틀로")})
ORD['7'] = dict(lines={3: dict(en="Since it can stay longer, let me confirm the timing with the anesthesia team.", ko="약이 더 오래 남을 수 있으니 마취팀과 시점을 확인할게요")},
  why="종류와 마지막 복용을 묻고, 신장 때문에 시점이 중요하다고 하고, 신장이 약이 남는 시간을 바꾼다고 설명한 뒤, 그래서 마취팀과 시점을 확인해요.",
  c=('기타', "3↔4 교환이 자연스러움('마취팀과 확인할게요. 신장 기능이 약이 남는 시간을 바꾸거든요'). 4줄이 3줄의 '더 오래 남음'을 가리키게"))

# ---- S8 메트포르민 조영 병용 (환자 Raymond, worried)
P['8.0'] = dict(d0='메트포르민은 어느 식사 때 드셨어요?', d1='메트포르민은 혈당을 낮추는 약이에요.', decoy='your fish oil', sh='SF',
  c={'d0': ('기타', "메트포르민은 당뇨를 관리할 때 먹는 알약이에요 — 질문에 서술 오답 둘, 두 오답 모두 정답보다 김. 마지막 복용을 식사로 짚어 묻는 질문으로"),
     'd1': ('기타', "마지막으로 먹은 시점은 차트에 남겨 둡니다 — ~니다"),
     'decoy': ('기타', "`your lunch` — lunch 몰림(9번)")})
P['8.1'] = dict(decoy='of the MRI',
  c={'decoy': ('기타', "`of the lunch` — lunch 몰림, 'the time of the lunch' 어색")})
P['8.2'] = dict(d0='팀에 알리기 전에 내용을 정리할게요.', d1='조영제는 신장으로 빠져요.', decoy='start the dye', sh='PF',
  c={'d0': ('기타', "팀은 약 목록을 나란히 훑어봐요 — 약속 문장에 서술 오답 둘. 정답 동사(알리다)를 남긴 앞 단계로"),
     'd1': ('기타', "전한 사항은 차트로 남죠 — ~죠"),
     'decoy': ('안전', "`after lunch` — 보고를 점심 뒤로 미루는 시각 조각(조영 전에 알릴 일), lunch 몰림")})
P['8.3'] = dict(d0='메트포르민은 당뇨가 있는 분들이 흔히 처방받는 약이에요.',
  c={'d0': ('기타', "…처방받는 약품이죠 — ~죠, '약품' 되풀이")})
P['8.4'] = dict(d0='팀이 일정을 안전하게 조정할 수 있도록 이걸 보고할게요.', blank=('adjust', ['print', 'copy', 'file', 'adjust']), decoy='the bed height safely', sh='SN',
  c={'d0': ('기타', "보고한 내용은 팀 전체가 확인해서 다듬어져요 — 같은 틀로 쓸 수 있는데 사실문. 보고 목적의 대상(계획→일정)만 바꾼 같은 틀로"),
     'blank': ('정답둘', "rewrite — 'so the team can rewrite the plan'은 계획을 고친다는 뜻이라 adjust와 거의 같음"),
     'decoy': ('기타', "`so they can print` — 어느 청크 자리에 넣어도 비문")})
ORD['8'] = dict(lines={3: dict(en="Given that risk, I'm reporting this so the team can adjust the plan.", ko="그런 위험이 있으니 팀이 계획을 조정할 수 있게 보고할게요")},
  why="마지막 복용을 묻고, 조영제 때 중단할 수 있다고 알리고, 신장 부담이라는 이유를 설명한 뒤, 그 위험 때문에 팀에 보고해요.",
  c=('기타', "3↔4 교환이 자연스러움('팀에 보고할게요. 같이 쓰면 신장에 부담이 될 수 있어서예요'). 4줄이 3줄의 위험을 가리키게"))

# ---- S9 인슐린 펌프 착용 (환자 Emily, anxious)
P['9.0'] = dict(blank=('pump', ['pump', 'pen', 'wire', 'bag']), decoy='your sensor',
  c={'blank': ('정답둘', "tube — 펌프 주입관이 어디 꽂혔는지 보여 달라는 말도 이 장면에서 맞음"),
     'decoy': ('기타', "`on your arm` — 어느 청크 자리에 넣어도 비문('show me on your arm your pump is placed')")})
P['9.1'] = dict(d0='현재 기저 주입률을 펌프 화면에서 같이 볼까요?', d1='기저 주입률은 종일 조금씩 들어가요.', sh='SF',
  c={'d0': ('기타', "기저 주입률은 하루 종일 조금씩 들어가는 양이죠 — 질문에 서술 오답 둘, ~죠. 같은 항목을 화면으로 보자는 질문으로"),
     'd1': ('기타', "펌프 설정은 화면을 열면 곧 확인돼요 — '열면 곧 확인돼요' 어색, 오답1 내용을 다듬어 옮김")})
P['9.2'] = dict(d1='펌프를 끄면 다른 방법으로 인슐린을 이어서 드려요.', decoy='or pause it',
  c={'d1': ('기타', "…따로 정리해 둡니다 — ~니다, 장면과 동떨어진 말"),
     'decoy': ('기타', "`the nurse` — 어느 청크 자리에도 맞지 않고 '간호사가 정한다'는 쪽(팀·처방자 몫)을 떠올리게 함")})
P['9.3'] = dict(d0='확인할 펌프 부위가 보이게 옷을 걷을게요.', d1='펌프 바늘 자리는 보통 이삼일마다 바꿔 꽂아요.',
  blank=('secure', ['labeled', 'secure', 'warm', 'charged']), decoy='the pump screen', sh='PF',
  c={'d0': ('안전', "…깨끗한지 볼게요 — 확인할 것(고정)을 청결로 바꿈(확인 대상 바꾸기)"),
     'd1': ('안전', "…날짜가 맞는지 볼게요 — 같은 이유(고정 확인이 빠짐)"),
     'blank': ('정답둘', "clean — 'make sure it's clean'도 부위 점검에서 실제로 확인하는 말. wet은 넣어 읽으면 부위를 적시라는 말이 됨"),
     'decoy': ('기타', "`and clean it` — 어느 청크 자리에 넣어도 비문")})
P['9.4'] = dict(d0='팀과 이야기하기 전에 설정값을 사진으로 찍어 둘게요.', sh='SF',
  c={'d0': ('기타', "설정값은 팀에 전달할 때 요긴하게 쓰인답니다 — ~답니다, 약속 문장에 서술 오답 둘. 기록 방식(적기→사진)만 바꾼 같은 틀로(판정 ②)")})

# ---- S10 상시 스테로이드 복용 (환자 Barbara, worried)
P['10.0'] = dict(d0='스테로이드를 처음 드신 해가 기억나세요?', d1='스테로이드는 염증을 줄여 주는 약이에요.',
  blank=('taking', ['storing', 'ordering', 'taking', 'mixing']), decoy='taking vitamins', sh='SF',
  c={'d0': ('기타', "스테로이드는 염증을 줄여 주는 약입니다 — 질문에 서술 오답 둘, ~니다(내용은 오답2로 옮겨 해요체로)"),
     'd1': ('기타', "복용 기간은 계획을 세우는 기준이 돼요 — '계획' 되풀이, 질문에 서술"),
     'blank': ('기타', "How old·How far — 넣으면 비문이라 걸러짐. 빈칸을 taking으로"),
     'decoy': ('기타', "`for a week` — 어느 청크 자리에 넣어도 비문")})
P['10.1'] = dict(d0='평소 매일 드시는 용량이 약병에 적혀 있나요?', d1='스테로이드는 서서히 줄여서 끊어요.', decoy="What's your lowest", sh='SF',
  c={'d0': ('기타', "용량은 처방전에도 분명히 쓰여 있답니다 — 질문에 서술 오답 둘, ~답니다, 두 오답 모두 정답보다 김"),
     'd1': ('기타', "이 약은 오늘 아침에도 챙겨 보는 약품입니다 — ~니다, 동떨어진 말"),
     'decoy': ('기타', "`your last` — 'What's your usual' 자리에 넣으면 비문")})
P['10.2'] = dict(d0='팀에 알릴 평소 용량과 기간을 메모해 둘게요.', blank=('stress', ['stress', 'trial', 'night', 'spare']), decoy='a sleep aid', sh='PF',
  c={'d0': ('기타', "수술은 몸에 상당한 스트레스가 되는 경험이에요 — 약속 문장에 서술 오답 둘. 정답 동사(알리다)를 남긴 앞 단계로"),
     'blank': ('정답둘', "double — 스트레스 용량은 흔히 평소의 두세 배라 'may need a double dose'도 거의 같은 말(용량을 말하는 간호사 몫 밖의 말이기도)"),
     'decoy': ('기타', "`with the doctor` — 어느 청크 자리에 넣어도 비문")})
P['10.3'] = dict(d0='어떤 스테로이드를 얼마나 오래 드셨는지 적어 주세요.', d1='프레드니손도 스테로이드에 속하는 약이에요.', sh='SF',
  c={'d0': ('기타', "스테로이드는 먹는 약도 있고 주사로 쓰기도 한답니다 — ~답니다, 요청 문장에 서술 오답 둘. 전달 방식만 바꾼 같은 틀로"),
     'd1': ('기타', "…속하는 약품이에요 — '약품' 되풀이(4번)")})
P['10.4'] = dict(d1='오래 드신 스테로이드는 몸의 스트레스 반응을 줄여요.', blank=('Missing', ['Charting', 'Labeling', 'Pricing', 'Missing']),
  c={'d1': ('안전', "오늘 아침 약 계획은 이미 확인해 두었어요 — 확인을 끝냈다는 잘못된 안심"),
     'blank': ('기타', "Mixing·Moving·Marking — 소리만 닮은 말(M-ing)이라 모양으로 걸러짐")})

# ---- S11 항혈소판 중단 심장 위험 (환자 Vincent, anxious)
P['11.0'] = dict(decoy='your blood pressure pills',
  c={'decoy': ('기타', "`about your medicine` — 어느 청크 자리에 넣어도 'about stopping about your medicine' 비문")})
P['11.1'] = dict(d0='혈전은 혈관 안에서 피가 굳어 생긴 덩어리예요.',
  c={'d0': ('기타', "혈전은 혈관 안에 생기는 굳은 덩어리랍니다 — ~랍니다")})
P['11.2'] = dict(d0='심장내과에 확인하기 전에 복용약 목록을 챙길게요.', d1='심장내과는 심장약과 스텐트를 맡는 과예요.', decoy='the room number', sh='PF',
  c={'d0': ('기타', "심장내과는 심장 질환을 전문으로 보는 과랍니다 — 약속 문장에 서술 오답 둘, ~랍니다. 정답 동사를 남긴 앞 단계로"),
     'd1': ('기타', "마취팀은 중간에 상태를 쭉 살펴본답니다 — ~답니다"),
     'decoy': ('안전', "`with the pharmacy` — 조립하면 심장내과 대신 약국과 계획 확인(확인 대상 바꾸기)")})
P['11.4'] = dict(d0='집도의 답을 듣고 다시 말씀드릴게요.', d1='집도의는 수술을 직접 맡는 의사예요.', decoy='with your dentist', sh='NF',
  c={'d0': ('기타', "집도의는 직접 메스를 잡는 담당 의사랍니다 — ~랍니다, 약속 문장에 서술 오답 둘"),
     'd1': ('안전', "바꾸기 전에 오늘 계획을 한 번 더 살펴요 — 집도의 확인을 혼자 다시 보기로 바꿈(확인 주체 바꾸기)"),
     'decoy': ('안전', "`after lunch` — 확인을 점심 뒤로 미루는 시각 조각, lunch 몰림")})
ORD['11'] = dict(lines={3: dict(en="Along with them, I'll check with your surgeon before we change anything.", ko="그분들과 함께 뭔가 바꾸기 전에 집도의께도 확인할게요")},
  why="걱정을 인정하고, 혈전과 출혈을 함께 따진다고 설명하고, 그래서 심장내과와 마취팀에 확인하겠다고 한 뒤, 그분들과 함께 집도의께도 확인한다고 해요.",
  c=('기타', "3↔4 교환이 자연스러움(집도의 확인을 말한 뒤 'For that, let me confirm…'도 이어짐). 4줄이 3줄의 두 과를 가리키게"))

# ---- S12 금식 중 저혈당 증상 (환자 Theresa, anxious — 위기)
P['12.0'] = dict(d0='지금 정확히 어떤 느낌인지 손으로 가리켜 주세요.', d1='금식 중에는 혈당이 내려가기 쉬워요.', sh='SF',
  c={'d0': ('기타', "저는 지금 곁에서 지켜보는 중이에요 — 요청 문장에 서술 오답 둘. 전달 방식만 바꾼 같은 틀로"),
     'd1': ('기타', "이곳은 대기실이라 챙겨 보기 좋아요 — 장면과 동떨어진 말")})
P['12.1'] = dict(d0='혈당 잴 기계를 바로 가져올게요.', blank=('check', ['check', 'chart', 'print', 'graph']), sh='PF',
  c={'d0': ('기타', "혈당은 손가락 끝에서 간단히 재 봐요 — 약속 문장에 서술 오답 둘. 정답 동사(혈당 재기)를 관형절에 남긴 바로 앞 단계(장비 가져오기)로"),
     'blank': ('기타', "weigh·wrap·store — 혈당에 붙지 않는 동사라 동떨어짐")})
P['12.2'] = dict(d1='제 곁에 계세요 — 낮으면 드릴 포도당을 꺼낼게요.', decoy='with juice', sh='FP',
  c={'d1': ('안전', "재 본 값은 나오는 대로 말씀드릴게요 — 낮으면 처치할 자리를 값 알려 주기로 바꿈(처치를 설명으로). 저작자 표는 사실문"),
     'decoy': ('안전', "`in a minute` — 넣으면 'we'll treat this in a minute' — 저혈당 처치를 미룸")})
P['12.3'] = dict(blank=('Shaky', ['Thirsty', 'Itchy', 'Bloated', 'Shaky']), decoy='your pressure',
  c={'blank': ('정답둘', "Chilly — 식은땀(clammy)은 저혈당 신호라 'Chilly and sweaty'도 이 장면에서 맞는 말"),
     'decoy': ('기타', "`at night` — 어느 청크 자리에 넣어도 비문")})
P['12.4'] = dict(decoy='over the intercom',
  c={'decoy': ('안전', "`to your doctor` — 조립하면 팀 대신 담당 의사에게 보고(위기 보고 대상 바꾸기)")})
ORD['12'] = dict(lines={2: dict(en="I'm checking it because shaky and sweaty can mean it's dropping fast.", ko="떨리고 땀나는 건 혈당이 빠르게 떨어진다는 뜻일 수 있어서 재는 거예요")},
  why="지금 느낌을 묻고, 혈당을 바로 재겠다고 하고, 증상 때문에 잰다고 설명한 뒤, 낮으면 팀에 바로 보고해요.",
  c=('기타', "2↔3 교환이 자연스러움(느낌을 물은 뒤 'That's because shaky and sweaty…'로 설명하고 혈당을 재도 됨). 3줄이 2줄의 '재기(it)'를 가리키게"))

# ---- S13 한약·보조제 출혈 위험 (환자 Diane, neutral)
P['13.0'] = dict(d0='한약은 성분이 여러 가지라 하나씩 살펴요.', blank=('matter', ['matter', 'expire', 'spoil', 'melt']), decoy='for your skin',
  c={'d0': ('기타', "보조제 성분은 병 겉면 라벨에 쓰여 있답니다 — ~답니다"),
     'blank': ('정답둘', "liquid — 'Even X supplements can matter'는 형용사를 무엇으로 바꿔도 참(액상 보조제도 중요함). 빈칸을 matter(w-matter)로"),
     'decoy': ('기타', "`before lunch` — lunch 몰림")})
P['13.2'] = dict(d0='이 중 일부는 출혈을 늘릴 수 있어서 따로 봐야 해요.', d1='보조제는 복용 목록에서 빠지기 쉬워요.', decoy='Some of your snacks', sh='SF',
  c={'d0': ('안전', "…알레르기를 일으킬 수 있어서 — 묻는 까닭(출혈 위험)을 다른 위험으로 바꿈(위험 종류 바꾸기)"),
     'd1': ('정답둘', "…약효를 바꿀 수 있어서 — 보조제가 약효를 바꾸는 것도 참이라 정답과 함께 맞는 말이고, 출혈 위험이 빠짐"),
     'decoy': ('기타', "`in your tea` — 어느 청크 자리에 넣어도 비문")})
P['13.4'] = dict(d0='출혈 위험을 높이는 게 있으면 따로 표시해 둘게요.', decoy='your energy', sh='SF',
  c={'d0': ('기타', "정리한 목록은 팀에 그대로 넘어가요 — 약속 문장에 서술 오답 둘. 기록 방식(적기→표시)만 바꾼 같은 틀로(판정 ②)"),
     'decoy': ('기타', "`your name` — 어느 청크 자리에 넣어도 비문")})
ORD['13'] = dict(lines={2: dict(en="Some of what you list can increase bleeding, so we need to know.", ko="말씀하신 것 중 일부는 출혈을 늘릴 수 있어서 알아야 해요"),
                        3: dict(en="Because of that risk, I'll write down each one you mention.", ko="그런 위험이 있으니 말씀하시는 걸 하나씩 적어 둘게요")},
  why="보조제도 중요하다고 알리고, 드시는 걸 전부 묻고, 말씀하신 것 중 일부가 출혈을 늘릴 수 있다고 이유를 말한 뒤, 그 위험 때문에 하나씩 적어요.",
  c=('기타', "2↔3 교환이 자연스러움('보조제도 중요해요. 이 중 일부는 출혈을 늘려요. 전부 말씀해 주세요'). 3줄이 2줄의 목록을, 4줄이 3줄의 위험을 가리키게"))

# ---- 마무리 대조에서 고친 것(판정 일관성): 아래 값이 위 값을 덮어씀
P['8.0']['d0'] = '메트포르민 마지막 복용, 메모해 두셨어요?'
P['8.0']['c']['d0'] = ('기타', "메트포르민은 당뇨를 관리할 때 먹는 알약이에요 — 질문에 서술 오답 둘, 두 오답 모두 정답보다 김. 같은 항목(마지막 복용)을 메모라는 다른 길로 묻는 질문으로")
P['8.2']['blank'] = ('flag', ['copy', 'mail', 'flag', 'file'])
P['8.2']['c']['blank'] = ('기타', "fix·finish·file — flag와 첫 소리(f-)만 닮은 보기라 소리로 걸러짐")
P['10.3']['blank'] = ('take', ['store', 'take', 'sell', 'mix'])
P['10.3']['c']['blank'] = ('정답둘', "painkiller·antibiotic — 어떤 진통제·항생제를 얼마나 드셨는지도 수술 전에 실제로 묻는 말(2.0·3.0·5.0과 같은 판정). 빈칸을 take로")
