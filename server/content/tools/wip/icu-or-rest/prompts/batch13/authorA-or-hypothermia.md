당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-hypothermia
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-hypothermia)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-hypothermia.yaml`, `in-or-hypothermia.json`.
- 출력: `or-hypothermia.A.yaml`(필요하면 `changes-or-hypothermia.yaml`, `notes-or-hypothermia-A.md`도).

## 이 주제의 장면
상황 21개(문장 112개 — 0~5·9는 6문장, 나머지는 5문장). 학습자는 수술실 간호사입니다. 상황마다 상대(persona)는 다음과 같습니다(`in-…json`에는 persona가 없습니다).
- **환자 1상황**: 5(수술 전 대기실 PRE-OP 1, 65세 여성, 추위를 많이 타고 떨며 불편을 호소함)
- 동료 20상황: 순회간호사 0·1·2·3·6·9·11·13·14·20 / 스크럽테크 4·7 / 소아 간호사 8 / 마취과 의사 10·12·15·16·18·19 / 회복실 간호사 17(PACU 1)
- 장소: OR 1·2·3, 5는 PRE-OP 1, 17은 PACU 1
- 0~14 예방(6~11·13은 urgent): 중심 체온 지속 감시와 하강 추세, 강제공기 가온 담요, 수액 가온기, 실내 온도, 노출 최소화, 입실 전 기저 체온(환자), 장시간 수술 대비, 세척액 가온, 소아·노인의 빠른 열손실, 대량 수혈 시 혈액 가온, 하강 추세 보고와 가온 강화, 유도 직후 열 재분포와 사전 가온, 개복 부위 열손실, 목표 체온
- 15~20 위기(20은 urgent): 저체온 응고장애로 번지는 출혈, 체온 저하와 함께 생긴 부정맥, 회복실의 심한 떨림과 산소 요구 급증, 최대로 가온해도 계속 떨어지는 체온, 심한 저체온과 서맥(심정지 위험), 가온 뒤 체온이 높이 오름

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(AORN 수술 중 저체온 예방 지침, ASPAN 주술기 정상체온 지침, 가온 장비 제조사 사용 설명서, 기관 정책)에 맞는 사실만 씁니다. **수치(체온 값, 측정·재평가 간격, 실내 온도, 가온 장비 설정값 등)를 새로 쓰지 마세요.** 문장과 tagline에 이미 있는 수치(3.4 `a couple degrees`, 6.2 `every fifteen minutes`, 11.0 `35.4`, 11.2 `ten minutes`, 14.0·14.3 `36 degrees`, tagline 15 `33`·19 `30`·20 `38.5`)도 why에서 근거로 풀어 쓰거나 다른 수치를 덧붙이지 마세요. 기관 정책·제조사 사용 설명·마취과 판단을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 이 주제의 핵심은 「체온을 계속 보고 추세를 알리며, 가온은 일찍 시작해 끊지 않고, 위기에서는 마취과에 바로 알리고 돕는다」입니다. 역할 경계는 다음과 같습니다.
  - 가온 장비(담요·수액 가온기·실내 온도)의 적용과 조절은 간호사가 제조사 사용 설명과 기관 정책대로 합니다. 강제공기 가온기는 담요 없이 호스로 바로 불지 않습니다.
  - 떨림을 줄이는 약, 혈액제제, 상급 재가온 방법, 원인 감별, 코드 지휘는 **마취과·의사의 결정**입니다. 간호사는 체온과 추세를 보고하고, 마취과에 알리고, 장비·카트를 준비하고, 처방이나 지시를 요청합니다.
  - swap·slider·context의 정답과 why가 간호사가 이런 결정을 혼자 내리거나 의사에게 처치를 지시하는 것을 옳다고 가르치면 안 됩니다.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요. 동료 상황에서는 환자에게 풀이 없이 쓴 전문어(「normothermic」「forced-air warmer」「redistribution」)나 위기 순간에 동료에게 지나치게 풀어 쓴 말이 좋습니다. 환자 상황 5에서는 환자에게 쓴 전문어가 어색한 장면이 됩니다. 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- 환자 상황 5에서는 노인을 아이 대하듯 하는 말투(honey·sweetie 같은 호칭, 지나친 큰 소리)를 정답으로 가르치지 마세요. 쉬운 말로 무엇을 하는지 알리는 것이 정답입니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 거의 모든 상황에서 tagline이 학습자의 keyPhrase를 먼저 말합니다(예: 6의 tagline 뒷부분은 6.4와 같은 말, 11은 상대 순회간호사가 학습자의 보고 11.0을 먼저 말함).
  - 0.0 「Let's monitor her core temperature continuously.」: 중심 체온 지속 감시 장비를 누가 맡는지(상대는 순회간호사)
  - 5.2 「We'll keep you warm and comfortable during surgery.」: 지킬 수 없는 약속인지 / 5.3(keyPhrase 아님) 「Your temperature looks normal right now.」: 5.0에서 재기 전에 하는 말로 읽히는지
  - 9.1 「Let's pre-warm before induction.」과 9.2(keyPhrase 아님) 「Let's pre-warm her early, well before induction.」: 거의 같은 말
  - 12: 상대 마취과 의사가 열 재분포 원리를 설명하는데 학습자 keyPhrase 12.0·12.1도 같은 원리를 설명합니다. 12.2 「Let's warm her before we go under.」는 마취되는 사람이 환자인데 「we」입니다.
  - 15.0·16.0: 학습자가 마취과 의사에게 원인을 단정합니다. 15.1·16.1·18.2·19.1: 학습자가 마취과 의사에게 처치 방향을 말합니다. 19.2 「Handle her gently — cold hearts are irritable.」는 상대(「단호히 지시한다」)가 할 말로 읽힙니다.
  - 17.1 「Let's actively warm him and consider medication.」, 17.4(keyPhrase 아님): 약은 처방이 필요합니다. 17.2 「Increase his oxygen…」는 상대 회복실 간호사에게 하는 지시입니다.
  - 20: 마취 중 38.5까지 오른 체온을 과가온으로만 다룹니다. 마취과에 알리는 단계가 있어야 하는지는 검토가 판정합니다. tagline이 학습자의 20.0·20.1을 먼저 말합니다.
  - 6.2 「I'll trend her temperature every fifteen minutes.」와 11.2 「Let's reassess in ten minutes.」의 간격, 14.0 「above 36 degrees」의 목표 표현
  - 13.2 「I'll keep the forced-air warmer maximized.」: 최대 설정이 제조사 사용 설명과 맞는지
  - ko: 「그녀」가 여러 문장에 있음(0.0·3.5·12.2), 1.0 「강제 온풍식 온풍기를 놓읍시다」, 6.2 trend를 「기록」으로 옮김, 20.3 「물러섭시다」
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·마취과의 몫(약, 혈액제제, 상급 재가온, 원인 진단, 코드 결정)을 스스로 하는 말을 정답으로 가르치기. 다만 위험을 알리고, 가온 장비를 다루고, 도움을 부르는 것은 간호사의 일입니다.
  - 지킬 수 없는 약속, 결과 보장(「아무 일 없을 거예요」), 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기(상대가 마취과 의사인 상황에서 「anesthesia」를 3인칭으로 부르는 것 포함)
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
