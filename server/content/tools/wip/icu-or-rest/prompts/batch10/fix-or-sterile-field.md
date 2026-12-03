당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-sterile-field
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-sterile-field`를 넣고, 다른 주제의 파일은 건드리지 마세요(`_edit.py`처럼 주제 이름이 없는 공용 파일도 고치지 마세요). 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-sterile-field.yaml`과 `changes-or-sterile-field.yaml`. **고치기 전에 두 파일을 `or-sterile-field.pre-fix.yaml`, `changes-or-sterile-field.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-sterile-field.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-sterile-field_data_N.yaml`에 나눠 씁니다.
- 검토 목록: `fix-or-sterile-field-A.md`(고칠 것 43건과 swap ko 3건), `fix-or-sterile-field-B.md`(199건). 번호 체계가 목록마다 다르니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-sterile-field_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 사본의 v46 값은 **옛 문장·옛 ko 기준**입니다. A 목록이 문장 en·ko를 바꾼 문장은 새 문장·새 ko에 맞춰 v46 필드를 다시 쓰세요.
  - en이 바뀌는 문장: 17.3(S1 — flash를 immediate-use sterilization으로), 16.4(S2, 약)
  - ko만 바뀌는 비keyPhrase 문장: 15.3·20.3·10.4·3.4·2.3·11.4(S4)
  - ko만 바뀌는 keyPhrase 문장: 2.2·17.0·15.0·19.1·2.0·7.2·13.2·18.1·0.4(KO1~KO9)
  - chunks만 바뀌는 비keyPhrase 문장: 1.4·7.3·19.4·2.3(S3) — decoy와 blank가 새 조각과 어긋나지 않는지만 봅니다.
  - 정답 ko를 고친 문장은 오답 둘도 새 ko의 틀에 맞춰 다시 씁니다. 지금 오답은 옛 ko의 틀(「붕괴」「깨끗하게」「소독」「…할 잠깐만 주세요」 등)을 따라 썼습니다.
- order: 검토 B가 order 17장을 고쳤습니다(특히 17은 예비 세트를 먼저 묻는 순서로 바꿈 — AORN 기준에 맞으므로 이대로 씁니다). A 목록 §10의 order 지적(4 줄 3 「accounted for」, 15·20 줄 1 ko 「붕괴」, 17 줄 1 ko 「소독」, 10 줄 4 ko 「깨끗하게」, 0 줄 3 ko)은 **B 사본의 order를 바탕으로** 그 낱말만 고치세요.
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 빈칸 정답 칸 분포(27·26·26·26)와 swap·context 정답 칸 분포가 다시 몰리지 않게 하세요. slider는 A 목록이 축을 고친 결과대로 둡니다(slider 4는 정답 칸이 둘째로 옮겨 감).

## 오너 결정 (2026-12-03, 「추천대로」)
- **keyPhrase 문장의 en·chunks는 절대 바꾸지 마세요.** 이 주제의 keyPhrase en은 모두 유지로 정해졌고, chunks 다시 자르기 11문장은 다음 단계(keyPhrase 교체)에서 따로 합니다. KP의 ko만 고치는 것(KO1~KO9)은 지금 합니다.
- 유지 결정에 붙은 조건: 2.1 `Drop it onto the sterile field without touching the edge.`를 유지하므로, 2.1 why 끝에 「무겁거나 날카로운 것은 떨어뜨리지 말고 소독간호사에게 직접 건네요.」를 보탭니다(A §9 K4).
- 다음 단계에서 정본 seed가 바뀝니다. 상황 17 tagline은 flash-sterilize → immediate-use steam sterilization, persona.sub는 0·4 → 순회간호사, 2·11·12 → 소독간호사, 10 → 방문자·견학자입니다. 새로 쓰는 오답·order 줄이 **바뀐 뒤의 상대**를 그 사람 앞에서 3인칭으로 부르지 않게 하세요(역할어를 넣지 않는 것이 가장 안전합니다).

## 할 일
- 우선순위: 비속어 조각(A W1 `chick`) → 안전(B 47건) → 사실 오류(A S1·N5) → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드(문장 낱장·order)는 B, 단어·뉘앙스는 A를 따릅니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드(why·decoy·distractorsKo·blank)와 그 문장을 example로 쓰는 단어의 example·exKo를 맞추고, `changes-or-sterile-field.yaml`에 적으세요. 결정 11로 단어를 지우면 상황마다 서로 다른 단어 8개(V3)를 확인하세요.
- decoy 기준은 브리프 그대로입니다("청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"). 기준을 넓혀 검토 B가 통과시킨 decoy를 장면과 동떨어진 말로 바꾸지 마세요.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 12문장(1.0·1.1·1.4·5.1·8.3·14.1·15.2·15.3·16.3·18.1·20.0·20.4)은 그대로 둡니다. 새로 쓰는 오답도 정답과 같은 어미 계열로 쓰고, 오답에만 나오는 어미나 표지(`~답니다`·`~편이에요`·`~려고`·`~한 뒤`)를 만들지 마세요. 확인 대상·호출 대상·처치·시점을 바꾸는 오답, 오염 범위나 멈춤 조건을 좁히는 오답은 쓰지 마세요.
- 검토 B는 새 decoy·빈칸 오답을 「같은 분야지만 넣어 읽으면 뜻이 안 통하는」 말로 골랐다고 적었습니다. 더 가까운 말이 있으면 바꿔도 되지만, 넣어 읽어 위험한 조립이나 정답 둘이 되지 않는지, W18(같은 값 3회 이하)에 걸리지 않는지 확인하세요.
- 이 주제는 W19(오답 ko 어간 되풀이)가 가장 강한 제약입니다. 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5)를 다시 확인하고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-sterile-field.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-sterile-field`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-sterile-field.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider)
- **A 목록 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**과 그 문장의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
- B 사본과 다르게 넣은 값(order 줄 포함)과 그 이유
