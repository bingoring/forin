당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-induction-airway
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-induction-airway)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-induction-airway.yaml`, `in-or-induction-airway.json`.
- 출력: `or-induction-airway.A.yaml`(필요하면 `changes-or-induction-airway.yaml`, `notes-or-induction-airway-A.md`도).

## 이 주제의 장면
상황 21개(문장 126개 — 모두 6문장). 학습자는 수술실 간호사(순회간호사)입니다. 상황마다 상대(persona)는 다음과 같습니다(`in-…json`에는 persona가 없습니다).
- **환자 2상황**: 0(유도 전 모니터 부착, 55세 여성, 긴장했지만 협조적), 1(사전 산소화 보조, 62세 남성, 순응적이지만 불안함)
- 동료 19상황: 마취과 의사 2~10·13~20 / CRNA(마취 전문 간호사) 11·12
- 장소: 0~5는 OR 1, 6~20은 OR 2
- 일상(0~5·11·12): 모니터 부착, 사전 산소화, 삽관 기구 준비, 흡인기 준비, 유도 약물 이중 확인, 삽관 후 위치 확인, 기도 확보 자세(sniffing position), 튜브 고정·커프 확인
- 긴급(6~10·13·14): RSI 윤상연골 압박, 흡인 위험(위가 찬) 환자 유도, 마스크 환기 보조, 삽관 재시도 준비, 유도 중 저혈압, 소아 흡입 유도, 후두마스크 대안 준비
- 위기(15~20): 삽관 실패와 저산소, 흡인(aspiration) 발생, 유도 중 아나필락시스, 후두경련, 산소포화도 급강하, 외과적 기도 준비

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(ASA 어려운 기도 지침, AORN 주술기 간호 실무, 장비 제조사 사용 설명, 기관 정책)에 맞는 사실만 씁니다. **수치(튜브 크기·깊이, 커프 압력 범위, 약 용량, 윤상연골 압박의 힘, 산소포화도 기준, 사전 산소화 시간 등)를 새로 쓰지 마세요.** 문장과 tagline에 이미 있는 수치(12.0·12.3·tagline 12 `twenty-two`, 10.2 `every minute`, 18.2·19.0·tagline 19 `one hundred percent`)도 why에서 근거로 풀어 쓰거나 다른 수치를 덧붙이지 마세요. 마취과 판단과 기관 정책을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 이 주제의 핵심은 「유도 전에 기도 장비·흡인·약을 준비해 확인하고, 마취과 의사의 지시에 맞춰 손을 보태며, 위기에서는 도움을 부르고 장비를 가져온다」입니다. 역할 경계는 다음과 같습니다.
  - 유도 약물·근이완제·승압제·에피네프린의 선택·용량·투여, 기도 계획(삽관·후두마스크·외과적 기도로의 전환), 튜브 깊이 판단, 산소 농도와 환기 설정, 원인 진단, 위기 지휘는 **마취과·의사의 결정**입니다.
  - 간호사는 장비·흡인기·카트를 준비해 확인하고, 약을 함께 복창해 이중 확인하고, 지시에 따라 윤상연골 압박·턱 들기·마스크 밀착 보조·자세 잡기를 하고, 활력징후를 보고하고, 도움과 외과의를 부릅니다.
  - swap·slider·context의 정답과 why가 간호사가 이런 결정을 혼자 내리거나 의사에게 처치를 지시하는 것을 옳다고 가르치면 안 됩니다.
  - 윤상연골 압박(6·7)은 지금도 쓰이지만 효과에 논란이 있습니다. why에서 흡인을 막는다고 단정하지 말고, 마취과 의사의 지시대로 누르고 놓는다는 쪽으로 씁니다.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요. 동료 상황에서는 환자에게 풀이 없이 쓴 전문어(「preoxygenation」「laryngospasm」「cricoid」)나 위기 순간에 동료에게 지나치게 풀어 쓴 말이 좋습니다. 환자 상황 0·1에서는 환자에게 쓴 전문어가 어색한 장면이 됩니다. 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- 환자 상황 0·1에서는 쉬운 말로 무엇을 하는지, 무엇을 느낄지 알리는 것이 정답입니다. 지킬 수 없는 약속이나 결과 보장(「깨어나시면 다 끝나 있을 거예요」 같은 말)을 정답으로 가르치지 마세요.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - tagline: 0·1의 tagline은 학습자(간호사)가 환자에게 하는 말인데 상대가 환자입니다. 2의 tagline 뒷부분 「what size ET tube do you want for him?」은 마취과 의사가 간호사에게 튜브 크기를 고르라고 묻는 꼴이라 학습자의 2.1과 방향이 뒤집혀 있습니다. 8·10·15·16·17·19·20의 tagline은 학습자 문장(8.3·10.3·10.4·15.3·16.3·17.3·17.4·19.3·20.3)과 거의 같은 말입니다.
  - 「drawn up」 꼴: 4.0 「Propofol is drawn up and labeled.」, 10.1 「Phenylephrine is drawn up and ready.」, 18.1 「Succinylcholine is drawn up and ready.」. 18.1은 **오너 결정으로 유지**합니다(묶음 9 — 상대 마취과 의사가 바로 앞에서 요청한 약을 준비했다는 수동 보고). 4.0·10.1이 같은 경우인지(상대가 요청했는지, 유도 약물을 누가 준비하는지)는 검토가 판정합니다.
  - 간호사가 정하거나 투여하는 말: 17.0 「Stopping the suspected agent immediately.」, 17.5 「Epinephrine is going in now.」, 18.4 「Give me a second and the succinylcholine will be in.」, 18.2 「Increasing oxygen to one hundred percent.」, 15.4 「…so we move to plan B.」, 20.4 「Everyone, this is a surgical airway now.」, 12.3 「Twenty-two at the lip looks right for him.」, 7.3 「…we skip the mask and go straight to the tube.」, 13.4 「It's okay for his mom to stay right beside him.」
  - 마취과 의사에게 처치 방향을 말하는 말: 5.2·8.2·9.2·10.5·15.1. 10.4 「I may need a vasopressor if this doesn't come up.」는 상대의 말(tagline 10)입니다.
  - 위기에서 미루는 말: 19.2 「Calling for help if he doesn't come up quickly.」(산소포화도가 빠르게 떨어지는 장면에서 조건을 붙인 호출), 15.5 「I'm getting the crash cart just in case.」(환자 머리맡을 비우는지)
  - 약속·결과 예측: 1.3 「…in just a minute.」, 1.4 「When you wake up, it will all be over.」, 18.5 「Sats should come back up once this hits.」, 9.5 「Take a breath — we've got time to reset.」(삽관 실패 중 마취과 의사에게)
  - 18.0 「Applying positive pressure with a tight seal.」: 상대가 tagline에서 양압 환기를 직접 요청하는 장면입니다(묶음 9 special-age 16.0은 요청 없이 맡아서 바꿨습니다). 요청 여부로 따로 판정합니다.
  - 어색한 문장: 4.3 「Once these go in, he'll be asleep in seconds.」(마취과 의사에게 하는 설명), 4.5 「I won't say anything about him once he's under.」, 5.3·5.4(위치 확인 장면의 목소리 낮추기), 19.4 「Everything looks fine, so let's check the circuit.」(포화도가 떨어지는데 「다 괜찮아 보이니」)
  - ko: 10.1·18.1 「준비됐고 뽑아 뒀어요」(순서), 16.1 「…없애 볼게요」, 2.2 「예비 물품」
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·마취과의 몫(약, 기도 계획, 원인 진단, 위기 결정)을 스스로 하는 말을 정답으로 가르치기. 다만 위험을 알리고, 장비를 준비하고, 지시에 따라 손을 보태고, 도움을 부르는 것은 간호사의 일입니다.
  - 지킬 수 없는 약속, 결과 보장(「아무 일 없을 거예요」), 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기(상대가 마취과 의사·CRNA인 상황에서 「anesthesia」를 3인칭으로 부르는 것 포함)
  - 이미 곁에 있는 상대에게 「와 달라」고 하기(묶음 13 hypothermia 19)
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
