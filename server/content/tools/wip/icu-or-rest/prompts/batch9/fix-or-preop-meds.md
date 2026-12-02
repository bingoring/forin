당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-preop-meds
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-preop-meds`를 넣고, 다른 주제의 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-preop-meds.yaml`과 `changes-or-preop-meds.yaml`. **고치기 전에 두 파일을 `or-preop-meds.pre-fix.yaml`, `changes-or-preop-meds.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-preop-meds.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-preop-meds_data_N.yaml`에 나눠 씁니다.
- 검토 목록: `fix-or-preop-meds-A.md`(59건), `fix-or-preop-meds-B.md`(275건). 번호 체계가 목록마다 다를 수 있으니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-preop-meds_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 A 목록이 문장 en·ko를 바꾼 문장은 사본의 v46 값이 옛 문장 기준이므로, 새 문장·새 ko에 맞춰 다시 쓰세요. A 목록 §10이 그 문장을 모아 두었습니다(en이 바뀌는 8.3·14.4·18.3·10.4·17.4, ko만 바뀌는 12.2·5.2·4.0·15.4, chunks만 바뀌는 0.4·5.3·11.4·19.3·20.3·13.3). 검토 B는 A가 12.2·0.0·0.2·4.0·15.4의 ko를 고치면 오답 둘을 새 ko에 맞춰 다시 쓰라고 했습니다.
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 빈칸 정답 칸 분포(27·27·26·26)와 swap·context 정답 칸 분포(7·7·7)가 다시 몰리지 않게 하세요. slider는 A 목록이 축을 고친 결과대로 둡니다.
- 검토 B가 판단을 넘긴 것은 이렇게 정했습니다: 선택 의문문에서 보기 하나만 바꾼 오답(1.1 '어젯밤')은 통과, 빈칸 4.2·7.0 `first`·6.2 `appointment`는 그대로 둡니다.

## 할 일
- 우선순위: 비속어 조각 → 안전 → 사실 오류 → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드(문장 낱장·order)는 B, 단어·뉘앙스는 A를 따릅니다.
- **keyPhrase 문장의 en·chunks는 절대 바꾸지 마세요.** 오너 결정을 기다리고 있고(A 목록 §9의 K1 19.2, K2 19.1, K3 14.0, K4 20.2 등), 교체는 다음 단계에서 따로 합니다. KP의 ko만 고치는 것(KO1 12.2 「정신 놓지 마세요」 등)은 됩니다. KP chunks 보고(§9)도 반영하지 않습니다. order 14 줄 1·19 줄 2·20 줄 4처럼 KP 결정에 걸린 줄은 지금은 B 사본의 값을 씁니다. order 19 줄 4와 14 줄 3의 3인칭은 KP가 아니므로 B 사본대로 고친 값을 씁니다. 14.0 why(침상 번호를 환자 확인으로 정당화)는 A §10대로 고칩니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드(why·decoy·distractorsKo·blank)와 그 문장을 example로 쓰는 단어의 example·exKo를 맞추고, `changes-or-preop-meds.yaml`에 적으세요. 결정 11로 단어를 지우면(문장을 바꿔 고아가 된 단어는 word-remove) 상황마다 서로 다른 단어 8개(V3)를 확인하세요.
- decoy 기준은 브리프 그대로입니다("청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"). 기준을 넓혀 검토 B가 통과시킨 decoy를 장면과 동떨어진 말로 바꾸지 마세요(묶음 8에서 그렇게 바뀐 46개를 되돌렸습니다).
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 26문장은 그대로 둡니다. 검토 B가 오답 어미를 모두 해요체로 맞췄으니(원본은 `~답니다·~랍니다`가 오답에만 30번), 새로 쓰는 오답도 정답과 같은 어미 계열로 씁니다. A가 바꾼 문장의 오답을 새로 쓸 때 확인 대상·호출 대상·처치·시점을 바꾸지 마세요.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르는 말(상황 persona는 정본 `ROOT/../nurse/topics/or.yaml`의 persona, 읽기만), "~려고"·"~기 전에"처럼 정답에 없는 표지가 오답 쪽에 몰리는 것이 새로 생기지 않게 하세요.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5)를 다시 확인하고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-preop-meds.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-preop-meds`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-preop-meds.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider)
- **A 목록 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**과 그 문장의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
