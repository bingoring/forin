당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-scrub-gowning
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-scrub-gowning)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-scrub-gowning.yaml`, `in-or-scrub-gowning.json`.
- 출력: `or-scrub-gowning.A.yaml`(필요하면 `changes-or-scrub-gowning.yaml`, `notes-or-scrub-gowning-A.md`도).

## 이 주제의 장면
상황 21개가 모두 **동료와** 나누는 대화입니다(스크럽 싱크, 탈의실, 수술실 OR 1~6). 환자·보호자와 말하는 상황은 없습니다. 학습자는 수술실 간호사이고, 상대는 상황마다 스크럽테크, 순회간호사, 신규 간호사, 이송 직원 가운데 하나입니다.
- 0~5 준비 절차: 외과적 손씻기 순서, 가운 입혀 주기, 폐쇄식 장갑 끼기, 무균 수건으로 손 말리기, 장신구·손톱 정리, 이미 멸균인 동료가 두 번째 사람에게 장갑 끼워 주기(open-assisted gloving)
- 6~14 착용 중 문제: 장갑 흠집, 손씻기 중 수도꼭지에 닿아 처음부터 다시, 가운 소매 오염, 이중 장갑 판단, 라텍스 알레르기 환자의 장갑 바꾸기, 장갑 끼기 전 맨팔이 필드를 넘음, 손 상처·피부염으로 스크럽 참여 여부, 긴 수술의 장갑 교체, 맞지 않는 가운
- 15~20 위기·압력: 수술 중 장갑 찢어짐, 눈에 혈액이 튐(노출 프로토콜), 오염된 바늘 자상, 무균 위반 은폐 목격, 응급 개복의 빠른 착용, 착용하지 않은 이송 직원의 필드 접근

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(AORN 지침, CDC·NIOSH)에 맞는 사실만 씁니다. **수치(손씻기 시간, 장갑 교체 주기, 노출 뒤 예방약 시한 등)를 새로 쓰지 마세요.** 기관 정책·제조사 사용 설명(IFU)·직원 건강팀(occupational health) 프로토콜을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 「오염이나 장갑 손상은 바로 말하고 바로 바꾼다」, 「노출되면 먼저 씻고 바로 보고한다」가 이 주제의 핵심입니다. swap·slider·context의 정답과 why가 손상을 넘기기, 다 끝나고 바꾸기, 보고를 미루기, 은폐에 동조하기를 가르치면 안 됩니다. 노출 사고의 처치·검사·예방약 결정은 직원 건강팀과 의사가 하고, 간호사는 씻고 보고하고 절차를 시작합니다.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 이 주제는 상대가 모두 동료라서, 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요(예: 신규 간호사나 이송 직원에게 풀이 없이 쓴 전문어, 숙련된 스크럽테크에게 지나치게 풀어 쓴 말). 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 17 「Sharps injury, I'm bleeding it out under water now.」(17.4도) — CDC는 자상을 비누와 물로 씻으라고 하고, 상처를 짜내는 것이 위험을 줄인다는 근거는 없다고 합니다
  - 6 「Open me a new glove and I'll reglove closed.」, 13 「I'll open a fresh pair and you reglove closed.」 — 수술 중 장갑을 바꿀 때 폐쇄식 장갑 끼기를 쓰는지
  - 9 「Put a larger pair underneath for comfort.」, 4 「Nothing on your hands past the wrist.」 — 사실·뜻이 맞는지
  - 16·17 「source patient labs」 — 원천 환자 검사는 프로토콜과 동의 절차를 따릅니다
  - 1(상대가 순회간호사인데 가운을 입는 쪽), 19 「I'm gloved, hand me the blade.」(메스를 받는 사람은 보통 집도의) — 말하는 사람과 역할이 맞는지
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·직원 건강팀의 몫(예방약 결정, 원천 환자 검사 결정, 스크럽 참여 허가)을 스스로 하는 말을 정답으로 가르치기. 간호사는 확인하고, 알리고, 정책과 담당자에게 연결합니다.
  - 지킬 수 없는 약속, 결과 보장("감염은 안 돼요"), 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
