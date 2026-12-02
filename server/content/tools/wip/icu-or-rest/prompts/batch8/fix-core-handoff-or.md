당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = core-handoff-or
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `core-handoff-or`를 넣고, 다른 주제의 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `core-handoff-or.yaml`과 `changes-core-handoff-or.yaml`. **고치기 전에 두 파일을 `core-handoff-or.pre-fix.yaml`, `changes-core-handoff-or.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_core-handoff-or.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_core-handoff-or_data_N.yaml`에 나눠 씁니다.
- 검토 목록: `fix-core-handoff-or-A.md`(49건), `fix-core-handoff-or-B.md`(172건). 번호 체계가 목록마다 다를 수 있으니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_core-handoff-or_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 A 목록이 문장 en·ko를 바꾼 문장(0.4·6.3·6.4·15.4·16.3과 KP ko 9곳 등)은 사본의 v46 값이 옛 문장 기준이므로, 새 문장·새 ko에 맞춰 다시 쓰세요.
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 빈칸 정답 칸 분포(27·26·26·26)와 swap·context·slider 정답 칸 분포(7·7·7)가 다시 몰리지 않게 하세요.

## 목록에 더하는 판정 (부르는 쪽 결정)
검토 B가 묶음 7과 다르게 본 세 가지를 이렇게 맞춥니다.
1. **상태 보고의 항목 바꾸기:** 7.0·7.3·11.1은 B 판정대로 통과(정답이 안심 쪽이라 오답이 잘못된 안심이 아님, 묶음 7의 「덜 안심되는 쪽으로 바꾼 것은 통과」). **3.0은 실패로 고칩니다.** `the site is marked`는 부위 표시 확인이라, 표시를 소독·사진으로 바꾼 오답 둘은 묶음 7 1.2와 같은 '확인 대상 바꾸기'입니다. 안전한 세부가 없으면 하나는 참인 사실문(예: 부위 표시를 누가·언제 하는지)으로 씁니다.
2. **decoy:** B의 기준(ko와 뜻이 갈리면 통과)에 묶음 7 기준을 더합니다. decoy를 각 청크 자리에 넣어 읽은 문장이 **그 장면에서 간호사가 맞게 할 수 있는 말(다른 정답 행동)이 되면 정답 둘**로 보고 고칩니다. 모든 decoy를 자리마다 넣어 읽어 한 번 더 판정하세요. 문법은 맞지만 그 장면에서 틀린 말이 되는 것은 통과입니다.
3. **기록 항목 바꾸기:** 묶음 7대로 안전으로 보고 B 목록 값대로 고칩니다(S5 포함).

A 목록에 없는 다음 두 곳도 고칩니다(B가 A 몫으로 넘긴 것).
- **4.3·4.4가 같은 상황 KP 4.1 `Hemoglobin and coags are within range.`과 모순됩니다**(4.3 혈색소 낮음, 4.4 응고 수치 연장). KP 4.1은 바꿀 수 없으니 비KP 4.3·4.4의 en을 4.1과 부딪히지 않는 다른 검사로 바꿉니다(예: 4.3 `Let me flag that her potassium is a little low.`, 4.4 `Her glucose came back a bit high, so I noted it.`). en·ko·chunks·words를 새로 쓰고, v46 필드 전부, 이 문장을 example로 쓰던 단어(고아가 되면 은행에서 지우고 changes에 word-remove, 새로 필요한 단어는 결정 11 범위 안에서), 상황 4의 nuance·order를 맞추세요. A 목록 §9의 4.3·4.4 KP chunks 보고는 비KP라 해당 없습니다.
- **12.3 ko** `통역사에게도 알레르기 이력이 필요하다고 알려 주세요.`는 too가 알레르기 이력에 걸리므로 `알레르기 이력도 필요하다고 통역사에게 알려 주세요.`로 고치고, 오답 둘을 새 ko 틀에 맞춥니다.

## 할 일
- 우선순위: 비속어 조각 → 안전 → 사실 오류 → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- **swap `ko` 21개(A §4-3, SW1)는 반드시 고칩니다.** 화면은 swap ko 뒤에 "— 라고 전해야 해요"를 붙여 그리므로, ko는 정답 문장(answer)의 뜻이어야 합니다.
- **keyPhrase 문장의 en·chunks는 절대 바꾸지 마세요.** 오너 결정이 이미 났고(20.1 단위 추가 등), 교체는 다음 단계(kp-2026-11-30b)에서 따로 합니다. KP의 ko만 고치는 것(KO1~KO7)은 됩니다. KP chunks 보고(§9)도 반영하지 않습니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드(why·decoy·distractorsKo·blank)와 그 문장을 example로 쓰는 단어의 example·exKo를 맞추고, `changes-core-handoff-or.yaml`에 적으세요. 결정 11로 단어를 지우면 상황마다 서로 다른 단어 8개(V3)를 확인하세요.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 복창·확인 항목, 인계 수치(약·용량·속도·시각)를 바꾸는 오답, 호출 대상을 바꾸는 오답은 새로 만들지 않습니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르는 말(상황 persona는 정본 `ROOT/../nurse/topics/or.yaml`의 persona, 읽기만), "~려고"·"~러"처럼 정답에 없는 표지가 오답 쪽에 몰리는 것이 새로 생기지 않게 하세요.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5)를 다시 확인하고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/core-handoff-or.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py core-handoff-or`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_core-handoff-or.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B·부르는 쪽 추가 각각), 건너뛴 항목과 이유, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider)
- 2번 판정으로 새로 고친 decoy 목록
- **A 목록이나 부르는 쪽 추가 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**과 그 문장의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
