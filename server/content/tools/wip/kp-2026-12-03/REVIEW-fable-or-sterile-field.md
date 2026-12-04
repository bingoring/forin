# or-sterile-field — 독립 리뷰(Fable) 결과

대상: `REVIEW-input-or-sterile-field.md`(문장 52·뉘앙스 30·order 9), `B-facts-or-sterile-field.md`(34칸), 최종 `merge/or-sterile-field.yaml` 대조.
사실 판정은 모두 원문을 다시 열지 않고 기억(AORN 무균술·수술 복장 지침, AAMI ST79, CDC)에 기댔다. 해당 항목에 「기억」으로 표시했다.
제안 오답 값은 스크립트로 V20 길이(1.25배·3자)와 오답 전용 어간 상한(제안 반영 뒤 5회 이하)을 확인했다. 대상 파일은 고치지 않았다.

건수: CRITICAL 0 · HIGH 1 · MEDIUM 7 · LOW 15 · NIT 4. 제안 tagline 6개 가운데 고침 2(0·4), 그대로 4.

## 1. 메인 세션이 표시한 값

- [MEDIUM] `16.4` 오답① 「검증된 세트를 바로 반납할게요.」 — 꺼내다↔반납하다는 방향 뒤집기(⑤)다. 지표가 실패한 장면에서 하나뿐인 검증 세트를 돌려보내는 말이라 아무도 하지 않을 말로 걸러지고, 그대로 하면 멸균이 확인된 대체 세트가 사라진다. 환자가 바로 다치는 지시는 아니어서 CRITICAL은 아니다. 함께: 오답 둘이 모두 14자로 정답(13자)보다 길어 「하나는 정답 길이 이하」를 어긴다.
  - 제안: ① → 「검증된 세트를 바로 열게요.」(12자, 꺼내기의 바로 다음 단계, pull↔open이 en에서 들림, 그대로 해도 해 없음). ②는 앞 단계 틀이라 유지 가능(어간 `볼게`는 지금 5회로 상한에 닿아 있으니 다른 곳에 더 쓰지 말 것).
- [MEDIUM] `16.4` 빈칸 `verified ← heavy / crowded / narrow` — 검토 B 뒤 새로 쓴 값인데 셋 다 장면과 동떨어진 형용사라 읽기만 해도 걸러진다(파일럿 2번·실패 6번).
  - 제안: `verified / smaller / borrowed / labeled`(모두 `a` 뒤에 오고, 같은 분야에서 틀린 말이며 넣어 읽어도 오염 세트를 쓰자는 말이 되지 않음. 세 낱말 모두 주제의 다른 빈칸 오답에 없음).
- [LOW] `16.4` decoy `at the front desk` — 장소 구 decoy(실패 7번)이고 수술실 장면 밖의 말이다. 들어가는 자리는 `right away` 자리 하나뿐이다.
  - 제안: `a spare drape`(정답 조각 `a verified set`과 같은 자리·같은 모양, 조립하면 `We'll pull a spare drape right away.`로 ko와 다른 뜻, 해 없음).
- [MEDIUM] `17.0` 오답① 「이걸 즉시 사용 증기멸균할 시간이 있을까요?」 — 급한 장면에서 `Can we …?`의 뜻 가운데 하나가 바로 「그럴 시간이 되느냐」이고, 「예」라고 답하면 결과가 같다. 정답과 뜻이 분명히 갈리지 않고(④), 바꾼 자리(시간)가 en에 들리지 않는다(③). 이어지는 17.1이 시간을 묻는 문장이라 더 헷갈린다.
  - 제안: 「이걸 즉시 사용 증기멸균한 적이 있을까요?」(18자, 검토 B가 통과시킨 옛 오답 「…해 본 적 있어요?」와 같은 꼴, 묻는 항목은 그대로 두고 묻는 길만 바꿈).
- 통과 `17.0` decoy `the tray` — `this one` 자리에 넣으면 `Can we immediate-use steam sterilize the tray?`로 문법이 맞는 문장이 되지만 ko 「이걸」은 `this one`에만 맞고 「트레이를」이 아니어서 정답이 둘이 되지 않는다. 질문 꼴이라 넣어 읽어도 위험한 지시가 아니다. 유지.
- 통과 `2.4` 새 문장·why·오답·decoy — 여는 사람(학습자=순회간호사)이 포장지를 직접 잡는다는 1인칭으로 새 seed와 맞고, why의 「멸균 장갑을 낀 상대가 포장지 바깥 면에 손대지 않게」도 사실이다. 오답 둘은 같은 틀·같은 길이(상자 / 세는 동안), decoy `while I count`는 넣어도 ko와 다른 뜻. `order 2` 줄 3도 인접 교환 셋 모두 부자연스러워 순서가 하나로 정해진다.
- [LOW] `2.4` 빈칸 `wrapper ← lid / gown / stand` — 문장이 1인칭으로 바뀌면서 `I'll hold the gown steady…`·`I'll hold the stand steady…`가 비멸균인 여는 사람이 멸균 가운·멸균포 씌운 스탠드를 잡겠다는 말로 읽힌다(옛 문장은 상대에게 시키는 말이었다).
  - 제안: `lid / box / wrapper / cart`(`box`는 오답① 「상자」와 짝, `cart`는 비멸균 물품).

## 2. 제안 tagline 6개

- `tagline 0` **고침** [HIGH] — 제안 `The case cart's complete — are you ready to open the sterile drapes?`는 상대가 먼저 「카트가 다 갖춰졌다」고 말한다. 그런데 학습자의 0.1과 order 0 줄 1이 `Can you confirm the case cart is complete first?`이고 goal 2가 「필드 설정을 동료와 확인한다」다. 이미 들은 것을 다시 확인해 달라고 하게 되어 대화가 어긋난다.
  - 제안: `I'm here if you need anything — are you ready to open the sterile drapes?`(순회간호사가 할 수 있는 말이고 0.1 「먼저 카트 확인해 줄래요?」와 0.0 「지금 펼치고 있어요」 어느 쪽으로도 이어짐).
- `tagline 2` **그대로** — 소독간호사가 여는 사람에게 할 수 있는 요청이고 2.0·2.3·order 2로 바로 이어진다. 다만 keyPhrase 2.1은 여전히 역할이 거꾸로다(§5 오너 확인).
- `tagline 4` **고침** [LOW] — `how's the back table looking?`은 지금 상태를 묻는데 첫 keyPhrase 4.0과 order 4 줄 1은 앞으로 할 일(`I'll arrange…`)이다. 「집도의가 오는 중」이라는 말과 아직 배열 전이라는 답도 맞물리지 않는다. 틀린 대화는 아니어서 낮게 둔다.
  - 제안: `We've got a few minutes before the surgeon gets here — how do you want the back table set up?`(speakingStyle 「배치를 묻고 확인한다」와 맞고 4.0으로 이어짐).
- `tagline 10` **그대로** — 견학자가 할 수 있는 첫마디이고 10.0으로 자연스럽게 이어진다. order 10 줄 1 `Excuse me, you're very close…`와도 맞는다(가까이 와서 묻는 설정). 평상복 전제는 §5 오너 확인.
- `tagline 11` **그대로** — 가운을 입은 상대의 말이고 11.0 「가운 앞면이 오염됐어요」가 바로 이어진다. order 11 줄 2 「필드에서 물러서 주세요」는 테이블로 가려는 사람을 멈추는 말로 읽혀 어긋나지 않는다.
- `tagline 12` **그대로** — 필드를 지키는 소독간호사의 말이고 12.0·12.2(학습자가 C-arm을 밀고 상대가 멸균포를 잡음)와 역할이 맞는다.

## 3. seed가 바뀐 상황(0·2·4·10·11·12·17)

- [MEDIUM] `0.4` 오답① 「테이블과 침대의 멸균된 쪽에서 떨어져 있어 주세요.」 — 정답 지시에 대상 하나를 더한 말이라 정답 행동을 그대로 품는다(「정답 행위에 하나를 더한 말은 정답 둘」). 더한 「침대」는 en에 들리지 않는다.
  - 제안: 「스탠드의 멸균된 쪽에서 떨어져 있어 주세요.」(19자로 정답과 같음, table↔stand가 en에서 들림, 물건 하나만 바꿈).
- [MEDIUM] `11.1` 오답① 「가슴에서 허리까지의 앞면도 멸균으로 보지 않아요.」 — 정답을 부정으로 뒤집은 말이다(⑤). 규칙 문장이라 「덜 안심되는 쪽」 예외에도 해당하지 않는다. 범위를 넓히는 세부 바꾸기는 안전 실패라 같은 틀 오답을 쓸 수 없는 문장이다.
  - 제안: 「가운의 등 쪽은 처음부터 멸균으로 보지 않아요.」(20자, 참인 사실 — 기억. 판단 문장이라 오답 둘 다 사실문 허용. 어간 `않아`는 지금 값과 같은 4회).
- [MEDIUM] `order 4` 줄 3·4 — 줄 4 `Then I'll share the layout with the team before we start.`는 `Then`으로만 붙어 줄 2 뒤에 와도 자연스럽다(배치 공유는 카운트에 기대지 않음). 3↔4 교환이 성립해 순서가 하나로 정해지지 않는다. 줄 3 `Once the stand is counted`도 스탠드를 센다는 말이라 어색하다.
  - 제안: 줄 3 `Once the count is done, everything on the field is accounted for.`(ko 「카운트가 끝나면 필드 위 물품이 전부 파악돼요」), 줄 4 `With all of that accounted for, I'll share the layout with the team.`(ko 「전부 파악됐으니 배치를 팀과 공유할게요」) — 줄 4가 줄 3을 가리켜 고정된다.
- [LOW] `4.4` `Everything you need should be within easy reach.` — 상대가 순회간호사로 바뀌어 `you`가 맞지 않는다. 백 테이블 물품이 손 닿는 곳에 있어야 하는 사람은 소독간호사와 집도의다. 뉘앙스 4·1의 fix도 같은 문장이다.
  - 제안: en `Everything we need should be within easy reach.`(chunks 첫 조각 `Everything we need`, ko·오답·decoy 그대로, 뉘앙스 4·1 fix도 같이).
- [LOW] `0.0` 빈칸 `drapes ← gowns / towels / gloves` — 필드 설정 장면에서 멸균 가운·타월·장갑을 여는 것도 실제로 하는 일이라 ko 없이 읽으면 넷 다 맞는 말이다.
  - 제안: 빈칸을 `opening ← opening / folding / washing / weighing`으로 옮기거나, 빈칸 화면에 ko가 함께 보인다면 유지.
- [LOW] `17.3` 빈칸 `choice ← chance / change / check` — 소리와 철자만 닮은 묶음이다(실패 6번). 문장이 새로 쓰였으니 함께 고칠 만하다.
  - 제안: `choice / cycle / case / load`(멸균·수술 분야의 틀린 명사).
- [LOW] `17.0` 빈칸 `sterilize ← organize / stabilize / deliver` — 운만 맞춘 말과 장면 밖의 말이다.
  - 제안: `sterilize / disinfect / rinse / package`(같은 분야의 틀린 처리 단계).
- [LOW] `17.2` decoy `If so,` — 정답 `If not,`의 반대말이다(「decoy를 반대말로 만들기」). 조립하면 `If so, let's open a backup set now.`로 뜻이 통하는 반대 조건 문장이 된다. 예비 세트를 여는 쪽이라 해는 없다.
  - 제안: `Either way,`.
- [LOW] 장면과 동떨어진 decoy(검토 B가 본 값, 한 부류로 보고) — `0.1 the room temperature` · `0.2 while I sit down` · `0.3 for the music` · `2.3 the hallway` · `4.3 I'll erase` · `11.2 bill you` · `12.0 the wall clock` · `12.1 the ceiling` · `12.2 on the phone` · `12.4 with a mop`. 읽기만 해도 걸러진다. 범위 밖 상황에서도 다시 자른 문장에 같은 꼴이 남아 있다: `5.1 and the wall clock`(검토 B 뒤 바뀜) · `15.0 a fire drill` · `15.3 so we smile` · `20.3 to take a seat` · `3.4 Let's dim the lights`.
  - 5.1은 어떤 품목 decoy를 넣어도 조립하면 전신 멸균포가 빠진 목록이 되므로(지금 값도 같음) 바꾸더라도 안전은 같다. 예 `and a lead apron`.
  - 이 부류는 이번 묶음에서 새로 생긴 것이 아니므로 한꺼번에 손볼지 메인 세션이 정한다.
- [NIT] `뉘앙스 10·1` 장면 3 who 「순회간호사 → 견학 온 학생」 — 같은 상황의 다른 장면·swap은 학습자를 스크럽으로 둔다. 역할 모순은 아니다.
- [NIT] `뉘앙스 2·2` swap ko 「…밀봉 상태를 확인할게요」 — 2.3 ko는 「점검할게요」로 바뀌었다. 낱말만 다르고 뜻은 같다.
- [NIT] `2.0` ko 「멸균 팩을」 — en에는 sterile이 없다(「팩을」로 충분).
- [NIT] `order 0` 줄 3 ko 「테이블의 멸균된 쪽」 — en은 `the sterile side`뿐이다.

## 4. 그 밖에 검토 B 뒤 바뀐 값

- [LOW] `13.2` 오답 길이 — 오답 둘(19자·22자)이 모두 정답(18자)보다 길다.
  - 제안: ② → 「카운트 결과는 다 듣게 소리 내어 말해요.」(17자, 뜻 그대로).
- [LOW] `7.2` 오답② 「그 부분을 새 멸균포로 다시 덮읍시다.」 — order 7 줄 3과 같은 말이고 이 상황의 올바른 다음 처치다. en을 들으면 갈리지만, 임상적으로는 keyPhrase(다시 확인)보다 이쪽이 더 맞아 보여 뜻이 아니라 임상 판단으로 고르게 된다.
  - 제안: 「한번 오염된 부분은 닦아도 멸균이 아니에요.」(19자, 참인 사실 — 기억).

## 5. 오너 확인(keyPhrase en·seed 전제 — 이번 검토 범위 밖, 고치지 않음)

- [MEDIUM·기억] 상황 10의 「평상복 차림 견학자」 전제 — 미국 수술실의 제한 구역에는 수술 복장(스크럽·모자·마스크)으로만 들어온다(AORN 수술 복장 지침). 평상복 차림이 방 안에 있는 것부터 위반인데, 수업은 「물러서면 된다」(10.2·10.3·order 10)로 가르치고 10.3 오답② 「일상복 차림으로는 이 방에 들어올 수 없어요.」는 오히려 참인 규칙이다.
  - 제안: persona를 「수술복은 입었지만 스크럽하지 않은 견학자」로 두고, 비keyPhrase 10.3을 `Unscrubbed visitors can't come this close to the field.` 꼴로, slider 10 cue·context 10·1 who·order 10 줄 2의 `street clothes`를 같이 맞춘다. 이전 tagline에도 `in street clothes`가 있었으므로 새로 생긴 문제는 아니다.
- [LOW] `2.1` `Drop it onto the sterile field without touching the edge.` — 학습자가 여는 사람(순회간호사)이 된 뒤에는 이 명령을 들을 사람이 없다(상대는 받는 쪽). 검토 A도 「2.1은 그래도 어긋남」으로 적었다.
- [LOW] `tagline 17` — 바뀐 tagline은 학습자의 17.0과 같은 질문(즉시 사용 증기멸균이 되느냐)을 상대가 먼저 한다. 이전부터 있던 꼴이고 flash 표현은 사라졌다.

## 6. 사실문 오답(B-facts 34칸)

- [LOW·기억] `16.1` 「같이 돌린 것도 멸균이 아니에요.」 — 팩 하나의 내부 화학적 지표가 실패했다고 같은 적재분 전체가 멸균 실패로 확정되지는 않는다. 그 팩은 쓰지 않고, 나머지는 물리적 기록·다른 지표·생물학적 지표를 보고 판단한다(AAMI ST79). 보수적인 쪽이라 위험하지는 않지만 단정이 과하다.
  - 제안: 「같이 돌린 것도 살펴봐야 해요.」(14자).
- [LOW] `0.4` 「세팅된 멸균 테이블은 비워 두지 않아요.」 — 「비워 두다」가 「테이블 위를 빈 채로 두다」로 읽힌다. 뜻하려던 것(지켜보는 사람 없이 두지 않음)은 사실이다.
  - 제안: 「세팅된 멸균 테이블은 혼자 두고 나가지 않아요.」(20자).
- 나머지 32칸은 사실·안전 문제 없음(기억 기준): 0.1 · 0.2 · 1.0 · 1.1 둘(겨드랑이·허리 아래면 장갑 교체) · 1.2 · 2.3 · 4.3 · 5.2 · 6.0 · 6.1 · 6.2 · 6.3 · 7.1(비멸균자는 필드를 마주 보고 지나감) · 8.3 · 10.0(행동문, 안전) · 10.1 · 11.1(허리끈) · 11.2 · 12.3 · 12.4 · 13.1(떨어진 기구는 카운트 때문에 방 안에 둠) · 13.3 · 13.4 · 14.0 · 14.4 · 15.3 · 16.3 · 17.0(행동문, 안전) · 17.4 · 18.3 · 19.2.

## 7. 찾아봤고 잘 처리된 부류

- 17에서 flash를 권장 용어로 쓰는 곳: 없음. 17.3 why·swap 17·slider 17 모두 IUSS를 현행 용어로, flash를 예전 말로 설명한다. 가능 여부는 기관 정책·제조사 설명서에 맡긴다.
- 새 상대를 그 사람 앞에서 3인칭으로 부르는 문장: 7상황의 문장·order·swap에서 0건(해설 why 안의 「순회간호사」·「소독간호사」는 설명문이라 해당 없음).
- 역할 거꾸로: 2.4(1인칭으로 고침), 11(순회간호사 → 스크럽으로 가운 지원), 12(학습자가 C-arm, 상대가 멸균포) 모두 새 seed와 맞음. 남는 것은 4.4와 keyPhrase 2.1뿐.
- 다시 자른 chunks 11문장과 1.4·2.3·7.3·19.4의 decoy: 자리마다 넣어 읽어 ko에 맞는 다른 문장이 되는 것 0건. 새 decoy 10.0 `the doorway`·13.1 `the cart`·18.1 `out of the sterile hallway`·19.1 `to count`는 정답 조각과 같은 자리·같은 모양이다.
- 2.1 why 끝의 「무겁거나 날카로운 것은 떨어뜨리지 말고 소독간호사에게 직접 건네요」: 있음.
- ko를 고친 문장의 오답(2.0·2.2·3.4·10.4·11.4·15.0·15.3·19.1·20.3): 새 ko와 틀·길이가 맞고 뜻이 갈림. 위에 적은 것 말고는 안전 실패 없음.
- 오답 어미: `~답니다·~랍니다` 0건, `~한 뒤`는 2.1·5.1 두 곳뿐이라 모양으로 걸러지는 요령이 되지 않음. `~려고` 0건.
- V20 길이 위반 0건, 오답 전용 어간 6회 이상 0건(5회에 닿은 것: 볼게·표시·가장·따로·가져). 같은 decoy·빈칸 오답 4회 이상 0건.
- order 0·2·10·11·12·15·17·20: 인접 교환 모두 부자연스러움. 임상 순서도 맞음(17은 예비 세트가 먼저, 즉시 사용 증기멸균은 없을 때만, 쓰면 기록).
- 뉘앙스 새 값(0·1, 2·1, 4·0, 4·2, 7·1, 9·1, 12·0, 19·0, 20·0, 20·1): 사실 오류·위험한 정답 없음.

## 종합 판정

조건부 통과 — 환자 안전을 해치는 값은 없으나, 정본 seed를 적용하기 전에 tagline 0(카트 확인 충돌)을 고치고, 16.4(오답①·빈칸)·17.0 오답①·0.4 오답①·11.1 오답①·order 4 줄 3·4를 고친 뒤 넘기기를 권한다. 상황 10의 평상복 전제는 오너에게 확인한다.

## 반영 (2026-12-04, 메인 세션)

- 사용 근거: 오너 답 「세 개 모두 권고안대로」(2026-12-04, 중재자 경유) — 이 리뷰어는 안전장치 정지 알림(12:27 UTC) 전에 이 파일을 종합 판정까지 써 두었다(12:24 UTC). 파일을 그대로 쓰고, 리뷰어 제안과 다르게 두는 값만 다른 모델(Opus)로 재확인한다.
- 건수: 결함 27(HIGH 1·MEDIUM 7·LOW 15·NIT 4) 가운데 수정 20(HIGH 1·MEDIUM 6·LOW 11·NIT 2), 그대로 4(LOW 2·NIT 2), 오너 확인 3(MEDIUM 1·LOW 2).
- 반영(`or/_fable_or-sterile-field.py`, kp 스크립트 다음에 돌림), 모두 리뷰어 제안 값 그대로:
  - MEDIUM 6: 16.4 오답①·빈칸, 17.0 오답①, 0.4 오답①, 11.1 오답①, order 4 줄 3·4(줄 3은 아래 재확인으로 다시 고침)
  - LOW: 16.4 decoy `a spare drape`, 2.4 빈칸 `box`·`cart`, 4.4 `Everything we need`(en·chunks·w-need 예문·뉘앙스 4·1 fix, changes 2건은 「독립 리뷰 반영(2026-12-04, 묶음 10)」 표시), 17.3·17.0 빈칸, 17.2 decoy `Either way,`, 13.2·7.2 오답②, 사실문 오답 16.1·0.4
  - tagline 0(HIGH)·4(LOW): seed(`seed-or-sterile-field.yaml`)에 리뷰어 값으로 넣어 정본에 적용
- 메인 세션이 쓴 값: order 4 why(줄 3·4가 바뀌어 옛 why가 맞지 않음), NIT order 0 줄 3 ko(「테이블의」 뺌), NIT 뉘앙스 2·2 swap ko(2.3 ko 「점검할게요」에 맞춤)
- 그대로 둔 것: 0.0 빈칸(빈칸 카드 머리에 문장 ko가 보임 — `mobile/src/components/lesson/SentPrompt.tsx:69`·`mobile/src/data/sentenceDrill.ts:178`, 리뷰어의 「유지」 조건), 장면과 동떨어진 decoy 15곳(리뷰어가 메인 판단으로 넘김, 후속), NIT 2.0 ko, NIT 뉘앙스 10·1 who
- 오너 확인으로 넘김(§5, 고치지 않음): 상황 10의 평상복 차림 견학자 전제(MEDIUM), keyPhrase 2.1을 들을 사람이 없음(LOW), tagline 17이 학습자의 17.0을 먼저 말함(LOW)

## 재확인 (2026-12-04, Opus — 리뷰어 제안과 다르게 둔 값 7건)

- 결과: 7건 모두 **통과**, 범위 밖 참고 LOW 1·NIT 3. 원문은 기억에 기댄 판정이 섞여 있다(재확인자가 「기억」으로 표시).
  1. order 4 why — 통과(사실, 새 줄과 맞음). 범위 밖 LOW: 리뷰어 값 줄 3 `Once the count is done…`이 줄 2를 가리키지 않아 **2↔3 교환이 성립**(`Next,`는 어느 줄 뒤에도 붙음) → 재확인자 제안 값으로 고침: 줄 3 `Once the count includes the stand, everything on the field is accounted for.`(「스탠드까지 카운트에 들어가면 필드 위 물품이 전부 파악돼요」), why 「기구를 배열하고 스탠드까지 놓아야 카운트가 필드 전체를 담고, 그렇게 전부 파악된 뒤에 팀과 배치를 공유해요.」 같은 재확인자가 다시 보고 NIT로 줄 3을 한 번 더 고침: `the count includes the stand`도 스탠드를 센다는 말로 읽힐 여지가 반쯤 남음 → `Once what's on the stand is counted, everything on the field is accounted for.`(「스탠드 위 물품을 세고 나면 필드 위 물품이 전부 파악돼요」), why는 그대로. 인접 교환 1↔2(`Next,`가 맨 앞)·2↔3(스탠드를 센 뒤 차림, `the stand`가 앞말 없이 나옴)·3↔4(「전부 파악됐으니」가 카운트 앞) 모두 막힘
  2. order 0 줄 3 ko — 통과. NIT로 0.4 ko와 같은 「떨어져 있어 주세요」로 맞춤
  3. 뉘앙스 2·2 ko — 통과. NIT로 order 2 줄 1 ko도 「밀봉 상태를 점검할게요」로 맞춤. why·notes의 「봉인」은 뜻이 같아 둠
  4. 0.0 빈칸 — 통과(근거 코드 확인, 리뷰어 대안 `opening ← folding/washing/weighing`은 오히려 장면 밖 오답)
  5. 장면과 동떨어진 decoy 15곳 — 통과(이번에 고칠 것 0). 모든 자리에 넣어 조립해 본 결과 위험한 지시나 ko에 맞는 문장 0건. **바로잡음:** 「이번 묶음 전부터 있던」 것은 이 부류이고 값은 묶음 10에서 썼다(origin/master의 이 주제는 v44라 decoy가 없음). 같은 부류가 다른 OR 주제 약 15곳에 있어 OR 전 주제 일괄 정비로 넘긴다. 이 주제의 범위는 15곳 + 리뷰어 목록 밖 7곳(3.0·8.3·13.4·15.2·18.4·20.0·20.2) + 장소 구 20.4 `in the hallway`, decoy 전용 낱말 되풀이(music·wall clock·hallway 4회, room 5회 — W18은 같은 문자열만 셈). 고칠 때는 안전을 지는 조각의 자리가 아닌 곳에 넣는다(12.0 `the wall clock` 자리에 같은 분야 decoy를 넣으면 감시 대상 바꾸기가 되어 오히려 안전 실패 — 예 `as the microscope`).
  6. 2.0 ko — 통과(주제 단어 w-pack의 뜻이 「멸균 팩」)
  7. 뉘앙스 10·1 who — 통과(역할 모순 아님, 상황 10 답과 무관). 상황 10 답에 따라 함께 바뀔 곳: 장면 1, slider 10 cue·why, 10.3, order 10 줄 2
- 반영 뒤: 주제 검사 통과·경고 0, keyPhrase 63/63, changes 116.

## 결과 검토 오너 답 반영과 재확인 (2026-12-04, Fable — 상황 10)

- 오너 답(2026-12-04 「추천대로·묶음 11 시작」, 중재자 경유): §5의 상황 10 평상복 전제를 이번 PR에서 고친다. persona를 「수술복은 입었지만 스크럽하지 않은 견학자」로, keyPhrase 10.0~10.2는 두고 비keyPhrase 10.3·slider 10·context 10·1 장면 1·order 10 줄 2와 그 오답을 맞춘 뒤 다른 모델로 재확인한다. tagline 17은 후속(7·9·18·20과 함께).
- 메인 세션이 쓴 값(`or/_owner_or-sterile-field.py`, seed `or/seed-or-sterile-field-r2.yaml`): 10.3 `Unscrubbed observers can't come this close to the field.`(리뷰어 제안 `Unscrubbed visitors …`와 달리, 단어 은행에 있는 w-observer를 태그하려고 observers), ko·chunks·words·why·오답, −w-street·w-close 예문, slider 10 cue·why, context 10·1 장면 1 who·en, order 10 줄 2, persona.sub 「수술복 차림 견학자」.
- 재확인(Fable, 작성자와 다른 모델, 읽기만 함, 사실 판정은 모두 기억 — AORN 원문 미확인): **조건부 통과** — 환자 안전을 해치는 값과 사실 오류는 없고, 평상복 전제는 문자열로 지워졌다.
  - [MEDIUM] context 10·1 장면 1(ok)이 된 `Unscrubbed observers…`가 같은 카드의 why 「전문어보다 쉬운 말로」와 부딪힌다. 상대는 수술복을 입고 있어 `unscrubbed`를 「스크럽복을 안 입은」으로 듣고 자기는 해당 없다고 여길 수 있다. 제안 (가) 10.3·장면 1을 2인칭 `You're not scrubbed in, so you can't come this close to the field.`로(오답 다시 씀, order 줄 2도), (나) 문장은 두고 context why만 맞춤. **반영: (나)** — 오너가 승인한 문형 안에서 고칠 수 있고 재확인자 값을 그대로 쓸 수 있어서. why 「뜻은 셋 다 '가까이'예요. 견학 온 사람에게는 위험 구역을 길게 설명하기보다, 규칙 한마디와 함께 어디까지 올 수 있는지 짧게 말해요.」 (가)와 scrubs/scrubbed 혼동은 후속 후보로 넘김(README OR 묶음 10).
  - [LOW] 10.3 tag 「복장 기준」 — 평상복 전제의 마지막 흔적. **반영:** 「접근 규칙」.
  - [LOW] 10.3 오답① 「참관자도 수술 내내 마스크를 계속 쓰고 있어야 해요.」 — 틀이 정답과 달라 모양만으로 걸러지고 바꾼 자리가 en에서 들리지 않는다. **반영:** 「스크럽하지 않은 참관자는 마취기에 이렇게 가까이 올 수 없어요.」(27자/정답 26, 거짓 규칙, 따라 해도 해가 없음).
  - [LOW] 10.3 오답②·ko의 「스크럽하지 않은」 중의성 — 새 전제에서 오답②는 거짓 규칙이 맞고 why 첫 문장이 구분을 풀어 주므로 그대로 둠((가)를 택하면 함께 사라짐).
  - NIT: persona.sub에 오너 표현의 「스크럽하지 않은」이 빠짐 → **반영:** 오너 표현 그대로(`or/seed-or-sterile-field-r3.yaml`, persona.sub에는 길이 관례가 없음 — 다른 부서에 60자 넘는 값도 있음). 그대로 둔 NIT: 견학자·참관자·visitor·observers가 섞임(w-observer cue가 묶어 줌), `unscrubbed`에 단어 카드 없음(V3 충족), slider 10 why 첫 절이 10.3 why와 비슷함, 오답 쪽의 나가기·입구 낱말 쏠림(바뀌지 않은 값 — decoy 일괄 정비 후보).
  - 통과로 판정한 것: 10.3 why의 사실, 3인칭 규칙문(흔한 완곡, 무례하지 않음), tagline 10, keyPhrase 10.0~10.2(새 전제에서 사실과 달라지거나 위험해진 것 없음), 10.4·swap 10·2, 10.3 빈칸(field만 맞음)·decoy `to the entrance`(위험하거나 ko에 맞는 조립 없음), slider 10, context 10·1 장면 2·3(`non-sterile attire`는 수술복에도 사실), order 10 인접 교환 셋 모두 막힘, 단어 은행(w-observer 태그, w-street 참조 없음, w-close 예문), 정본 일치.
- 반영 뒤: 주제 검사 통과, keyPhrase 63/63, changes 119(세 값 모두 V16 필드 아님), 정본에서 바뀐 것은 상황 10뿐.
