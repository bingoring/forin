당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-preop-anxiety
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-preop-anxiety`를 넣고, 다른 주제의 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-preop-anxiety.yaml`과 `changes-or-preop-anxiety.yaml`. **고치기 전에 두 파일을 `or-preop-anxiety.pre-fix.yaml`, `changes-or-preop-anxiety.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-preop-anxiety.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-preop-anxiety_data_N.yaml`에 나눠 씁니다.
- 검토 목록: `fix-or-preop-anxiety-A.md`(67건), `fix-or-preop-anxiety-B.md`(124건). 번호 체계가 목록마다 다를 수 있으니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-preop-anxiety_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 A 목록이 문장 en·ko를 바꾼 문장은 사본의 v46 값이 옛 문장 기준이므로, 새 문장에 맞춰 다시 쓰세요.
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 정답 칸 분포(28·27·27·27)와 swap·context·slider 정답 칸 분포(7·7·7)가 다시 몰리지 않게 하세요.

## 할 일
- 우선순위: 비속어 조각 → 안전 → 사실 오류 → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- **keyPhrase 문장의 en·chunks는 절대 바꾸지 마세요**(오너 결정 대기: A 목록 §9의 K1 7.1, K2 7.2, K3 4.2 등). ko만 고치는 것(KO1~KO7)은 됩니다. keyPhrase chunks 보고(§9)도 반영하지 않습니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드(why·decoy·distractorsKo·blank)와 그 문장을 example로 쓰는 단어의 example·exKo를 맞추고, `changes-or-preop-anxiety.yaml`에 적으세요. 결정 11로 단어를 지우면 상황마다 서로 다른 단어 8개(V3)를 확인하세요.
- 검토 B가 판단을 넘긴 13.0 빈칸(`interpreter`에 umbrella·ice pack·extra chair)은 이렇게 정했습니다. 사람으로 바꾸면 부를 사람이 바뀌고 물건·앱으로 바꾸면 통역사를 대신하는 말이 되므로, **빈칸을 `interpreter`가 아닌 다른 낱말(예: `clearly`, 같은 품사의 틀린 부사 셋)로 옮기세요.** 정답 칸 자리는 지금처럼 넷째 칸에 둡니다.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 검토 B가 둘 다 사실문으로 둔 7문장(7.4·16.3·16.4·17.1·17.2·17.3·18.3)은 그대로 둡니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르는 말, "~려고" 쏠림이 새로 생기지 않게 하세요.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5)를 다시 확인하고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-preop-anxiety.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-preop-anxiety`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-preop-anxiety.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider)
- **A 목록 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
