# or-scrub-gowning — 독립 리뷰(Fable)

대상: `REVIEW-input-or-scrub-gowning.md`(문장 92·뉘앙스 53·order 17 전부 읽음), `B-facts-or-scrub-gowning.md` 35칸, `merge/or-scrub-gowning.yaml`(옛 문자열 잔재 grep, order 13 확인).
사실 판정의 근거: 검토 A §0의 F1~F13(원문 확인 표)을 그대로 받았고, 그 밖의 임상 판단(보조 착용 용어, 바늘 검사 비권장, 순회간호사의 역할)은 **원문을 다시 열지 않고 기억에 기댔다**. 해당 항목에 「기억」이라고 적었다.
제안 오답은 공백 뺀 글자 수를 정답과 대조했고(전부 1.25배 이내), 제안에 쓴 오답 전용 낱말(오전·기구대·세안대·끼었·벗은·게시판·문틀)은 지금 주제의 distractorsKo에 0회다(「물품」은 오답 전용으로 2회라 하나 더해도 상한 안).

## 1. 고칠 것

### HIGH

- **[HIGH] 19.0 · order 19 줄 1 · 뉘앙스 19·1 fix — 멸균 아닌 순회간호사에게 장갑을 끼워 달라고 함.**
  새 persona가 순회간호사(Ella)인데 19.0 `…gown and glove me fast…`(ko 「빨리 가운과 장갑을 입히되」), order 줄 1(같은 문장), 19·1 context의 fix `Can you gown and glove me fast?`(who 「순회간호사에게」, 맞는 말로 제시)가 모두 순회간호사에게 장갑을 끼워 달라는 말이다. 순회간호사는 포장을 열고 가운 뒤를 묶을 뿐 장갑은 끼워 줄 수 없다(사냥 대상 「멸균 아닌 사람이 장갑을 끼워 주기」). 옛 persona(스크럽테크)에서는 맞았고 seed를 바꾸면서 어긋났다. KP 19.1 `open my gown and gloves`는 맞다.
  제안:
  - 19.0 en → **`This is a crash open, help me gown up fast but don't skip sterility.`** / ko 「이건 응급 개복이에요, 가운 입는 걸 빨리 도와주되 멸균은 건너뛰지 마세요.」 / chunks `["This is a crash open,", "help me gown up", "fast", "but don't skip sterility", "."]`. 오답 ② 「이건 응급 개복이에요, 가운 포장은 빨리 열되 멸균은 건너뛰지 마세요.」는 그대로 쓸 수 있고 ①은 ko 틀만 맞춘다. 19.0은 단어 예문 3곳에 쓰이므로 예문·exKo도 같이 바꾼다.
  - order 19 줄 1도 같은 문장으로(ko 「이건 응급 개복이에요, 빨리 입는 걸 도와주되 멸균은 건너뛰지 마세요」).
  - 19·1 fix → `Can you open my gown and gloves fast? I'll call out anything that touches.`
  - (가벼운 대안) en을 두려면 persona 19를 순회간호사로 둘 수 없다. tagline `what do you need opened first?`가 순회간호사의 말이라 en을 고치는 쪽이 맞다.

### MEDIUM

- **[MEDIUM] order 15 줄 1·2 — 물러남이 두 번, 새 장갑 요청이 없음(메인 세션 표시 항목).**
  줄 1 `…so I'm stepping back.`(이미 물러나는 중) 뒤에 줄 2 `I'll step back from the wound while I change.`(물러나겠다)가 오면 같은 말을 미래형으로 되풀이한다. 줄 2에 앞 줄을 가리키는 말이 없어 1↔2를 바꿔도 읽힌다. tagline이 `what do you need from me?`인데 네 줄 어디에도 새 장갑을 달라는 말이 없다.
  제안: 줄 1 → `My glove just tore against the retractor, so please open me a new pair.`(ko 「견인기에 장갑이 찢어졌으니 새 장갑을 열어 주세요」, note 「요청」). 줄 2는 KP 그대로 두면 `while I change`가 줄 1의 새 장갑을 전제해 순서가 고정된다. why → 「찢어졌다고 알리며 새 장갑을 청하고, 교체하는 동안 상처에서 물러나 있고, 다시 낀 뒤 복귀하고, 복귀한 뒤 파손을 기록해요.」

- **[MEDIUM] 15.2 오답① 「교체하는 동안 저희 모두 상처에서 물러서 있을게요.」 — K6가 없앤 뜻을 오답으로 되살림.**
  K6의 이유가 「물러나는 사람은 갈아 끼는 본인뿐」인데 이 오답은 팀 전체가 상처에서 물러난다는 말이다(수술 중 상처를 비움). 바뀐 자리도 `I'll`↔`we'll`뿐이라 거의 들리지 않는다(TASK 실패 2 「하는 사람만 바꾼 오답」).
  제안: 「교체하는 동안 저는 기구대에서 물러서 있을게요.」(`from the wound` 자리, 해 없는 장소).

- **[MEDIUM] 12.4 오답① 「시간상 안 된다고 하면 이번 케이스는 빠지셔야 해요.」(메인 세션 표시 항목).**
  빠지는 조건을 규정에서 시간으로 바꾼다(TASK 실패 3 「판단 기준을 바꾼 오답」). 「시간상 안 된다고 하면」은 주어가 없어 한국어로도 어색해 읽기만 해도 걸러진다.
  제안: 「규정상 안 된다고 하면 오전 케이스는 빠지셔야 해요.」(`this case` 자리, 조건과 행동은 그대로).

- **[MEDIUM] 17.4 오답① 「비누와 물로 씻고 지금 산업보건팀 번호를 찾읍시다.」 — 호출을 번호 찾기로 바꿈.**
  TASK 2026-10-29 통일 기준이 「위기 문장에서 정답 동사를 준비 동작(…번호 찾기)으로 바꾼 오답도 실패」라고 이름까지 들어 금지한 꼴이다. 오답②(「찾아갑시다」)가 같은 모양을 맡고 있으니 ①은 사실문으로 둔다.
  제안: 「씻고 나면 산업보건팀이 다음 절차를 안내해 줘요.」

- **[MEDIUM] 17.3 decoy `the used needle` — 넣으면 `Page occupational health about testing the used needle.`**
  문법이 맞고 그럴듯한 다른 지시가 된다. 노출에 쓰인 바늘·날카로운 기구를 검사하는 것은 CDC가 권하지 않는다(MMWR 2001 RR-11, 기억). 노출원 **환자** 검사를 **바늘** 검사로 바꾸는 문장을 조립 정답 후보로 보이게 된다(사냥 대상 「검사를 다른 것으로 바꾸기」).
  제안: `about scheduling`(둘째 조각 자리, `…about scheduling the source patient.` — 뜻이 다르고 처치를 바꾸지 않음).

- **[MEDIUM] 6.3 역할 — 순회간호사에게 `Don't touch the field until I'm regloved.`**
  새 상대(Ava)는 순회간호사라 애초에 필드를 만지지 않는다. KP en은 오너 결정이므로 그대로 두되, why와 오답이 옛 상대(멸균 동료)를 전제한다. 오답② 「…기구도 건네지 마세요」는 순회간호사가 하지 않는 일이다.
  제안: why 끝에 「순회간호사에게는 내가 다시 낄 때까지 필드에 새 물품을 올리거나 손대지 말아 달라는 뜻이에요.」를 덧붙이고, 오답② → 「제가 장갑을 다시 낄 때까지 물품도 열지 마세요.」 (**오너 확인**: 순회간호사 상대로는 이 KP가 어색하다는 점. 검토 A §9-1은 15.2만 짚고 6.3은 짚지 않았다.)

- **[MEDIUM] B-facts 15.1 「다시 끼고 손에 상처가 있나 볼게요.」 — 순서가 거꾸로.**
  장갑을 다시 낀 뒤에는 손을 볼 수 없다. 찢어진 장갑을 벗었을 때 피부를 먼저 보고, 다쳤으면 씻고 보고한 뒤에 낀다. 사실문 오답이 틀린 순서를 말한다.
  제안: 「벗은 손에 상처가 있나 먼저 볼게요.」

- **[MEDIUM] B-facts 12.3 「규정에 맞춰 덮을지 빠질지 같이 정합시다.」 — K4·새 goals와 어긋남.**
  K4가 12.2에서 「덮으면 들어가도 된다」를 뺐고 새 goals 2가 「담당자 판단으로 연결」인데, 이 오답은 간호사와 당사자가 덮을지 빠질지를 **같이 정한다**고 한다(검토 A가 옛 goals를 고친 이유 F13과 같은 문제).
  제안: 「규정은 수술실 게시판에 붙어 있어요.」(context 12·1 장면과 같은 사실).

### LOW

- **[LOW] order 16 줄 3·4 ko와 why — 「검사 결과」가 남음.** 16.2 ko는 수정 단계에서 「노출원 환자 검사와 노출 보고 양식」으로 고쳤는데 order는 「노출원 환자 검사 결과가 필요해요」·「검사 결과와 함께 노출 양식도」·why 「검사 결과를 말한 뒤」 그대로다(yaml 8067·8079·8083). 제안: 「그 프로토콜에는 노출원 환자 검사가 필요해요」·「그 검사와 함께 노출 보고 양식도 가져와 주세요」·why 「…그 프로토콜에 필요한 노출원 환자 검사를 말한 뒤…」.
- **[LOW] 16.1 오답① 「눈에 혈액이 튀었는데 아직 세척을 못 했어요.」** 정답의 부정 뒤집기이고 노출 처치에서 세척이 늦어진 상태를 말한다(B가 본 값이지만 seed가 바뀐 상황 전수 범위). 제안: 「눈에 혈액이 튀어서 지금 세안대로 가고 있어요.」(바로 앞 단계).
- **[LOW] order 17 줄 1 — 16단어.** `I got a needlestick and it's contaminated, so I'm washing it with soap and water now.`는 15단어 상한을 넘는다(옛 줄은 15). 제안: `I got a needlestick, so I'm washing it with soap and water now.`(13단어, ko 「바늘에 찔려서 지금 비누와 물로 씻고 있어요」).
- **[LOW] 17.1 decoy `under the light`.** 옛 `under water` 자리에 맞춘 조각이라 새 조각 `with soap and water`와 모양이 다르고 장면과 동떨어졌다(0.1 decoy와 같은 문자열). 제안: `at the scrub sink`(넣어도 씻기는 그대로, ko와는 다른 문장).
- **[LOW] 17.2 decoy `in the waste`(표시 항목).** 조립 `That needle was in the waste.`는 ko와 뜻이 달라 정답 둘은 아니고 위험한 지시도 아니다. 다만 영어가 어색하다. 제안: `in the sharps bin`.
- **[LOW] 5.3 decoy `under my gown sleeve`.** 넣으면 `Now stretch the cuff under my gown sleeve.` — 정답의 반대 방향 지시가 된다(브리프 「decoy를 반대말로」). 옛 `under my gown`도 같은 문장이 됐으므로 새 결함은 아니다. 제안: `over my other glove`.
- **[LOW] 15.0 오답② 「견인기에 장갑이 젖었어요…」.** 견인기에 젖는다는 말이 성립하지 않아 읽기만 해도 걸러진다. 제안: 「견인기에 장갑이 끼었어요, 물러날 테니 지금 새 장갑을 주세요.」
- **[LOW] order 6 줄 4 `…so we can go back to the field.`** 상대가 순회간호사라 `we`가 맞지 않는다. 제안: `Okay, I'm regloved, so I'm coming back to the field.`(ko 「다시 꼈으니 필드로 돌아갈게요」).
- **[LOW] 6.2 why·오답② 「수술 중에는…」 ↔ slider 6·0 cue `Before the first cut`.** 소맷부리는 처음 장갑을 낄 때 손이 지나가면 그때부터 멸균이 아니다. 「수술 중」보다 「가운을 입은 채 장갑만 바꿀 때는」(13.2 why와 같은 말)이 장면과 맞는다.
- **[LOW] 뉘앙스 7·2 정답 note 「어디까지 닿았는지 확실하지 않으면 처음부터…가장 안전하다」.** 조건을 달아 why(「오염이 생기면 지름길 없이 처음부터」)보다 약해졌다. 제안: 「오염이 생기면 닿은 곳만 다시 하지 않고 처음부터 다시 씻는다.」
- **[LOW] 7.1 오답② 「수도꼭지를 만졌으니 그건 오염된 걸로 칩니다.」** 새 tagline이 `You barely touched the faucet`이라 이 오답이 장면의 사실이 됐다(KP는 `sink`). 제안: 「문틀을 만졌으니 그건 오염된 걸로 칩니다.」
- **[LOW] 1.0 goal 번호.** 새 goals에서 2번은 「뒤를 묶어 앞쪽 무균을 지킨다」인데 1.0(가운을 열어 안쪽만 만지게 함)이 goal 2로 남았다. goal 1이 맞다.
- **[LOW] 2.0 decoy `to the glove table`.** 다시 자른 조각(`through` / `the closed-glove technique`) 어느 것과도 모양이 다르다. 제안: `the open-glove technique`.
- **[LOW] 5.0 `open-glove me`·brief 「개방식으로」(오너 확인, 기억).** 멸균인 사람이 벌려 잡고 끼워 주는 것은 보조 착용(assisted gloving)이고, 개방식(open gloving)은 혼자 끼는 방법이다. 검토 A의 F7도 「보조 착용」이라 부른다. 19.0처럼 급한 문제는 아니다.

### NIT

- 6·0 slider cue `on your glove fingertip` → `on the fingertip of your glove`.
- 5.0 ko 「손을 밖에 두는 동안」과 5.4 ko 「손을 앞으로 내밀고」가 같은 `keep my hands out`을 다르게 옮긴다.
- 12.4 빈칸 `sit` 오답 `stay·step·miss`는 셋 다 `… this case out` 결합이 안 돼 문법으로 걸러진다(구동사를 묻는 칸이라 받아들일 만함).
- 6.2 빈칸 `new` 오답 `stained·punctured·damp`는 정답만 긍정이라 장면을 몰라도 고를 수 있다. 크기·두께를 넣으면 사냥 대상에 걸리므로 그대로 둘 만하다.
- (범위 밖 참고) 18.0 decoy `and we can help`는 `…and we can help just cover it up`으로 조립된다. B가 본 값이다.

## 2. 메인 세션 표시 항목 판정

| 항목 | 판정 |
|---|---|
| 12.4 오답① | 결함(MEDIUM, 위) |
| 17.3 빈칸 `treating` | 그대로. 산업보건팀은 노출원 환자를 치료하지 않고(노출된 직원을 본다) 정답 둘이 아니다. 같은 분야의 틀린 말로 본다 |
| 19.3 decoy `the clamp` | 그대로. 조립하면 오답①과 같은 뜻이지만 ko(메스)와 달라 정답 둘이 아니다 |
| 17.2 decoy `in the waste` | 안전·정답 둘 문제 없음, 영어만 LOW |
| 13.2 오답① | 그대로. 누가 끼워 주는지를 말하지 않아 폐쇄식 재착용도, 비멸균 보조도 뜻하지 않고 자세도 해가 없다 |
| 상황 5 slider | 그대로. cue·scale·why·example 모두 받는 쪽 1인칭으로 맞다 |
| 상황 7 slider·swap | slider 그대로, swap은 정답 note만 LOW |
| 상황 6 slider cue | 그대로(영어 NIT) |
| order 15 줄 1·2 | 결함(MEDIUM, 위) |

## 3. 새 tagline·persona 판정

| 상황 | 판정 |
|---|---|
| 0 | 그대로. brief 「…단계별로 시행하세요」는 학습자가 가르치는 쪽이라 「신규 동료에게 …단계별로 안내하세요」가 맞다(LOW) |
| 1 | 그대로 |
| 2 | 그대로 |
| 3 | 그대로(personality 「원칙에 충실함」·speakingStyle 「방법을 하나씩 묻는다」 맞음) |
| 4 | 그대로. brief 「…제거해 무균 준비를 하세요」도 0과 같은 이유로 「신규 동료가 …정리하도록 안내하세요」가 맞다(LOW) |
| 5 | **고침(LOW)**. tagline이 이미 「내가 끼워 줄게」인데 5.0·order 줄 1이 다시 끼워 달라고 청하고 brief도 「끼워 달라고 하고」다. 제안 `I'm already gowned and gloved—want me to glove you?` |
| 6 | tagline·persona 그대로. 6.3과 order 줄 4만 위 항목 |
| 7 | 그대로(tagline `faucet` ↔ KP 7.1 `sink`는 7.1 오답②로 처리) |
| 9 | 그대로(brief·goals 「이중 장갑 기본」은 slider why와 맞음) |
| 11 | 그대로 |
| 12 | 그대로 |
| 14 | 그대로(새 14.0과 같은 문자열, 「멸균인 등」 표현 없음) |
| 15 | **고침(LOW)**. `Your glove's torn`이 학습자의 첫 보고(15.0·15.1)를 먼저 말해 버린다. 제안 `You just pulled your hand back—what do you need from me?`. persona 값은 그대로 |
| 16 | 그대로 |
| 17 | 그대로(personality 「침착하게 돕는다」·speakingStyle 「할 일을 짧게 묻는다」 맞음) |
| 19 | tagline·persona 그대로. 19.0·order 줄 1·19·1 fix가 HIGH |
| 20 | 그대로 |

## 4. 찾아봤고 잘 처리된 부류

- 짜내기 잔재: yaml 전체에 `bleed it out`·「짜내」 없음(단어 `squeeze`·`bleeding`은 다른 뜻). 17.1·17.4·order 17·slider 17 모두 비누와 물.
- 폐쇄식 재착용 잔재: `reglove closed` 없음. 6.2·13.2 why는 보조 착용, order 6·13에 폐쇄식 없음.
- `break scrub`: 6.0·6.4·15.0·order 15에서 빠짐(18.3 KP에만 남음, 범위 밖).
- 「공여」·`pull the source labs`: 없음. 17.3·order 17 줄 3은 산업보건팀에 맡김.
- 14.0·14.4: 「가운 등이 멸균」 표현 없음. 오답·빈칸도 안전.
- 6.2·13.2 오답: 바꾸기를 미루거나 멸균 아닌 사람이 끼워 주는 말 없음.
- 17.1 오답: 씻기를 늦추거나 다른 처치로 바꾸지 않음. 17.3 오답: 호출 대상 그대로, 간호사가 검사를 정하지 않음.
- 재절단 12문장 decoy(1.1·2.2·8.1·8.3·13.3·15.3·16.2·17.2·6.3·7.2·12.3, 5.3 제외): 새 조각 하나와 같은 모양이고 조립해도 ko에 맞는 다른 문장이 되지 않음.
- 역할이 뒤집힌 1·2·3·5·12의 why·slider·context·swap·order: 상대를 3인칭으로 부르거나 역할을 거꾸로 말하는 곳 없음(5.4 why·5·0 slider·5·2 swap 포함).
- order 인접 교환: 0·1·2·3·4·5·7·9·11·12·14·17·19·20은 앞 줄을 가리키는 말로 고정됨.
- 오답 어미: 새로 쓴 오답에 `~답니다·~랍니다`·`~려고`·`~한 뒤` 없음. 「~려고」는 주제 전체 0회.
- B-facts 35칸: 15.1·12.3 말고는 사실이고 위험한 행동을 권하지 않음(8.2 「팔꿈치 위 5cm~소맷부리」는 F9와 일치).

## 5. 종합 판정

조건부 통과 — HIGH 1건(19.0 묶음: 순회간호사에게 장갑을 끼워 달라는 말)과 MEDIUM 8건(order 15, 15.2①, 12.4①, 17.4①, 17.3 decoy, 6.3 역할, B-facts 15.1·12.3)을 고친 뒤 넘기고, LOW 14건은 같은 손질에 묶어 처리하기를 권한다.

## 반영 (2026-12-03, 메인 세션)

- 반영(`or/_fable_or-scrub-gowning.py`, kp 스크립트 다음에 돌림): HIGH 1(19.0 묶음: en·ko·chunks·words·오답①·why, 예문 w-crash·w-fast·w-skip, order 19 줄 1, 뉘앙스 19·1 fix), MEDIUM 8 전부, LOW 13(5.0 용어 빼고 전부), NIT 6·0 cue.
- 제안과 다르게 넣은 값(같은 리뷰어 재확인 대상):
  1. 16.1 오답① 「눈에 소독약이 튀어서 지금 세척하고 있어요.」 — 제안 「…세안대로 가고 있어요」는 노출 처치의 바로 앞 단계라 이 주제의 안전 기준(멈춤·처치 시점을 미루는 오답)에 걸린다고 보고, 튄 물질만 바꿨다.
  2. 19.0 why 덧붙임 「help me gown up은 가운 뒤를 묶어 주는 일처럼 순회간호사가 할 수 있는 도움을 청하는 말이에요.」 — 제안 값이 없어 메인 세션이 씀. 오답② 「가운 포장은 빨리 열되」와 겹치지 않게 포장 열기 대신 뒤 묶기를 예로 듦.
  3. 18.0 decoy `and we can help` → `that tear in the glove,` — NIT의 「범위 밖 참고」였으나 조립하면 `…and we can help just cover it up`(은폐를 돕는 말)이라 안전 기준에 걸려 고침. 들어가는 자리는 `that break in technique,` 하나뿐.
- 그대로 둔 것: NIT 5.0·5.4 ko 차이(keyPhrase ko), 12.4·6.2 빈칸(리뷰어도 「그대로 둘 만하다」).
- 오너 확인으로 넘김(오너가 승인한 seed·keyPhrase 범위): tagline 5·15 제안, brief 0·4, 6.3 keyPhrase를 순회간호사에게 하는 것(why만 보탬), 5.0 `open-glove` 용어.
- 반영 뒤: 주제 검사 통과·경고 0, changes 122(이번 5건은 「독립 리뷰 반영(2026-12-03, 묶음 10)」 표시), keyPhrase 63/63, OR 위반 0(HEAD·origin/master), 정본 세 파일에서 바뀐 것은 or-scrub-gowning뿐, Go 테스트 통과, 아이콘 테스트 9/9.

## 재확인 (2026-12-03, 같은 리뷰어)

- 제안과 다르게 넣은 값 셋 → 1·3 **통과**, 2는 why 통과·오답②만 고침.
  1. 16.1 오답① 「눈에 소독약이 튀어서 지금 세척하고 있어요.」 — 세척 동작과 「지금」이 남아 처치를 늦추지 않음. 바뀐 자리(`blood splash`)가 en에서 들림. 정답 18자·오답 19자, 「소독약」 오답 1회.
  2. 19.0 why 덧붙임 — 통과(뒤 묶기는 순회간호사의 일이고 1.3 keyPhrase와 같은 역할, ko 되풀이 없음). 다만 새 정답 ko 「가운 입는 걸 빨리 도와주되」와 오답② 「가운 포장은 빨리 열되」가 가까워졌고, 19.1 정답(가운과 장갑을 열어 달라)과도 거의 같은 말이라 「같은 상황 다른 문장의 정답을 오답으로 쓰면 정답 둘」에 걸림.
     → 오답②를 리뷰어 제안 값 「이건 응급 개복이에요, 가운 입는 걸 빨리 도와주되 카운트는 건너뛰지 마세요.」로 바꿈(`sterility`↔카운트가 en에서 들림, 32자 대 33자, 「카운트」 오답 전용 3회).
  3. 18.0 decoy `that tear in the glove,` — 통과(같은 모양, 다른 자리에는 들어가지 않음, ko와 뜻이 달라 정답 둘 아님, 은폐를 돕는 말이 사라짐, 같은 decoy 문자열 없음).
- 반영 뒤: 주제 검사 통과·경고 0, keyPhrase 63/63, OR 위반 0(HEAD·origin/master), Go 테스트·아이콘 테스트 통과.
