당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-sterile-field
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-sterile-field)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-sterile-field.yaml`, `in-or-sterile-field.json`.
- 출력: `or-sterile-field.A.yaml`(필요하면 `changes-or-sterile-field.yaml`, `notes-or-sterile-field-A.md`도).

## 이 주제의 장면
상황 21개가 모두 수술실(OR 3·OR 4) 안에서 **동료와** 나누는 대화입니다. 환자·보호자와 말하는 상황은 없습니다. 학습자는 수술실 간호사이고, 상대는 상황마다 소독간호사(스크럽) 또는 순회간호사이며, 상황 20만 외과의입니다.
- 0~5 필드 준비: 멸균 포 펼치기, 멸균·비멸균 경계, 무균 물품 개봉(peel pack을 필드에 올리기), 포장 무결성(봉인·유효기간·물기) 확인, 백 테이블·Mayo 스탠드 정돈, 중심정맥관 삽입의 최대멸균장벽(cap·mask·sterile gown·gloves·full-body drape)
- 6~14 오염 사건: 포장 물기(strike-through), 필드 위로 손을 뻗음, 유효기간 지난 멸균품, 개봉 중 오염 의심(의심되면 오염), 평상복 차림 비멸균자의 접근, 가운 앞면 오염, C-arm 이동, 필드 아래로 떨어진 기구, 오래 열어 둔 필드
- 15~20 위기·압력: 수술 중 큰 필드 오염(케이스 중단, 다시 덮고 가운 다시 입기), 화학적 지표 색 변화 실패, 오염 뒤 긴급 재멸균(즉시 사용 증기멸균 IUSS), 참관자가 필드를 건드림, 응급 중에도 무균 지키기, 외과의의 오염 은폐 압력(기록하고 보고하기)

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(AORN 지침, CDC)에 맞는 사실만 씁니다. **수치(필드와의 거리, 개방 시간, 유효기간 규칙, 재멸균 시간 등)를 새로 쓰지 마세요.** 기관 정책·제조사 사용 설명(IFU)·AORN 지침을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 「오염 판정은 누구든 말할 수 있고, 의심되면 오염으로 본다」가 이 주제의 핵심입니다. swap·slider·context의 정답과 why가 오염을 닦고 계속 쓰기, 의심을 넘기기, 보고를 미루기, 은폐에 동조하기를 가르치면 안 됩니다.
- 「flash sterilization」은 낡은 용어이고 지금은 「immediate-use steam sterilization(IUSS)」이라고 부릅니다. 상황 17의 tagline과 문장 17.3에 flash가 남아 있으니, 뉘앙스에서 flash를 권장 용어로 가르치지 마세요.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 이 주제는 상대가 모두 동료라서, 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요(예: 수술실에 처음 들어온 참관자·학생·이송 직원에게 풀이 없이 쓴 전문어, 또는 동료에게 하는 보고를 지나치게 풀어 쓴 말). 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 11 「Only the front from chest to waist stays sterile.」 — 가운의 멸균 범위(AORN은 가슴에서 멸균 필드 높이까지, 소매는 팔꿈치 위에서 소매 끝까지로 설명합니다)
  - 14 「Let's minimize traffic and cover it if there's a delay.」 — 열어 둔 필드를 덮는 것에 관한 지침
  - 10 「We need at least a foot of clearance from the drapes.」 — 거리 수치
  - 2 「Let me flip it in so my gloves stay clear.」 — 물품을 여는 사람(순회간호사)이 멸균 장갑을 끼는지
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·마취과의 몫(수술 진행 결정, 처치 결정)을 스스로 하는 말을 정답으로 가르치기. 다만 오염을 알리고 케이스를 멈추자고 말하는 것은 수술팀 누구나 하는 일입니다.
  - 지킬 수 없는 약속, 결과 보장("감염은 안 생겨요"), 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
