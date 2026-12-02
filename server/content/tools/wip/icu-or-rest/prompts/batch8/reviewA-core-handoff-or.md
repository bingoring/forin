당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7과 기계적 전수 확인 전부, 그리고 v46 절 7번(context·swap ko)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = core-handoff-or
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `core-handoff-or`와 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `core-handoff-or.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-core-handoff-or.yaml`, `changes-core-handoff-or.yaml`(49건), `in-core-handoff-or.json`, 저작자 메모 `notes-core-handoff-or-A.md`·`notes-core-handoff-or-B.md`.
- 이 주제는 수술 전후 인계 21상황입니다(병동→수술실, 마취팀, OR→PACU, PACU→병동, 응급 이송, 위기 폐쇄 루프 등). 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: core-handoff-or`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적("line up our stories"의 입을 맞춘다는 어감, 위기 인계의 "skip the rest", 누구에게 전화하는지 빠진 "call and fill the gap", "thirty minutes ago" 대신 시각, w-bleeding 품사, w-pressure·w-bp ko 겹침, "I'll stay until you're comfortable" 약속, 17.3 ko "다르게" 반복, 18.0·18.3 ko 같음 등)을 하나씩 판정하세요.
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - ICU 인계 주제(core-handoff-icu)에서 바꾼 것: 영상은 오더된 사실로 말하기("A repeat chest X-ray was ordered to rule out a pneumothorax."), 승압제 시작은 "per the order", "two-hourly neuro check" → "neuro checks every two hours", "If two go off at once" → "If two of them crash at once".
  - 간호사가 의사나 마취과의 몫(진단, 처치 결정, 오더, 약 조절 결정)을 스스로 정하는 말은 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-safety-or "ask anesthesia to lower the oxygen", "ask for an X-ray", or-bleeding의 승압제는 마취과 몫).
  - 대량수혈 프로토콜은 간호사가 발동하지 않고 혈액은행에 전화하는 꼴로 바꿨습니다.
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(core-safety-or "We shouldn't close until it's found or the X-ray is clear.").
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(core-safety-or "Let's take thirty seconds…" → "Let's take a moment…").
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-core-handoff-or-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 7의 `fix-core-safety-or-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 보고만 합니다.

## 결과
- `fix-core-handoff-or-A.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-A.md`와 같은 절 구성(점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정, B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함)을 한국어로 구조화해서.
