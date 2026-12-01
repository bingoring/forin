당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-preop-anxiety
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-preop-anxiety)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-preop-anxiety.yaml`, `in-or-preop-anxiety.json`. 이 주제의 상황 21개는 모두 수술 전 대기실에서 불안한 환자(소아 1상황 포함)와 나누는 대화입니다. 공황, 수술 거부, 자해 위험 표현, 과호흡, 유도 중 저항, 나쁜 예후로 인한 절망 같은 위기 장면도 있습니다.
- 출력: `or-preop-anxiety.A.yaml`(필요하면 `changes-or-preop-anxiety.yaml`, `notes-or-preop-anxiety-A.md`도).

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행에 맞는 사실만 씁니다. 확신이 없는 수치는 쓰지 마세요. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속(단정적인 위로, 결과 보장, 시간 약속 등)이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- 환자와 나누는 대화이므로 뉘앙스(swap·slider·context의 정답과 why)에서 다음을 피하세요. 지난 OR 묶음 검토 A에서 되풀이해 나온 것입니다.
  - 간호사가 의사나 마취과의 몫(진단, 마취·수술 위험 설명, 예후 고지, 처치 결정)을 스스로 하는 말을 정답으로 가르치기
  - 지킬 수 없는 약속, 결과 보장("아무 일 없을 거예요"), 시간 약속
  - 자해 위험 표현에 비밀을 약속하거나 환자 곁을 떠나는 말을 정답으로 가르치기
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)도 한 줄로 덧붙이세요.
