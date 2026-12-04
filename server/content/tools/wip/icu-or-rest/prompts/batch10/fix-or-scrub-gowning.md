당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-scrub-gowning
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-scrub-gowning`을 넣고, 다른 주제의 파일은 건드리지 마세요(`_edit.py`처럼 주제 이름이 없는 공용 파일도 고치지 마세요). 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-scrub-gowning.yaml`과 `changes-or-scrub-gowning.yaml`. **고치기 전에 두 파일을 `or-scrub-gowning.pre-fix.yaml`, `changes-or-scrub-gowning.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-scrub-gowning.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-scrub-gowning_data_N.yaml`에 나눠 씁니다.
- 검토 목록: `fix-or-scrub-gowning-A.md`(고칠 것 46건), `fix-or-scrub-gowning-B.md`(202건). 번호 체계가 목록마다 다르니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-scrub-gowning_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 사본의 v46 값은 **옛 문장·옛 ko 기준**입니다. 이번 단계에서 A 목록이 문장 en·ko를 바꾸는 문장은 새 문장·새 ko에 맞춰 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 다시 쓰세요.
  - en이 바뀌는 비keyPhrase 문장: 17.4(S1, 짜내기 → 비누와 물로 씻기), 14.0·14.4(S2, 가운 등을 멸균이라 하지 않게), 6.0·6.4·15.0(S3, break scrub → 물러나기), 12.4(S4, 덮으면 된다 → 규정에 따라), 5.4(S5)
  - chunks만 바뀌는 비keyPhrase 문장: 2.0·8.0·18.0·18.4(S6) — decoy와 blank가 새 조각과 어긋나지 않는지 봅니다.
  - ko만 바뀌는 keyPhrase 문장: 15.3(KO1, 비KP 15.4와 order 15 줄 4도), 16.2(KO2, order 16의 「공여」도), 4.3(KO4), 11.3(KO5), 20.2(KO6, 비KP 20.4도). **KO3(17.3)은 건너뜁니다** — 17.3은 다음 단계에서 문장이 통째로 바뀝니다.
  - 정답 ko를 고친 문장은 오답 둘도 새 ko의 틀에 맞춰 다시 씁니다. 지금 오답에는 옛 틀(「공여」「당신」「스크럽을 중단」「뒤쪽 멸균」「위반」 등)이 남아 있습니다.
- order: 검토 B가 order 14장을 고쳤습니다. A 목록의 order 지적(15 줄 1 「breaking scrub」 → 「stepping back」, 12 줄 4와 why(S4), 17 줄 1(S1), 15 줄 4·16의 ko)은 **B 사본의 order를 바탕으로** 그 부분만 고치세요. 다음 단계(keyPhrase 교체)에서 바뀌는 order 줄(6 줄 2, 13 줄 3, 15 줄 2·3, 17 줄 3, 19 줄 3)은 지금은 B 사본 값으로 둡니다.
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 빈칸 정답 칸 분포(26·27·26·26)와 swap·context 정답 칸 분포가 다시 몰리지 않게 하세요. slider는 A 목록이 고친 결과대로 둡니다.

## 오너 결정 (2026-12-03, 「추천대로」)
- **keyPhrase 문장의 en·chunks는 절대 바꾸지 마세요.** 바꾸기로 정해진 7문장(17.1·6.2·13.2·12.2·17.3·15.2·19.3)과 chunks 다시 자르기 12문장은 다음 단계(keyPhrase 교체)에서 따로 합니다. 이 7문장의 v46 필드도 다음 단계에서 새로 쓰므로, 지금은 B 사본 값을 넣고 더 손대지 마세요. KP의 ko만 고치는 것(KO1·KO2·KO4~KO6)은 지금 합니다.
- 다음 단계에서 정본 seed가 바뀝니다(값은 A 목록 §9-1). 상대(persona)는 다음과 같이 바뀝니다.
  - 학습자 역할이 뒤집히는 상황: 1 → 가운을 입는 스크럽테크(학습자는 순회간호사), 2·3 → 신규 스크럽테크(학습자가 안내), 5 → 이미 장갑을 낀 스크럽테크(학습자가 장갑을 받는 쪽), 12 → 손에 상처가 있는 스크럽테크
  - persona가 바뀌는 상황: 6·15·16·17·19 → 순회간호사, 7 → 서두르는 동료
  - 새로 쓰는 오답·order 줄이 **바뀐 뒤의 상대**를 그 사람 앞에서 3인칭으로 부르거나, 바뀐 역할과 거꾸로 말하지 않게 하세요(역할어를 넣지 않는 것이 가장 안전합니다).

## 할 일
- 우선순위: 불쾌한 조각(A W1~W4: `nipple`·`chick`·`wine`·`hemp`·`alcoholic`·`gin`·`lager` 등) → 안전(B 40건) → 사실·범위(A S1~S4·N6·N7) → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드(문장 낱장·order)는 B, 단어·뉘앙스는 A를 따릅니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드와 그 문장을 example로 쓰는 단어의 example·exKo를 맞추고, `changes-or-scrub-gowning.yaml`에 적으세요(A 목록 §5의 연쇄: w-break 예문을 18.3으로, w-feel·w-nick·w-get·w-retractor·w-too·w-small·w-wrap·w-fully 등). S1로 17.4에서 w-bleed가 빠져도 17.1에 남으므로 지금은 지우지 않습니다(다음 단계에서 K1과 함께 정리). 결정 11로 단어를 지우면 상황마다 서로 다른 단어 8개(V3)를 확인하세요.
- decoy 기준은 브리프 그대로입니다("청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"). 기준을 넓혀 검토 B가 통과시킨 decoy를 장면과 동떨어진 말로 바꾸지 마세요.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 2문장(8.2·12.1)은 그대로 둡니다. 새로 쓰는 오답도 정답과 같은 어미 계열로 쓰고, 오답에만 나오는 어미·표지(`~답니다`·`~려고`·`~한 뒤`·먼저)를 만들지 마세요.
- 이 주제의 안전 기준을 새 값에도 지키세요. 노출 처치(16·17)에서 씻기·세척을 늦추거나 다른 처치로 바꾸는 오답(「세척할 물을 찾고」 같은 앞 단계도 검토 B가 실패로 봤습니다), 장갑 손상·소매 오염을 넘기거나 바꾸기를 미루는 오답, 물러서기·금지를 빼는 오답, 보고 대상을 바꾸는 오답, 라텍스 장면에서 장갑·물품 종류를 바꾸는 오답은 쓰지 마세요. 장갑 크기·두께·길이만 바꾸는 틀은 검토 B가 23 → 0으로 없앴으니 다시 만들지 마세요.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5)를 다시 확인하고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-scrub-gowning.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-scrub-gowning`이 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-scrub-gowning.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider)
- **A 목록 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**과 그 문장의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
- B 사본과 다르게 넣은 값(order 줄 포함)과 그 이유
