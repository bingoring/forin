당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-positioning
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-positioning)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 이름이 비슷한 `or-position-injury` 파일도 다른 주제입니다. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-positioning.yaml`, `in-or-positioning.json`.
- 출력: `or-positioning.A.yaml`(필요하면 `changes-or-positioning.yaml`, `notes-or-positioning-A.md`도).

## 이 주제의 장면
상황 21개가 모두 수술실(OR 1: 0~5, OR 3: 6~20) 안에서 **동료와** 나누는 대화입니다. 환자·보호자와 말하는 상황은 없습니다. 학습자는 수술실 간호사입니다. 상황마다 상대(persona)는 다음과 같습니다(`in-…json`에는 persona가 없습니다).
- 순회간호사: 0·2·4·5·8·9·10·14
- 수술 테크(스크럽): 1·3·7·12
- 마취과 의사: 6·13·15·17·19
- 마취과 간호사: 11
- 외과 의사: 16 / 정형외과 의사: 20 / 이송 담당: 18
- 0~14 예방: 앙와위 정렬, 안전대 위치와 조임, 팔 받침대 외전 각도와 손바닥 방향, 발꿈치 띄우기, 체위 변경 팀 구령, 마취 유도 뒤 재확인, 복와위 준비(가슴 롤·얼굴·눈 보호), 쇄석위 다리 동시 거상과 비골신경, 측와위(겨드랑이 롤·빈백), 가파른 트렌델렌버그 미끄럼 방지와 어깨 지지대, 고체중 환자 인력·장비, 체위 변경 때 기관 튜브·라인·도뇨관 담당, 압력점 패딩, 관절 과신전 방지, 장시간 수술 재점검과 기록
- 15~20 위기: 체위 변경 직후 혈압 급강하, 장시간 쇄석위의 구획증후군 위험, 복와위 기관 튜브 이탈과 산소포화도 저하, 이동 중 낙상 위험, 팔이 받침대에서 빠져 눌린 것을 발견, 척추 손상 의심 환자의 log-roll

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(AORN 수술 체위 지침, ASA 말초신경병증 예방 실무 권고, 기관 정책)에 맞는 사실만 씁니다. **수치(각도, 시간, 거리, 재점검 간격 등)를 새로 쓰지 마세요.** 문장에 이미 있는 수치(two inches, ninety degrees, two fingers)도 why에서 근거로 풀어 쓰거나 다른 수치를 덧붙이지 마세요(같은 상황의 tagline과 keyPhrase가 서로 다른 값을 말하는 곳이 있어 검토가 원문으로 판정합니다). 기관 정책·제조사 사용 설명·팀 판단을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 이 주제의 핵심은 「체위는 팀이 함께 잡고, 정렬·압력점·신경 부위를 확인하고, 이상을 보면 바로 말하고 돕는다」입니다. 기도·기관 튜브·환기, 혈압 처치(수액·승압제 결정), 앙와위 전환 같은 기도 응급 결정은 **마취과의 몫**이고, 수술 중 다리를 내리거나 체위를 바꾸는 것은 **집도의·마취과와 함께 정하는 일**입니다. 간호사는 위험을 말하고, 확인을 요청하고, 몸을 받쳐 돕고, 도움을 부릅니다. swap·slider·context의 정답과 why가 간호사가 이런 결정을 혼자 내리거나 의사에게 처치를 지시하는 것을 옳다고 가르치면 안 됩니다.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 이 주제는 상대가 모두 동료라서, 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요(예: 환자·보호자에게 풀이 없이 쓴 전문어 「brachial plexus」「abduction」, 위기 순간에 동료에게 지나치게 풀어 쓴 말). 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 1 「The safety strap goes about two inches above the knees.」 — 같은 상황의 tagline(1.3과 같은 문자열)은 「two fingers above the knees」라 값이 서로 다름
  - 2 「Palm up, so the arm is in a neutral position.」 — 손바닥을 위로 한 자세(뒤침)를 「중립」이라 부르는 것이 맞는지
  - 4 「Let's move on my count — one, two, three.」와 4.3·4.5, 20 「Move only on my count.」와 20.5 — 구령을 누가 하는지(4는 상대 순회간호사의 tagline도 「On my count」, 20은 상대 정형외과 의사의 tagline이 「on my count」)
  - 11 「Who's securing the airway during the turn?」 — 상대가 마취과 간호사이고 tagline이 같은 질문
  - 15 「I'll grab fluids and let anesthesia know.」와 15.4(keyPhrase 아님) 「Let's tell anesthesia his pressure is dropping.」 — 상대가 마취과 의사인데 마취과를 3인칭으로 부름, 수액을 누가 정하는지
  - 16 「I'm concerned about compartment syndrome — let's lower the legs.」와 16.5(keyPhrase 아님) 「I'll lower his legs and let the team know now.」 — 수술 중 다리를 내리는 결정, 상대가 외과 의사
  - 17 「Be ready to turn him supine if we lose the airway.」와 17.5 — 앙와위 전환 결정, 상대가 마취과 의사
  - 19.4(keyPhrase 아님) 「I noticed the pressure on his arm right away.」 — 장면에서 하는 말로 어색함
  - 10.4(keyPhrase 아님) 「bariatric bed」 — 수술실에서는 수술대
  - 1.3·2.3·4.3·6.3~20.3(keyPhrase 아님) — tagline과 같은 문자열이고, 그 가운데 15.3·16.3·17.3·19.3·20.3처럼 상대(의사)가 할 말이 학습자 문장으로 들어 있음
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·마취과의 몫(기도 처치, 수액·약 결정, 수술 중 체위 변경 결정, 진단)을 스스로 하는 말을 정답으로 가르치기. 다만 위험을 알리고, 환자를 받쳐 떨어지지 않게 하고, 도움을 부르는 것은 수술팀 누구나 하는 일입니다.
  - 지킬 수 없는 약속, 결과 보장, 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기(상대가 마취과 의사인 상황에서 「anesthesia」를 3인칭으로 부르는 것 포함)
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
