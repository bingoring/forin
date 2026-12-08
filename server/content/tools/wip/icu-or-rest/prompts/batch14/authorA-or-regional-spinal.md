당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-regional-spinal
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-regional-spinal)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-regional-spinal.yaml`, `in-or-regional-spinal.json`.
- 출력: `or-regional-spinal.A.yaml`(필요하면 `changes-or-regional-spinal.yaml`, `notes-or-regional-spinal-A.md`도).

## 이 주제의 장면
상황 21개(문장 106개 — 0은 6문장, 나머지는 5문장). 학습자는 수술실 간호사입니다. **이 주제는 환자와 나누는 대화가 대부분입니다.** 상황마다 상대(persona)는 다음과 같습니다(`in-…json`에는 persona가 없습니다).
- **환자 14상황**: 0(43세 여성, 척추마취 체위, 겁이 많음), 1(54세 남성, 무균 준비 중 차가움을 물음), 2(51세 여성, 블록 레벨 확인), 3(62세 남성, 모니터 소리를 걱정함), 4(36세 여성, 깨어 있는 수술이 처음), 6(57세 남성, 블록 레벨 상승·가슴 답답함), 8(45세 여성, 부위마취가 덜 되어 날카로운 통증), 9(38세 남성, 시술 중 다리로 찌릿한 감각), 10(63세 여성, 회복실 배뇨 지연), 12(32세 여성, 척추마취 후 두통 걱정), 13(56세 남성, 진정 병용으로 졸림), 14(64세 남성, 말초신경블록 부위 확인), 18(53세 여성, 회복실에서 다리 감각 저하와 등 통증 악화), 20(41세 남성, 블록 실패로 전신마취 전환)
- 동료 7상황: 마취과 의사 5·7·11·15·16·17·19
- 장소: OR 6, 10·18은 PACU(회복실)
- 일상 0~5·10·12·13·14, 긴급 6~9·11·20, 위기 15~19(국소마취제 확인, 교감차단 저혈압·서맥, 항응고 환자의 척추혈종 위험, 전척수마취 호흡마비, 국소마취제 전신독성(LAST), 급성 서맥, 척추혈종 신경 악화, 경련)

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(ASRA 지침, AORN 주술기 간호 실무, Joint Commission Universal Protocol, 기관 정책)에 맞는 사실만 씁니다. **수치(블록 레벨, 항응고제 중단 간격, 약 용량, 지질 유제 용량, 활력징후 기준 등)를 새로 쓰지 마세요.** 문장과 tagline에 이미 있는 수치(5.1·tagline 5 `0.5 percent`, 17.0·17.3·tagline 17 `30s`)도 why에서 근거로 풀어 쓰거나 다른 수치를 덧붙이지 마세요. 마취과 판단과 기관 정책을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 이 주제의 핵심은 「블록 전에 약·부위·항응고를 함께 확인하고, 체위를 잡아 주며 무엇을 느낄지 쉬운 말로 알리고, 블록 레벨·호흡·활력을 감시하다가 이상(레벨 상승, 저혈압·서맥, 날카로운 통증·전기 감각, 이명·근육 떨림, 경련, 다리 감각 저하)이 보이면 바로 알리고 돕는다」입니다. 역할 경계는 다음과 같습니다.
  - 블록 시행, 국소마취제와 용량, 블록 레벨 판정과 추가 마취, 승압제·아트로핀·지질 유제·항경련제의 결정과 투여, 기도 계획, 전신마취 전환과 그 설명·동의, 시술 부위 표시(시술하는 사람이 함)는 **마취과·의사의 몫**입니다.
  - 간호사는 체위를 잡고 지지하고, 환자에게 감각과 절차를 쉬운 말로 알리고, 호흡·의식·활력을 감시해 보고하고, 약 확인에 함께하고, 장비·흡인기·카트를 준비하고, 도움을 부르고, 회복실에서 방광 스캔(기관 프로토콜)과 신경 상태 사정을 하고 바로 보고합니다.
  - swap·slider·context의 정답과 why가 간호사가 이런 결정을 혼자 내리거나 의사에게 처치를 지시하는 것을 옳다고 가르치면 안 됩니다.
  - 척추마취 후 두통·요저류·척추혈종·LAST의 why는 확실한 사실만 씁니다. 수분 섭취나 안정이 두통을 막는다고 단정하지 마세요(12.2는 검토가 판정합니다).
- **환자 상황(14개) 조항(묶음 9·13에서 가져옴):**
  - 쉬운 말로 무엇을 하는지, 무엇을 느낄지 알리는 것이 정답입니다. 환자에게 쓴 전문어(「dermatome」「sympathetic block」「PDPH」「neuraxial」)가 context의 어색한 장면이 됩니다.
  - 지킬 수 없는 약속과 결과 보장(「전혀 아프지 않을 거예요」「아무 일 없을 거예요」), 시간 약속, 확인하기 전에 주는 안심(「그 소리는 아무것도 아니에요」 「가득 찬 느낌은 정상이에요」)을 정답으로 가르치지 마세요.
  - 노인(3·10·14·18)을 아이 대하듯 하는 말투(honey·sweetie 같은 호칭, 지나친 큰 소리)를 정답으로 가르치지 마세요.
  - 환자가 증상(가슴 답답함, 날카로운 통증, 찌릿한 감각, 다리 감각 저하, 등 통증)을 말하면 사정하고 알리는 것이 정답입니다. 안심만 시키고 넘어가는 말은 정답이 아닙니다.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요. 동료 상황에서는 위기 순간에 동료에게 지나치게 풀어 쓴 말이나 환자 앞에서 쓴 전문어가 좋습니다. 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 동료 상황 5·7·11·15·16·17·19: tagline이 학습자의 첫 keyPhrase와 거의 같은 말입니다(5 → 5.0·5.1, 7 → 7.0·7.3, 11 → 11.0~11.2, 15 → 15.0·15.3, 16 → 16.0·16.3, 17 → 17.0·17.3, 19 → 19.0·19.3). 여러 keyPhrase가 상대 마취과 의사의 지시로 읽힙니다: 7.1 「Let's give fluids and have ephedrine ready.」, 15.2 「Push fluids and pressors — I'll call for help.」, 16.1 「Let's stop the injection and get the lipid emulsion.」, 16.2 「Call for help and prepare for possible seizures.」, 17.1 「Let's give atropine now and get the crash cart.」, 17.2 「Be ready for pacing if she doesn't respond.」, 19.1 「Get suction and oxygen ready.」, 19.2 「I'll draw up a benzodiazepine — call for help.」. 11.1 「Neuraxial anesthesia raises the risk of spinal hematoma.」는 학습자가 마취과 의사에게 원리를 설명합니다.
  - 시술한 마취과 의사가 곁에 있을 수 있는 장면의 알리기: 6.2 「I'm letting anesthesia know right away.」, 9.2 「I'm letting the anesthesiologist know immediately.」, 9.4 「I'll go let anesthesia know right away.」(환자 곁을 떠남). 6·9는 OR 6에서 블록 중이거나 직후입니다. 회복실 10·18은 다릅니다.
  - 간호사가 정하거나 하는 말: 2.2 「That level looks just right for your surgery.」(블록 레벨 판정), 8.4 「…I'll add more coverage now.」, 14.2 「I'll mark it and verify with the team.」(부위 표시는 시술자 몫), 20.1 「For your comfort and safety, we'll switch to general anesthesia.」(전환 결정과 설명), 1.0·1.2(척추마취 등 소독을 누가 하는지)
  - 약속·잘못된 안심: 4.1 「You won't feel pain, just some pressure at times.」, 20.2 「You'll be fully asleep and won't feel anything.」, 3.0·3.3(확인 전에 삐 소리를 「모니터일 뿐」), 10.3 「It's normal to feel full after a spinal.」
  - 사실: 12.2 「Staying hydrated and resting can help.」(두통 예방 근거), 1.1 「You'll feel cold and some pressure, but no cutting.」
  - 부위 확인: tagline 14에서 환자가 먼저 「오른쪽 어깨」를 말합니다. 14.0 「Let's confirm together — which side are we blocking?」(환자에게 「우리가 어느 쪽을 블록하나요」), 14.1 「The right shoulder, matching your surgical site?」(답을 넣어 묻는 질문)
  - tagline 2·9·18: 환자가 이미 말한 증상을 학습자가 「말씀해 주세요」로 다시 묻는 꼴(2.0·9.0·18.0)
  - ko: 0.2 「…안정감을 느끼실 거예요」, 11.1·11.3·20.1·20.3의 합쇼체, 16.0 「씰룩거림」, 17.1·17.4 「크래시 카트」(다른 주제는 「응급 카트」)
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·마취과의 몫(약, 추가 마취, 블록 판정, 전환 결정, 위기 결정)을 스스로 하는 말을 정답으로 가르치기. 다만 위험을 알리고, 체위를 지지하고, 장비를 준비하고, 도움을 부르는 것은 간호사의 일입니다.
  - 지킬 수 없는 약속, 결과 보장, 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기(상대가 마취과 의사인 동료 상황에서 「anesthesia」를 3인칭으로 부르는 것 포함. 환자에게 「마취과에 알릴게요」라고 하는 것은 괜찮습니다)
  - 이미 곁에 있는 상대에게 「와 달라」고 하기(묶음 13 hypothermia 19)
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
