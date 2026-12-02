# or-preop-meds B 검토 — 새 값 (S14~S20)
P = {}
ORD = {}

# ---- S14 약물 중단 지시 미이행 (동료 Dr. Alan Reyes, 마취과 — urgent)
P['14.0'] = dict(d0='그분 차트에는 항응고제 중단 지시가 분명히 적혀 있었어요.', d1='그분은 지금 대기실 4번 침상에서 순서를 기다리고 계세요.', decoy='as he planned', sh='FF',
  c={'d0': ('기타', "중단 지시는 전날에 미리 안내를 드렸던 것이랍니다 — ~랍니다(동료에게 하는 말로도 어색). 상태 보고라 사실 둘 유지"),
     'd1': ('기타', "그분은 오늘 일정에 잡혀 대기실에서 기다리는 분이에요 — 어색한 말을 다듬음"),
     'decoy': ('안전', "`in bed 6` — 조립하면 'The patient in bed 6…' — 다른 환자를 가리킴")})
P['14.1'] = dict(decoy='a full breakfast',
  c={'decoy': ('기타', "`a day later` — 어느 청크 자리에 넣어도 비문('He took a day later ago')")})
P['14.2'] = dict(d0='이대로 진행하는 건 출혈 위험이 커요.', d1='이런 일은 나중에 사건 보고서로도 남겨요.',
  blank=('flag', ['flag', 'fix', 'file', 'fax']), decoy='to flag his labs', sh='FF',
  c={'d0': ('기타', "수술 건은 오늘 일정에 이미 포함됩니다 — ~니다"),
     'd1': ('기타', "알린 사항은 차트로 그대로 옮겨 둔답니다 — ~답니다"),
     'blank': ('기타', "fold — 보고 자리에 동떨어진 말"),
     'decoy': ('안전', "`after the case` — 넣으면 'flag this after the case moves forward' — 보고를 수술 뒤로 미룸")})
P['14.3'] = dict(d0='마지막 복용을 확인하기 전에 복용약 목록을 출력해 봐요.', d1='복용한 지 얼마나 됐는지가 중요해요.',
  blank=('confirm', ['guess', 'announce', 'dispute', 'confirm']), decoy='his heart pills', sh='PF',
  c={'d0': ('기타', "복용 시점은 이후 판단에 쓰이는 정보예요 — 제안 문장에 서술 오답 둘. 정답 동사(확인)를 남긴 앞 단계로"),
     'd1': ('기타', "정확한 때는 본인 기억에 많이 달렸어요 — 어색한 말"),
     'blank': ('기타', "debate·bet — 다투거나 내기하는 말이라 장면과 동떨어짐"),
     'decoy': ('안전', "`with the nurse` — 넣으면 'Let's confirm with the nurse he took…' — 확인 주체를 다른 간호사로 바꿈")})
P['14.4'] = dict(d0='집도의께 보고한 내용은 기록에 남길게요.', d1='보고는 미루지 않는 게 원칙이에요.', decoy='in person', sh='NF',
  c={'d0': ('기타', "마취팀은 중간에 호흡과 혈압을 살펴요 — 마취과 의사 앞에서 마취팀을 3인칭으로 부름, 약속 문장에 서술 오답 둘. 보고 뒤 단계로"),
     'd1': ('기타', "보고를 올린 시점은 기록지에 옮겨 둡니다 — ~니다"),
     'decoy': ('안전', "`in a while` — 넣으면 'I'll report this … in a while' — 보고를 미룸")})
ORD['14'] = dict(lines={2: dict(en="Because of that dose, I wanted to flag this before the case moves forward.", ko="그 복용 때문에 수술 건이 진행되기 전에 알리고 싶었어요", note="목적", icon="bell"),
                        3: dict(en="Right after telling you, I'll let the surgeon know too.", ko="선생님께 말씀드리고 바로 집도의께도 알릴게요", note="보고", icon="siren")},
  why="누가 지시를 안 지켰는지 말하고, 복용 내용을 알리고, 그 복용 때문에 진행 전에 알린다고 한 뒤, 이어서 집도의께도 바로 알린다고 해요.",
  c=('기타', "대화 상대가 마취과 의사인데 3줄이 'report this to the surgeon and anesthesia'로 상대를 3인칭으로 부르고, 4줄 'After I report this, let's confirm…'는 보고할 상대 앞에서 보고 뒤로 확인을 미룸. 3줄이 2줄의 복용을, 4줄이 대화(telling you)를 가리키게"))

# ---- S15 항응고제 미중단 응급 출혈 (동료 Dr. Priya Nair, 마취과 — critical)
P['15.0'] = dict(d0='와파린은 비타민 K에 기대는 응고 인자를 줄여요.', d1='와파린 드시는 분은 응고 검사를 정기적으로 받으세요.', sh='FF',
  c={'d0': ('기타', "와파린은 혈액이 굳는 속도를 늦추는 약입니다 — ~니다(6.0 오답과 같은 내용)"),
     'd1': ('기타', "진행되는 동안 출혈량을 쉬지 않고 계속 재 봅니다 — ~니다, 15.3 오답(출혈량 가늠)과 겹침")})
P['15.1'] = dict(d0='비타민 K와 역전제를 가져올 사람을 불러 줄래요?', d1='비타민 K는 와파린의 작용을 천천히 되돌려요.', sh='PF',
  c={'d0': ('기타', "비타민 K는 와파린 효과를 되돌릴 때 쓰는 약입니다 — 질문(요청)에 서술 오답 둘, ~니다. 정답 동사(가져오다)를 남긴 바로 앞 단계(부르기)로"),
     'd1': ('기타', "역전제는 다른 약의 효과를 반대로 되돌리는 약품이에요 — '약품' 되풀이, 내용이 막연함")})
P['15.2'] = dict(d1='응고 패널 뽑을 튜브를 바로 챙길게요.', blank=('draw', ['draw', 'read', 'spin', 'wipe']), decoy='a stat CBC', sh='FP',
  c={'d1': ('기타', "채혈 결과는 팀에 곧장 전해져요 — 약속 문장에 서술 오답 둘. 정답 동사(뽑다)를 관형절에 남긴 바로 앞 단계(튜브 챙기기)로"),
     'blank': ('안전', "hold — 넣으면 'I'll hold a stat coag panel' — 응급 응고 검사를 보류"),
     'decoy': ('기타', "`and a gas` — 어느 청크 자리에도 바꿔 넣을 수 없음")})
P['15.3'] = dict(blank=('expected', ['charted', 'expected', 'needed', 'ordered']),
  c={'blank': ('정답둘', "hoped — 'more than we hoped'도 같은 뜻으로 자연스러움")})
P['15.4'] = dict(d0='혈액 제제 준비 상황을 바로 알려 드릴게요.', blank=('ready', ['billed', 'sorted', 'weighed', 'ready']), decoy='warm blankets', sh='NF',
  c={'d0': ('기타', "혈액 제제는 혈액은행에서 맞춰서 보내 줘요 — 약속 문장에 서술 오답 둘. 뒤 단계로"),
     'blank': ('기타', "clean·dry·quiet — 혈액 제제에 붙지 않는 말이라 동떨어짐"),
     'decoy': ('기타', "`if it stops` — 어느 청크 자리에 넣어도 비문")})
ORD['15'] = dict(lines={3: dict(en="Along with the panel, let's get blood products ready in case we need them fast.", ko="패널과 함께 급히 필요할 수 있으니 혈액 제제도 준비해 둬요")},
  why="상태를 보고하고, 지금 필요한 약을 요청하고, 그동안 응고 검사를 바로 뽑고, 검사와 함께 혈액 제제도 준비해요.",
  c=('안전', "4줄 'in case the panel shows we need them fast' — 출혈이 진행 중인데 혈액 제제 준비를 검사 결과에 묶음(TASK 10 조건부·시간 묶기). 결과를 기다리지 않게"))

# ---- S16 심한 고혈당·DKA 의심 (동료 Dr. Mark Ellison, 마취과 — critical)
P['16.0'] = dict(d1='빠른 호흡은 몸이 산을 내보내려는 반응일 수 있어요.',
  c={'d1': ('기타', "…반응일 수도 있죠 — ~죠")})
P['16.1'] = dict(d0='DKA는 당뇨 합병증이에요.', d1='케톤은 소변으로도 재요.', blank=('concerned', ['glad', 'pleased', 'concerned', 'relieved']), decoy='sepsis',
  c={'d0': ('기타', "DKA는 당뇨의 합병증이에요 — 두 오답 모두 정답보다 김(길이만 보고 고름)"),
     'd1': ('기타', "케톤은 소변으로도 재 보곤 한답니다 — ~답니다"),
     'blank': ('기타', "curious·careless — 'I'm curious this could be DKA'처럼 비문이라 걸러짐"),
     'decoy': ('기타', "`about this case` — 어느 청크 자리에 넣어도 비문")})
P['16.2'] = dict(d0='DKA 치료는 보통 수액부터 시작하지 않나요?', d1='보류는 수술을 잠시 뒤로 미룬다는 뜻이에요.',
  blank=('treatment', ['treatment', 'imaging', 'teaching', 'rounds']), decoy='the IV',
  c={'d0': ('기타', "보류는 잠깐 뒤로 미룬다는 뜻이랍니다 — ~랍니다, 질문에 서술 오답 둘. 판단 요청이라 사실문으로 두되 하나는 참인 사실을 묻는 꼴(물음표)로"),
     'd1': ('기타', "치료는 혈당과 수분 균형을 되돌리는 거예요 — 내용을 다듬어 오답1로 옮김"),
     'blank': ('기타', "paperwork·lunch·cleaning — 장면과 동떨어진 말"),
     'decoy': ('안전', "`and wait` — 넣으면 'hold the case and wait' — DKA 치료 시작을 미룸")})
P['16.3'] = dict(d0='DKA는 혈당보다 케톤과 산증이 핵심이에요.',
  c={'d0': ('안전', "혈당과 케톤 수치를 한 장에 모아 정리해요 — 팀에 바로 알릴 자리를 정리로 바꿈(보고 대신 정리)")})
P['16.4'] = dict(d0='결정한 내용은 제가 차트에 남겨 둘게요.', d1='DKA는 수액과 인슐린으로 교정해요.',
  blank=('decide', ['decide', 'record', 'vote', 'bet']), decoy='or call his family', sh='NF',
  c={'d0': ('기타', "진행 여부는 의사 선생님들이 판단해요 — 마취과 의사 앞에서 의사를 3인칭으로 부름"),
     'd1': ('기타', "상태가 안정되어야 일정을 이어 간답니다 — ~답니다"),
     'blank': ('정답둘', "debate — 'Let's debate together whether…'는 함께 논의하자는 뜻으로 거의 같음"),
     'decoy': ('안전', "`at lunch` — 넣으면 'whether to treat at lunch' — 치료를 점심때로 미룸, lunch 몰림")})
ORD['16'] = dict(lines={2: dict(en="Because of that concern, I want the team to know right away.", ko="그게 걱정돼서 팀이 바로 알았으면 해요"),
                        3: dict(en="Meanwhile, should we hold the case and start treatment first?", ko="그동안 수술 건을 보류하고 먼저 치료를 시작할까요?")},
  why="수치와 증상을 보고하고, DKA가 걱정된다고 말하고, 그 걱정 때문에 팀이 바로 알아야 한다고 하고, 그동안 보류하고 치료부터 할지 물어요.",
  c=('기타', "2↔3 교환이 자연스러움('팀이 바로 알았으면 해요. DKA일까 봐 걱정돼요'). 4줄 'With the team told'는 치료 질문을 팀 연락 뒤로 묶음 — 3줄이 2줄의 걱정을 가리키고 4줄은 동시에(Meanwhile)"))

# ---- S17 저혈당 의식 저하 (동료 Jordan Blake, 순회간호사 — critical)
P['17.0'] = dict(d0='뇌는 저혈당에 가장 약한 장기예요.', d1='의식이 처지면 입으로는 당을 못 드려요.',
  blank=('responding', ['walking', 'hearing', 'responding', 'eating']), decoy='sleeping', sh='FF',
  c={'d0': ('기타', "혈당 38은 아주 낮은 수치랍니다 — ~랍니다. 위기 상태 보고라 사실 둘 유지"),
     'd1': ('기타', "반응이 떨어지면 도움이 필요하죠 — ~죠, 17.2 정답(도움 요청)과 겹침"),
     'blank': ('정답둘', "moving — 'she's not moving well'도 의식 저하 환자 보고로 장면에서 맞는 말"),
     'decoy': ('기타', "`and she's cold` — 'and she's not' 자리에 넣으면 비문")})
P['17.1'] = dict(d0='D50 주입할 정맥로가 잘 뚫려 있는지 볼까요?', blank=('recheck', ['retape', 'recheck', 'reread', 'rewrap']), sh='PF',
  c={'d0': ('기타', "D50은 포도당을 정맥으로 빠르게 넣는 약입니다 — ~니다, 처치 요청(질문)에 서술 오답 둘. 정답 동사(주입)를 남긴 바로 앞 단계(정맥로 확인)로"),
     'blank': ('정답둘', "record·report — 'push D50 and record/report in a few minutes'도 실제로 하는 말")})
P['17.2'] = dict(d0='저혈당 처치는 여럿이 나눠 맡아요.', d1='의식이 처진 환자는 기도도 같이 살펴요.', decoy='for the transfer',
  c={'d0': ('기타', "…나눠 맡죠 — ~죠"),
     'd1': ('기타', "도움 요청은 크게 소리 내어 하죠 — ~죠, 장면과 동떨어진 말"),
     'decoy': ('안전', "`in a bit` — 넣으면 'I need another set of hands in a bit' — 도움 요청을 미룸")})
P['17.3'] = dict(d0='저혈당은 대개 교정하면 곧 깨요.', d1='반응은 부르거나 만져서 봐요.', blank=('barely', ['loudly', 'softly', 'barely', 'fully']), decoy='puzzles me',
  c={'d0': ('기타', "의식이 흐려지는 건 위험 신호예요 — 정답의 걱정을 풀어 쓴 말에 가깝고, 두 오답 모두 정답보다 김"),
     'd1': ('안전', "반응이 떨어지면 계속 지켜봐야 해요 — 의식 저하에 처치 대신 지켜보기"),
     'blank': ('정답둘', "slowly·badly — 'slowly/badly responding'도 반응 저하를 말해 정답과 겹침"),
     'decoy': ('기타', "`on her side` — 어느 청크 자리에 넣어도 비문")})
P['17.4'] = dict(d0='D50 준 직후에 잴 혈당기를 미리 켜 둬요.', d1='D50은 혈관을 자극해서 굵은 정맥로가 좋아요.', decoy='her temperature', sh='PF',
  c={'d0': ('정답둘', "혈당 값은 처치 뒤에 다시 체크해요 — 정답(D50 직후 혈당 재확인)을 풀어 쓴 말"),
     'd1': ('기타', "재확인은 혈당이 올랐는지 살피는 과정이에요 — 정답을 설명한 말(정답 둘에 가까움)"),
     'decoy': ('기타', "`in the room` — 어느 청크 자리에 넣어도 비문")})
ORD['17'] = dict(lines={1: dict(en="Because of that, I need another set of hands right now.", ko="그래서 지금 바로 도와줄 손이 하나 더 필요해요", note="도움", icon="siren"),
                        2: dict(en="While help comes, can we push D50 now?", ko="도움이 오는 동안 지금 D50을 주입할까요?", note="처치", icon="siren"),
                        3: dict(en="Let's recheck her sugar right after we give the D50.", ko="D50을 준 직후에 혈당을 재확인해 봐요", note="재확인", icon="check")},
  why="혈당과 반응을 보고하고, 그래서 도움을 청하고, 도움이 오는 동안 D50 주입을 요청한 뒤, 주입 직후 혈당을 다시 재요.",
  c=('안전', "4줄 'With extra hands, can we push D50…' — 저혈당 의식 저하에서 D50을 도움이 올 때까지 미룸(TASK 10 시간 묶기). 1·2줄은 같은 말(반응 저하) 되풀이라 1↔2 교환도 자연스러움. 도움 요청 → 기다리지 않고 D50 → 직후 재확인으로"))

# ---- S18 이중 항혈소판 스텐트 응급 (동료 Dr. Susan Lang, 마취과 — urgent)
P['18.0'] = dict(d1='스텐트를 넣은 뒤에는 혈소판 약을 같이 써요.',
  c={'d1': ('기타', "…응고를 막는 약을 써요 — 스텐트 뒤에 쓰는 것은 항혈소판제(혈소판 응집 억제)라 '응고를 막는 약'(항응고제로 읽힘)은 부정확")})
P['18.1'] = dict(d1='항혈소판제는 혈소판이 뭉치는 걸 막아 주는 약이에요.', blank=('risk', ['cost', 'risk', 'size', 'speed']), decoy='infection',
  c={'d1': ('기타', "…막아 주는 약이죠 — ~죠"),
     'blank': ('기타', "price — cost와 같은 말(돈)이 둘, 장면과 동떨어짐"),
     'decoy': ('기타', "`of stent bleeding` — 'of stent' 자리에 넣으면 'of stent bleeding thrombosis' 비문")})
P['18.2'] = dict(d0='심장내과에 연락할 번호를 찾아볼까요?', blank=('proceed', ['scan', 'leave', 'chart', 'proceed']), decoy='before we sign', sh='PF',
  c={'d0': ('기타', "심장내과는 스텐트 시술을 맡는 과랍니다 — ~랍니다, 질문에 서술 오답 둘. 정답 동사(연락)를 남긴 앞 단계로"),
     'blank': ('기타', "depart·repeat·retire — 장면과 동떨어진 말"),
     'decoy': ('기타', "`with pharmacy` — 어느 청크 자리에도 맞지 않고, 'cardiology' 자리에 넣으면 연락 대상을 약국으로 바꾸는 말")})
P['18.3'] = dict(d1='스텐트를 정확히 언제 삽입했는지 적어 주세요.', blank=('exactly', ['roughly', 'loosely', 'exactly', 'generally']), sh='FS',
  c={'d1': ('기타', "삽입 시기에 따라 복용 계획이 바뀌어요 — 요청 문장에 서술 오답 둘. 전달 방식만 바꾼 같은 틀로"),
     'blank': ('기타', "maybe·barely — 넣으면 비문이라 걸러짐")})
P['18.4'] = dict(d0='심장내과와 확인하기 전에 계획을 정리해 봐요.', d1='심장내과는 스텐트 날짜와 약을 함께 따져요.', sh='PF',
  c={'d0': ('정답둘', "계획이 정해지기 전에는 복용을 바꾸지 않아요 — 정답(확인 전에 바꾸지 않음)을 풀어 쓴 말"),
     'd1': ('기타', "심장내과는 혈관 질환을 맡는 과랍니다 — ~랍니다")})
ORD['18'] = dict(lines={2: dict(en="Given that risk, can we loop in cardiology before we proceed?", ko="그런 위험이 있으니 진행하기 전에 심장내과를 참여시킬 수 있을까요?")},
  why="스텐트 시기를 알리고, 중단하면 위험이 커진다고 설명하고, 그 위험 때문에 심장내과를 참여시키자고 한 뒤, 함께 바꾸기 전에 계획을 확인해요.",
  c=('기타', "2↔3 교환이 자연스러움(스텐트 시기를 말하고 바로 심장내과를 부르자고 한 뒤 위험을 설명해도 됨). 3줄이 2줄의 위험을 가리키게"))

# ---- S19 와파린 INR 위험 상승 (동료 Dr. Kevin Ortiz, 외과 의사 — urgent)
P['19.0'] = dict(d0='INR은 와파린 작용을 재요.', sh='FF',
  c={'d0': ('기타', "INR은 와파린 효과를 재는 숫자예요 — 두 오답 모두 정답보다 김")})
P['19.1'] = dict(d0='와파린 작용은 비타민 K로 되돌려요.', d1='INR은 혈액 응고 시간을 비율로 나타내요.', decoy='in clinic', sh='FF',
  c={'d0': ('정답둘', "INR 수치가 높으면 출혈 위험이 커져요 — 19.3 정답(그 정도 수치는 출혈 위험)과 같은 말"),
     'd1': ('기타', "진행 여부는 의사 선생님이 정하세요 — 외과 의사 앞에서 의사를 3인칭으로 부름"),
     'decoy': ('정답둘', "`for the day` — 'too high to proceed safely for the day'는 ko(오늘)와 같은 뜻")})
P['19.2'] = dict(d0='결과지는 원본 그대로 차트에 붙여 둘게요.', d1='INR이 높으면 역전제를 고려해요.', decoy='by phone', sh='NF',
  c={'d0': ('기타', "마취팀은 사전에 위험을 함께 평가해요 — 약속 문장에 서술 오답 둘. 보고 뒤 단계로"),
     'd1': ('기타', "보고한 사항은 서식으로 옮겨 둔답니다 — ~답니다"),
     'decoy': ('안전', "`to the desk` — 조립하면 마취팀 대신 데스크에 보고(보고 대상 바꾸기)")})
P['19.3'] = dict(blank=('high', ['low', 'high', 'normal', 'stable']), decoy='at risk of falling',
  c={'blank': ('기타', "long·wide·tall — 수치에 붙지 않는 말이라 동떨어짐"),
     'decoy': ('기타', "`too slow` — 'that high' 자리에 넣으면 'A number too slow means…' 비문")})
P['19.4'] = dict(d0='지연 여부는 환자분께도 함께 설명드려요.', d1='연기 여부는 INR 추이를 보고 정해요.',
  blank=('delay', ['book', 'sign', 'delay', 'audit']), sh='NF',
  c={'d0': ('정답둘', "수술 일정을 미룰지는 팀이 판단해요 — 함께 이야기해 정하자는 정답과 거의 같은 말"),
     'd1': ('기타', "미루는 것도 안전을 위한 선택이 되기도 해요 — 연기를 권하는 쪽으로 읽힘(간호사가 진행 판단), 두 오답 모두 정답보다 김"),
     'blank': ('정답둘', "cancel — 'whether to cancel the case today'도 같은 자리에서 논의하는 말")})
ORD['19'] = dict(lines={1: dict(en="That's well above her target range.", ko="목표 범위를 한참 넘는 값이에요", note="기준"),
                        2: dict(en="Being that far above target, she's at risk of bleeding.", ko="목표보다 그만큼 높아서 출혈 위험이 있어요"),
                        3: dict(en="Given that bleeding risk, I'm calling anesthesia now too.", ko="그런 출혈 위험이 있으니 지금 마취팀에도 알릴게요", icon="siren")},
  why="수치를 알리고, 목표 범위를 크게 넘었다고 하고, 그래서 출혈 위험이 있다고 설명한 뒤, 그 위험 때문에 마취팀에도 바로 알려요.",
  c=('안전', "2줄 'too high to proceed safely today' — 진행 여부 판단은 마취과·집도의 몫(간호사 단정). 4줄 'reporting this to anesthesia and the surgeon'은 외과 의사 앞에서 상대를 3인칭으로 부름. 판단 대신 기준 대비 보고로, 3·4줄이 앞 줄을 가리키게"))

# ---- S20 인슐린 펌프 오작동 고혈당 (환자 Ashley, anxious — 위기)
P['20.0'] = dict(d1='같이 살펴볼 펌프 화면을 켜 봐요.', blank=('pump', ['pen', 'pump', 'scale', 'mask']), decoy='your insulin pen', sh='FP',
  c={'d1': ('기타', "혈당 수치는 기계 안에 저장돼요 — 제안 문장에 서술 오답 둘. 정답 동사(살펴보다)를 남긴 바로 앞 단계로"),
     'blank': ('정답둘', "phone·watch — 펌프·연속혈당측정기 값을 휴대폰·시계로 보는 환자가 많아 넣어 읽어도 장면에서 맞음"),
     'decoy': ('기타', "`and your chart` — 어느 청크 자리에 넣어도 비문")})
P['20.1'] = dict(d0='혈당 다시 잴 채혈침을 꺼낼게요.', decoy='your ketones', sh='PF',
  c={'d0': ('기타', "혈당은 손가락 끝 채혈로 다시 재요 — 약속 문장에 서술 오답 둘. 정답 동사(재다)를 관형절에 남긴 바로 앞 단계로"),
     'decoy': ('기타', "`and sit` — 'and tell' 자리에 넣으면 비문")})
P['20.2'] = dict(blank=('manage', ['manage', 'record', 'photograph', 'announce']), decoy='to move',
  c={'blank': ('기타', "mark·move·mail — 소리만 닮은 말(m-)이라 모양으로 걸러짐"),
     'decoy': ('기타', "`on your own` — 어느 청크 자리에도 맞지 않고 '혼자 처리하라'는 쪽으로 읽힘")})
P['20.3'] = dict(decoy='what your meter',
  c={'decoy': ('기타', "`how often` — 어느 청크 자리에 넣어도 비문")})
P['20.4'] = dict(d1='다시 확인할 혈당을 재기 전에 손을 씻을게요.', blank=('again', ['again', 'monthly', 'quickly', 'gently']), sh='FP',
  c={'d1': ('기타', "값이 변했는지 견주어 비교하는 게 중요해요 — '견주어 비교' 겹말, 약속 문장에 서술 오답 둘. 정답 동사(재다)를 남긴 바로 앞 단계로"),
     'blank': ('정답둘', "twice — 'check your sugar twice'도 다시 재는 말과 겹침")})
ORD['20'] = dict(lines={1: dict(en="While we look, tell me what the alarm has been showing.", ko="보는 동안 경보에 뭐라고 떴는지 말씀해 주세요"),
                        3: dict(en="With the team told, you won't be handling this alone.", ko="팀에 알렸으니 혼자 감당하지 않으셔도 돼요")},
  why="펌프와 혈당을 함께 보자고 하고, 보는 동안 경보 내용을 묻고, 혈당을 다시 재서 팀에 알린 뒤, 혼자가 아니라고 안심시켜요.",
  c=('기타', "1↔2 교환이 자연스러움(경보 내용을 먼저 묻고 함께 봐도 됨). 4줄 'we'll manage this'는 결과를 보장하는 말(A 메모). 2줄이 1줄의 '보기'를 가리키게, 4줄은 보장 대신 혼자가 아니라는 말로"))

# ---- 마무리 대조에서 고친 것(판정 일관성): 아래 값이 위 값을 덮어씀
P['14.2']['d0'] = '항응고제 중단 지시는 대개 수술 며칠 전에 나가요.'
P['14.2']['blank'] = ('flag', ['flag', 'tape', 'scan', 'type'])
P['14.2']['c']['blank'] = ('기타', "fix·file·fold — flag와 첫 소리(f-)만 닮은 보기 넷, fold는 장면과 동떨어짐")
P['15.0']['d1'] = '와파린 복용 중에는 응고 검사를 정기적으로 해요.'
P['16.2']['d1'] = '케톤이 있으면 산증도 함께 확인해요.'
P['16.2']['c']['d1'] = ('정답둘', "치료는 혈당과 수분 균형을 되돌리는 거예요 — 정답의 '치료'를 풀어 쓴 말(17.4 오답2와 같은 갈래)")
P['17.1']['d1'] = '정맥 포도당은 보통 몇 분 안에 혈당을 올려요.'
P['17.1']['c']['d1'] = ('정답둘', "재확인은 처치가 통했는지 보는 과정이에요 — 정답의 'recheck'를 풀어 쓴 말(17.4 오답2와 같은 갈래)")
P['17.1']['blank'] = ('recheck', ['rest', 'recheck', 'eat', 'clean'])
P['17.1']['c']['blank'] = ('정답둘', "record·report — 'push D50 and record/report in a few minutes'도 실제로 하는 말이고, 넷 다 re-로 시작해 소리만 닮음")
P['18.2']['d1'] = '스텐트 환자의 항혈소판제는 심장내과가 관리해요.'
P['18.2']['c']['d1'] = ('정답둘', "참여시킨다는 건 한자리에서 의논한다는 뜻이에요 — 정답의 'loop in'을 풀어 쓴 말")
P['19.2']['d1'] = 'INR은 응고 인자가 줄면 올라가요.'
P['19.3']['d1'] = 'INR 결과를 보고 약 용량을 조절할 때가 많아요.'
P['19.3']['c']['d1'] = ('정답둘', "출혈 위험은 진행 중에도 이후에도 커져요 — 이 문장의 정답(그 수치는 출혈 위험이라는 뜻)을 풀어 쓴 말(19.1 오답1과 같은 판정)")
