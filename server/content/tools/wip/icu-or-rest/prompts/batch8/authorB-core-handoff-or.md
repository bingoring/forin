당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **B — 문장 낱장·순서**를 맡습니다. 그 절이 가리키는 "v46 보강" 절 항목과 `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절 전부를 먼저 읽으세요. TASK.md B 절의 실패 목록은 마지막 단락(2026-11-24 "확인·위기 문장의 오답 모양")까지 모두 읽습니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = core-handoff-or
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(core-handoff-or)과 B를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-core-handoff-or.yaml`, `in-core-handoff-or.json`. 이 주제의 상황 21개는 모두 동료(colleague) 간 인계 장면입니다.
- 출력: `core-handoff-or.B.yaml`(필요하면 `notes-core-handoff-or-B.md`도).

## 지킬 것
- 안전 시험을 특히 지키세요. 오답이 그 순간 정답 행동 대신 다른 일을 하게 만들면 안 되고(처치 지연), 호출 대상·확인 주체·확인 위치·용량·약·시점을 바꾸면 안 됩니다. 지시·처치 동사는 오답에도 남깁니다. 응급 문장일수록 조심하세요. 인계 주제이므로 복창(read-back)·확인 문장이 많습니다. 확인 대상이나 복창 항목만 바꾼 오답은 실패입니다.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다(TASK.md B 절 마지막 단락).
- "~려고"를 오답 쪽에만 몰아 쓰지 마세요(TASK.md B 절). 대화 상대를 그 사람 앞에서 3인칭으로 부르는 오답이나 order 줄도 쓰지 마세요.
- 주제 단위 경고 W18~W21(같은 decoy·빈칸 오답 4번 이상, 오답 ko 어간 되풀이, 확인을 뒤집는 빈칸 오답)도 0건이 목표입니다.
- **빈칸 정답 위치를 고르게 나눕니다.** 앱은 빈칸 보기를 적힌 순서대로 보여 주므로, `blank.options` 네 칸 가운데 정답이 놓이는 칸을 주제 전체에서 대략 4분의 1씩 나누세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- keyPhrase 문장의 en·ko·chunks는 바꾸지 않습니다. 문장이 이상하면 notes에 적으세요.

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 빈칸 정답 위치 분포와 되풀이 빈도표 상위 5개도 덧붙이세요.
