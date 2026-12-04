당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-scrub-gowning
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-scrub-gowning`와 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `or-scrub-gowning.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-or-scrub-gowning.yaml`, `changes-or-scrub-gowning.yaml`(69건), `in-or-scrub-gowning.json`, 저작자 메모 `notes-or-scrub-gowning-A.md`·`notes-or-scrub-gowning-B.md`.
- 이 주제는 스크럽 싱크·탈의실·수술실에서 동료와 나누는 21상황입니다(환자·보호자 상황 없음). 상대는 스크럽테크, 순회간호사, 신규 간호사, 이송 직원 가운데 하나입니다. 0~5 준비 절차(외과적 손씻기, 가운 입혀 주기, 폐쇄식 장갑, 손 말리기, 장신구·손톱, 두 번째 사람 장갑 끼워 주기), 6~14 착용 중 문제(장갑 흠집, 손씻기 다시 하기, 소매 오염, 이중 장갑, 라텍스 대체, 맨팔이 필드를 넘음, 손 상처·피부염, 긴 수술 장갑 교체, 맞지 않는 가운), 15~20 위기·압력(수술 중 장갑 찢어짐, 눈에 혈액이 튐, 오염된 바늘 자상, 은폐 목격, 응급 개복의 빠른 착용, 이송 직원의 필드 접근)입니다. 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-scrub-gowning`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
- 이 주제에서 특히 볼 것: 손씻기·손 말리기·가운·장갑 착용 절차의 사실(AORN 지침 — 수술 중 장갑 교체에 폐쇄식 장갑을 쓰는지, 이중 장갑 안쪽 장갑의 크기, 장신구·손톱 범위), 노출 사고 처치(CDC·NIOSH — 자상은 비누와 물로 씻고 짜내는 것이 위험을 줄인다는 근거가 없음, 눈은 물·생리식염수로 세척, 바로 보고), 원천 환자 검사와 노출 후 예방약은 직원 건강팀·의사의 몫, 손 상처로 스크럽에 들어갈지는 정책·담당자 판단, 장갑 손상·오염을 넘기기·미루기·은폐 동조를 정답으로 가르치는 곳, context 어색한 장면이 같은 말을 듣는 사람(신규 간호사·이송 직원 등)에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** AORN 지침(멸균 기법·손 위생·가운과 장갑), CDC·NIOSH(혈액 노출 후 처치), CDC(중심정맥관 최대멸균장벽) 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. AORN 원문이 유료라 공개 요약만 볼 수 있으면 확인 수준을 그대로 적습니다. 확인하지 못한 것을 사실 오류로 단정하지 마세요.
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 상황 1(상대 persona가 순회간호사인데 가운을 입는 쪽), 상황 19 「I'm gloved, hand me the blade.」(메스를 받는 사람은 보통 집도의·조수)입니다.
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - 간호사가 의사나 마취과의 몫(진단, 마취·수술 위험 설명, 예후나 나쁜 소식 고지, 처치 결정, 오더, 약 조절 결정)을 하는 말은 집도의·마취과에게 연결하거나 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-family-or 15·16·20, core-language-or의 설명 주체, core-safety-or "ask anesthesia to lower the oxygen"·"ask for an X-ray", or-bleeding의 승압제는 마취과 몫, or-preop-anxiety "Your anesthesia team can explain how they keep you safe.").
  - 대량수혈 프로토콜은 간호사가 발동하지 않고 혈액은행에 전화하는 꼴로 바꿨습니다.
  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(ER 「…flushing your line」 → 「…switching your line to plain saline」, 수막구균혈증 airborne → droplet). 노출 사고 처치(자상을 짜내기)와 장갑 교체 기법 문장은 원문 대조 결과에 따라 권하세요. 같은 상황의 keyPhrase가 아닌 문장(예: 17.4)도 같은 사실이면 고칠 것에 넣습니다.
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(core-safety-or "We shouldn't close until it's found or the X-ray is clear.").
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(core-safety-or "Let's take thirty seconds…" → "Let's take a moment…", or-preop-anxiety 7.2 "ensure" 빼기).
  - 단정적인 위로와 결과 보장, 지킬 수 없는 비밀 약속은 바꿨습니다(ER 결정).
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-or-scrub-gowning-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 7의 `fix-core-safety-or-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 보고만 합니다.

## 결과
- `fix-or-scrub-gowning-A.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-A.md`와 같은 절 구성(점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정, B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함)을 한국어로 구조화해서.
