# or-anaphylaxis — 독립 리뷰 3 (상황 14~20)

리뷰어: Fable(작성자와 다른 세션). 대상: `REVIEW-input-or-anaphylaxis-3.md`와 `merge/or-anaphylaxis.yaml`의 상황 14~20, `B-facts-or-anaphylaxis.md`의 같은 범위. 파일은 읽기만 했다. 검토 B의 상황별 지적(14~20)은 열지 않았다.
판정 기준은 `fix-or-anaphylaxis-B.md` 「판정 기준」, `lesson_author_brief.md` v46 절, `TASK.md` B 절, `BRIEF.md` 공통 1~8, `owner-decisions.md` 머리의 선 일곱이다.
제안 값은 모두 `verify_lesson_content.py`의 `length_tell`(V20)과 `check_theme_repetition`(W18·W19)에 넣어 돌렸고 위반 0이다. 다만 제안을 다 넣으면 오답 전용 어간 「들어·시각·다시」가 상한 5에 닿는다. 다른 범위 리뷰어의 제안과 합칠 때 다시 세어야 한다.

## 0. 요약

- **CRITICAL 0 · HIGH 1 · MEDIUM 4 · LOW 7 · NIT 2**
- 종합 판정: **HIGH 1건(14.3 오답②)과 MEDIUM 4건을 고친 뒤 내보낼 수 있다.** 범위 안의 새 keyPhrase 11문장과 새 seed 7상황에서 역할 뒤집힘, 그 사람 앞 3인칭, 질문이 통보로 바뀐 오답, 이어지는 문장끼리 정답이 겹치는 곳은 찾지 못했다.
- 「50 아래면 압박」은 Stanford 매뉴얼과 ANZAAG·ANZCA 카드 원문에서 직접 확인했다. 17.0 why·17.2 why·17.3 en·why·order 17·slider 17이 모두 같은 기준을 말한다.
- 유지 문장 판정: **17.0 충분히 보완됨, 15.2 충분히 보완됨**(§4).

## 1. 고칠 것

### [HIGH] 14.3 오답② — 기도 증상을 「남아 있을 수 있는 것」으로 가르친다 [안전·잘못된 안심]
- 지금: 「아직도 목이 조이는 느낌이 조금 남아 있을 수 있어요.」
- 문제: 장면은 「환자가 좋아 보여서 신규 간호사가 퇴실 서류를 시작하려는」 때다. 이 문장은 목 조임(기도 증상)을 예상되는 잔여 증상처럼 말한다. 같은 상황의 order 14 줄 3·4는 「숨 답답함」을 듣는 즉시 마취과에 연락하라고 가르치므로 서로 어긋난다. 오답이라도 학습자는 읽고 듣는다(브리프 「잘못된 안심」은 바꾸면 안 되는 것). 사실문으로서도 근거를 찾지 못했다(§3).
- 제안: 「이상성(두 단계) 반응은 원인 약을 다시 안 써도 일어날 수 있어요.」
  - 정답과 같은 틀이고 들리는 자리(`even after she looks fine`)만 다르다. 이상성 반응의 정의(재노출 없이 재발) 그대로라 사실이고, 감시를 줄이는 말이 아니다. 길이 26 / 26·28.

### [MEDIUM] 19.2 오답①②·20.1 오답① — 「~는 사이」가 오답에만 있다 [모양 단서]
- 주제 전체에서 「사이」는 정답 ko 0회, 오답 4회(16.2①·19.2①·19.2②·20.1①)이고 넷 다 교체 단계에서 새로 쓴 값이다. 메인 세션의 표지 목록에 없는 새 표지다.
- 19.2가 가장 나쁘다. 정답 「승압제를 쓰는 **동안** …」, 오답 둘 「승압제를 쓰는 **사이** …」라 셋 가운데 혼자 다른 것이 정답이다. 20.1도 정답 「지키는 동안」 / 오답① 「지키는 사이」로 같은 자리만 다르다.
- 제안
  - 19.2 ① 「승압제가 들어간 뒤의 수액량은 제가 계속 셀게요.」 ② 「승압제를 쓰는 동안 맥박과 포화도는 제가 부를게요.」(22 / 21·22)
  - 20.1 ① 「마취과가 기도를 지키는 동안 점적 펌프의 속도를 읽으세요.」(23 / 25·19)
  - 16.2 ①은 그대로 둬도 된다(「사이」 1회만 남는다).
  - 이렇게 하면 「동안」이 정답 4 / 오답 5에서 4 / 7이 된다. 한 문장 안에서 정답만 다른 꼴보다는 낫다고 봤다.

### [MEDIUM] 새 빈칸 8문장 — 선택지가 장면과 동떨어진 말이다 [BRIEF 공통 4, 브리프 파일럿 2번]
- 15.0 `carpet·survey`, 16.2 `sideways·upstairs·east`, 17.2 `calendar·hallway·wallpaper`, 18.2 `musical`, 19.0 `portable·alphabetical·varnished`, 19.1 `sun·road·door`, 19.2 `brochure·melody·stairwell`, 20.1 `knitted·upholstered·alphabetized`.
- BRIEF 공통 4는 「수술실·회복실에서 쓰는 낱말이지만 그 자리에서는 분명히 틀린 말」을 요구한다. 교체 단계는 검토 B가 본 같은 분야 낱말(16.2 `aside·ahead·alone`, 17.2 `linen·trash·inventory`, 19.2 `laxative·antacid·vitamin`, 18.2 `dental`)을 오히려 우스운 말로 바꿨다. 17.2의 `hallway`는 정답 `airway`와 소리만 닮은 보기다(TASK 실패 6번). 읽기만 해도 정답이 남는다.
- 검토 B의 판정 기준은 우스운 보기를 통과시키고 수만 셌으므로, 그 기준으로는 결함이 아니다. BRIEF 공통 4 기준으로 올린다.
- 제안(정답 칸 위치 그대로, 넣어 읽어도 다른 지시·보고가 되지 않는지 확인, W18 통과)
  - 15.0 `label·drape·consent` / 16.2 `aside·ahead·alone` / 17.2 `linen·trash·inventory` / 18.2 `dental·visual·verbal`
  - 19.0 `sterile·fasting·draped` / 19.1 `acid·nerve·sun` / 19.2 `laxative·antacid·vitamin` / 20.1 `draped·scrubbed·gowned`
  - 피한 것: 18.2 `nasal·oral`(실제 있는 기도 기구라 정답 둘), 19.0 `stable`(거꾸로 된 보고), 19.1 `calcium·channel`(글루카곤을 실제로 고려하는 약), 20.1 `clamped·capped·labeled`(위험하거나 그럴듯한 다른 지시).

### [MEDIUM] 20.4 오답① — 부를 사람과 넣는 사람이 틀리다 [역할]
- 지금: 「이송하면서 에피를 쓰면 저를 바로 부르세요.」
- 문제: 새 상대는 동료 간호사다. 「에피를 쓰면」은 동료가 이송 중에 혼자 에피를 넣는 말로 읽히고, 그때 부를 사람이 마취과가 아니라 순회간호사(학습자)다. order 20은 둘이 함께 떠나는 장면(`before we leave`)이라 「저를 부르세요」도 맞지 않는다. 옛 상대(마취간호사)에게 쓴 말이 남은 것이다.
- 제안: 「이송하면서 에피가 들어가면 시각을 불러 주세요.」(19 / 21·17). 넣는 사람을 정하지 않고, 정답 행동(준비 확인) 뒤 단계다.

### [MEDIUM] order 14 줄 4 — 연락할 때를 「환자가 말한 세 증상」으로 좁힌다 [안전]
- 지금: `If she mentions any of those three, call anesthesia right away.`
- 문제: 줄 3은 `Those include …`(예시)인데 줄 4가 `those three`로 닫아, 신규 간호사가 그 셋을 환자가 **말할 때만** 연락하는 것으로 배운다. 재발의 흔한 첫 징후는 혈압 저하처럼 모니터에서 먼저 보이는 변화다(검토 A §0 F17, NAP6). 검토 A가 준 값도 `any of them`이었다.
- 제안: `If she mentions any of those, or her numbers change, call anesthesia right away.`(14낱말) / ko 「그중 하나라도 말하거나 수치가 변하면 바로 마취과에 연락하세요.」 줄 3↔4를 바꾸면 `those`가 가리킬 말이 없어 순서는 그대로 하나다.

### [LOW] 16.1 ko — 「몇 분마다」가 아직 간격을 묻는 말로 읽힌다
- 지금: 「반응이 없으면 몇 분마다 반복하는 걸로 할까요?」
- 판정: 글로만 보면 「몇 분 간격으로 할까요?」(의문사)로 읽는 쪽이 오히려 자연스럽다. 「~는 걸로 할까요」를 붙여도 뜻이 하나로 정해지지 않는다. 오답②의 「몇 번」(의문사)이 옆에 있어 더 그렇게 읽힌다.
- 제안: ko 「반응이 없으면 수 분마다 반복할까요?」, 오답② 「몇 번 반복했는지 제가 세어 볼까요?」(「함께」 삭제, 길이 16 / 17·15). `w-repeat`·`w-respond`의 exKo도 같은 값으로 맞춘다.
- 지침의 간격과 `every few minutes`의 차이는 §5-1.

### [LOW] order 16 줄 2 — 되읽은 사람이 스스로 「맞다」고 닫는다
- 지금: `Copy, reading that dose back — it matches your syringe label.`
- 문제: 16.2 why는 「되읽은 용량에 맞다는 답까지 들어야 closed-loop」라고 가르치는데, 이 줄은 학습자가 남의 주사기 라벨을 보고 스스로 확인을 끝낸다. 줄 3이 곧바로 `It's in`이라 넣는 사람의 확인이 카드에 없다.
- 제안: `Copy, reading that dose back — tell me if I have it right.` / ko 「알겠어요. 그 용량을 되읽을게요. 맞는지 말씀해 주세요.」
- 줄 1 `tell me the dose before you push it`과 16.0 `Tell me when you push epi`는 어긋나지 않는다. 용량은 넣기 전에 듣고 되읽고(줄 1·2), 시각은 넣는 순간에 잡는다(줄 3, 16.0). 서로 보완한다.

### [LOW] 17.3 why — 기준의 적용 범위가 없다
- 「맥박이 있어도 수축기 50 아래면 압박」은 수술 중 아나필락시스 지침의 기준이다(§3). 일반 BLS는 맥박이 없을 때 시작한다. en이 조건 없이 말하므로 why에 한마디를 넣으면 다른 장면으로 넓혀 배우지 않는다.
- 제안 why: 「수술 중 아나필락시스에서는 맥박이 없을 때만이 아니라, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요.」

### [LOW] 19.2 ko ↔ `w-alongside` 「함께」 — 헷갈릴 만하다(약)
- 단어 카드와 why는 「함께」라고 가르치는데 문장 ko는 「쓰는 동안」이라 카드의 뜻이 예문에 보이지 않는다.
- 제안(선택): ko 「승압제와 함께 수액도 제가 계속 흘려보낼게요.」, 오답① 「승압제와 함께 들어간 수액량도 제가 셀게요.」, 오답② 「승압제를 쓰는 동안 맥박과 산소 포화도를 부를게요.」(20 / 19·22). 이 값을 쓰면 위 「사이」 항목의 19.2 제안 대신 이것을 쓴다. `w-alongside`·`w-pressor`의 exKo도 맞춘다.

### [LOW] 20.1 ko ↔ `w-secure` 「확보하다」 — 헷갈릴 만하다(약)
- 카드의 뜻은 「확보하다」(예문 18.3)인데 20.1 ko는 「기도를 지키는」이다. 20.1의 words에 `w-secure`가 들어 있어 같은 낱말의 뜻이 둘로 보인다.
- 제안(선택): ko 「마취과가 기도를 확보해 두는 동안 지속 점적을 유지하세요.」, 오답① 「마취과가 기도를 확보해 두는 동안 점적 펌프의 속도를 읽으세요.」, 오답② 「지속 점적이 걸린 폴대를 침상 머리 쪽에 고정하세요.」(②를 늘리지 않으면 V20에 걸린다). why의 「기도는 마취과가 지키고」는 그대로 둬도 된다.

### [LOW] order 20 줄 1 — `their charge nurse`가 누구인지 모호하다
- `Anesthesia wants ICU, not PACU — can you call their charge nurse?`에서 `their`가 ICU·PACU·마취과 어느 쪽으로도 읽힌다. ko도 「책임간호사에게」뿐이다.
- 제안: `… — can you call the ICU charge nurse?` / ko 「… 중환자실 책임간호사에게 전화해 주시겠어요?」

### [LOW] 18.3 오답① 「부은 기도에는 평소보다 가는 튜브도 쓰여요.」 — 출처 확인 못 함
- 지시문의 확인 목록에는 없지만 18.3에서 임상 사실을 말하는 쪽은 이 문장이다. 부은 기도에 작은 튜브를 준비한다는 것은 널리 가르치는 내용이라고 기억하지만(원문 확인 없이 기억에 기댄 판정), 검색에서 직접 권고한 지침 문장은 찾지 못했다. keyPhrase 18.1(`a smaller tube`)이 같은 내용을 이미 말하므로 새 사실은 아니다. 고치라는 것은 아니고 「확인 못 함」으로 남긴다.

### [NIT] 15.0 오답② — 앞 절이 정답·오답①과 다르다
- 정답과 ①은 「마취과에서 아나필락시스 쇼크라고 해요.」, ②만 「마취과가 쇼크라고 해요.」다. 길이를 맞추려 줄인 것으로 보인다. 앞 절을 정답과 같게 쓰면 오답 둘이 모두 정답보다 길어져(27 / 29·30) 그대로 두는 편이 낫다. 기록만 한다.

### [NIT] `w-back` 「되짚어(다시)」·`w-assign` 「배정하다」 — 헷갈리지 않는다
- 16.2 「되읽을게요」는 `read … back` 전체의 번역이고 카드의 cue(「들은 것을 상대에게 되돌려 줄 때」)와 맞는다. 17.2 「역할을 나눕시다」도 `assign roles`의 자연스러운 번역이고 카드 cue(「누가 무엇을 할지 정해 줄 때」)와 맞는다. 둘 다 고치지 않아도 된다.

## 2. 상황별 판정 — seed와 역할

| 상황 | tagline·persona | 문장·뉘앙스·order의 역할 |
|---|---|---|
| 14 이상성 반응(신규 회복실간호사) | 그대로. 질문 → 14.0(이유) → 14.1(답)으로 이어지고 order 줄 1이 `Not yet`으로 받는다. persona 값이 학습자를 묘사하지 않는다 | 맞음. 고칠 곳은 14.3 오답②(HIGH)와 order 14 줄 4(MEDIUM). swap 14·2 `anesthesia clears her`는 신규 간호사에게 하는 말이라 3인칭이 맞다 |
| 15 쇼크(동료 간호사) | 그대로. `what's going on in here?`에 15.0이 바로 답한다 | 맞음. swap 15·2의 이름이 새 상대 `Steven`과 맞다. order 15는 네 줄 모두 동료에게 맡기는 말이고 에피는 `the epi they're asking for`로 마취과의 요청을 밝힌다 |
| 16 에피 투여(마취간호사) | 그대로. 「기록할 사람」을 찾는 말에 16.0이 응한다(선 2) | 맞음. 넣는 사람(마취간호사)과 적고 되읽는 사람(학습자)이 문장·오답·뉘앙스·order에서 한 번도 뒤집히지 않는다. en 어디에도 `anesthesia` 3인칭이 없다. 고칠 곳은 order 줄 2(LOW)와 16.1 ko(LOW) |
| 17 CPR 준비(동료 간호사) | 그대로. `where do you want me?` → 17.0 → order 줄 1 `Right here —`로 이어진다 | 맞음. 17.2 `anesthesia owns the airway`는 동료에게 하는 말이라 괜찮다. slider·context·swap은 마취과 의사에게 하는 장면으로 따로 적혀 있고 내용이 맞다 |
| 18 기도 부종(마취 테크) | 그대로. 상황을 묻고 가져올 것을 받는 사람에게 18.0(상황)·18.1(카트)·18.2(대비)가 모두 맞는다 | 맞음. 테크에게 시키는 것은 카트·튜브·세트 준비뿐이고 튜브 크기는 order 줄 3에서 마취과가 부른다. context 18·1 첫 장면도 「마취 테크에게」로 바뀌어 있다 |
| 19 난치성 쇼크(마취과 의사) | 그대로. 「다음 준비를 도와 달라」에 묻기(19.0·19.1)와 「내가 하겠다」(19.2)로 응한다 | 맞음. 의사 앞에서 `anesthesia`·「마취과」로 부르는 en·ko·오답이 없다(why의 「마취과가 정해요」는 해설이라 괜찮다). 고칠 곳은 19.2 오답(MEDIUM) |
| 20 이송(동료 간호사) | 그대로. PACU를 묻는 말에 20.0과 order 줄 1이 「중환자실」로 바로잡는다 | 대체로 맞음. 고칠 곳은 20.4 오답①(MEDIUM, 옛 상대의 흔적), order 줄 1(LOW) |

**메인 세션이 표시한 값의 판정**
- **17.3 en·오답·why·order 17 줄 4·17.2 why**: 같은 기준을 말한다. 「50 아래」는 원문 둘에서 확인했다(§3). 17.2 why 「압박할 때가 되면」은 수치를 되풀이하지 않지만 어긋나지 않는다. 17.3 오답 둘은 압박을 시작한 뒤의 말이고 사실이다.
- **15.0 오답①②**: 헷갈리지 않는다. 둘 다 정답 행동 **뒤** 단계(뽑은 뒤 되읽기, 넣은 뒤 세기)이고 방금 들어온 동료에게는 순서상 아직 할 수 없는 말이다. 들리는 자리(`get the epi drawn`)도 다르다. order 15 줄 1과 15.0은 앞 절이 같고 뒤 절(도움 요청 / 에피 뽑기)이 다르다. 서로의 오답은 아니고, 줄 1이 도움 요청을 앞세워 15.2를 보완한다(§4).
- **16.0 오답①**: 정답 둘이 아니다. 뒤 절이 「모두에게 다시 전할게요」(알리기)와 「용량과 시각을 기록할게요」(적기)로 뜻이 갈리고 en에서 들린다. 역할도 뒤집지 않는다.
- **16.1 ko**: 아직 두 뜻으로 읽힌다(§1 LOW).
- **18.2 why·오답①**: why 「외과적 기도를 쓸지는 의사들이 정해요」는 맞다. 오답① 「준비한 세트를 옮기세요」는 준비가 끝난 뒤의 다음 단계라 검토 B 기준(뒤 단계 통과)으로 통과다. `in case`를 「필요해지면 그때」로 되돌리는 오답도 없다.
- **19.0·19.1·19.4**: 간호사가 약을 고르는 말로 읽히지 않는다. 셋 다 `do you want`·`Should we`로 의사에게 묻고 why가 결정자를 밝힌다. 19.0(어느 점적)과 19.4(두 번째 승압제)는 「반응 없음 + do you want」로 틀이 같지만 묻는 내용이 달라 서로의 오답이 되지 않는다. 19.1은 근거(베타차단제)를 대는 다른 연습이다.
- **14.0·14.3 오답**: 14.0 오답 둘은 감시를 줄이는 말이 아니고 사실이다(§3). 14.3 오답②만 잘못된 안심이다(§1 HIGH). order 14의 증상 셋(가려움·숨 답답함·어지러움)은 맞고, 줄 4의 좁힘만 고친다.
- **단어 카드 넷**: `w-secure` 약하게 헷갈림, `w-alongside` 약하게 헷갈림, `w-back`·`w-assign` 헷갈리지 않음(§1).

## 3. 출처 확인

확인 수준: **원문 읽음** = PDF 본문을 텍스트로 뽑아 직접 읽음 / **검색 요약** = 검색 도구의 요약만 봄 / **확인 못 함**. 조회일 2026-12-24.

| 항목 | 값 | 출처 | 확인 수준 | 판정 |
|---|---|---|---|---|
| 「50 아래」(17.0·17.3 why, 17.3 en, order 17 줄 4) | 맥박이 없거나, 맥박이 있어도 수축기 50 미만이면 압박 | Stanford Emergency Manual V4.4 Anaphylaxis: `Check pulse. If no pulse or SBP < 50 mmHg: CPR rate 100 - 120 …` https://web.stanford.edu/dept/anesthesia/em/epic-manual.pdf · ANZAAG–ANZCA 성인 즉시 대응 카드: `SBP < 50mmHg • Start cardiac compressions` https://anzca.edu.au/getattachment/e041035a-d4c7-40f6-a2ef-02b1e2f36171/Adult-Immediate-Management | 원문 읽음(둘 다) | 맞음. 수술 중 아나필락시스의 기준이다. NAP6는 이번에 다시 읽지 않았다(검토 A가 원문 확인) |
| 14.0 ① | 지금은 약 덕분에 좋아 보일 수 있어요. | AAFP 2020 「Anaphylaxis: Recognition and Management」(에피네프린이 대사되면서 증상이 돌아올 수 있다) https://www.aafp.org/pubs/afp/issues/2020/0915/p355.html | 검색 요약 | 사실로 볼 수 있음. 감시를 늘리는 쪽의 말이라 안전 |
| 14.0 ② | 처음 반응이 심할수록 더 오래 지켜봐요. | Stanford 매뉴얼 Anaphylaxis 2쪽: `Monitor for at least 6 hr. If severe, biphasic response is more likely so monitor in ICU for 12 - 24 hours` (위 URL) · 2020 실무 지침 초록 https://pubmed.ncbi.nlm.nih.gov/32001253/ | 원문 읽음(Stanford) / 검색 요약(지침) | 맞음 |
| 14.3 ② | 아직도 목이 조이는 느낌이 조금 남아 있을 수 있어요. | 찾지 못함 | 확인 못 함 | **결함**(§1 HIGH). 사실 여부와 별개로 기도 증상을 정상처럼 말한다 |
| 17.0 ② | 압박을 시작하면 지치기 전에 교대하세요. | Stanford 매뉴얼: `Rotate compressors with rhythm check every 2 min` · AHA BLS 요약(2분마다 또는 지치면 더 일찍) https://cpr.heart.org/-/media/CPR2-Files/Course-Materials/2020-BLS/2020-Course-Materials/Summary-of-HighQuality-CPR-Components-for-BLS-Providers_ucm_506678.pdf | 원문 읽음(Stanford) / 검색 요약(AHA) | 맞음 |
| 17.1 ① | 패드가 붙으면 화면의 리듬을 보세요. | Stanford 매뉴얼 Asystole/PEA: `Place defibrillator pads and check rhythm every 2 min` | 원문 읽음 | 맞음 |
| 17.1 ② | 붙인 패드는 손으로 꾹 누르세요. | ZOLL 전극 사용 설명(`Press electrode FIRMLY to the skin`) https://www.zoll.com/resources/correct-pad-placement | 검색 요약 | 맞음(제조사 설명) |
| 17.3 ① | 흉부 압박을 하는 동안에는 깊이와 속도를 그대로 유지하세요. | Stanford 매뉴얼: `CPR rate 100 - 120 compressions/min · Depth ≥ 5 cm` | 원문 읽음 | 맞음. 수치를 쓰지 않아 안전 |
| 17.3 ② | 압박할 때마다 가슴이 다 올라오는지 눈으로 지켜보세요. | Stanford 매뉴얼: `allow chest recoil` · AHA BLS 요약(완전한 이완, 기대지 않기) | 원문 읽음(Stanford) / 검색 요약(AHA) | 맞음. 「눈으로」는 곁에서 봐 주는 사람의 말로 읽으면 된다 |
| 18.0 ① | 목에서 거친 소리가 나고 있어요. | 해당 없음(장면 안의 관찰문) | — | 사실문이 아니다. 기도가 붓는 장면에서 있을 법한 소견이고 덜 안심되는 쪽이라 통과 |
| 18.3 ② | 이 기도는 안쪽에 분비물이 꽤 많아 보여요. | 해당 없음(장면 안의 관찰문) | — | 통과. 다만 순회간호사 자리에서 기도 안쪽은 보이지 않는다. 정답 문장도 같은 자리의 인상이라 결함으로 올리지 않는다 |
| 20.0 ② | 지금 혈압은 승압제로 버티는 중이에요. | 해당 없음(장면 안의 상태 보고) | — | 통과. tagline(`pressure's been holding`)·20.1(`drips running`)과 맞고 덜 안심되는 쪽이다 |
| 20.3 ① | 도착하면 활력을 다시 잽시다. | SCCM 병원 내 이송 지침의 요약(APSF) https://www.apsf.org/article/intrahospital-patient-transport-checklists-adverse-events-and-other-considerations-for-the-anesthesia-professional/ — 도착 뒤 재측정을 적은 문장은 찾지 못함 | 확인 못 함 | 흔한 관행이고 위험하지 않다고 보지만 원문으로 뒷받침하지 못했다 |
| (목록 밖) 18.3 ① | 부은 기도에는 평소보다 가는 튜브도 쓰여요. | 직접 권고한 지침 문장을 찾지 못함 | 확인 못 함 | §1 LOW. 기억에 기댄 판정으로는 맞다 |
| (참고) 16.1 간격 | `every few minutes` | Stanford: `Increase IV dose every 2 min until clinical improvement` · ANZAAG 카드: 정맥 `every 1-2 minutes prn`, 근육 `Every 5 minutes prn` | 원문 읽음 | 틀리지 않지만 정맥 기준으로는 느슨하다(§5-1) |
| (참고) 19.0 약 | epi 또는 norepi 점적 | Stanford: `Start early epinephrine infusion` · `Continue epinephrine infusion. May add vasopressin and/or norepinephrine` | 원문 읽음 | 틀리지 않다. 에피 점적이 먼저이고 노르에피·바소프레신은 더하는 약이다(§5-2) |

## 4. 유지 문장 판정 (오너에게 그대로 올리는 절)

### 17.0 `Pulse is fading, prep for compressions.` — **충분히 보완됨**
- en·ko만 읽으면 「준비」에서 끝난다. 그러나 맥박이 약해지는 순간 동료에게 준비를 시키는 말 자체는 틀리지 않고, 「없어질 때까지 기다리라」는 말도 아니다.
- 같은 상황에서 시작 기준이 네 번 나온다: 17.0 why(「준비에서 멈추지 말고 바로」), 문장 17.3(en에 기준이 있어 듣기·조립·빈칸으로 되풀이 연습한다), order 17 줄 4(맥박이 남은 채 `start compressions now`로 끝난다), slider 17·0 why. 17.2 why도 「압박할 때가 되면 바로」다. 오답 둘은 압박을 미루는 말이 아니다(① 알리기, ② 시작한 뒤 교대).
- 기준 자체는 원문 둘에서 확인했다(§3).
- 남는 약점: why는 답을 확인한 뒤에만 보인다. 롤플레이에 들어가는 seed(제목 「CPR 준비」, brief, goals 1 「순환 허탈에 대비해 CPR을 준비한다」)에는 시작 기준이 없어, 대화 연습은 「준비」까지만 간다. 17.3은 keyPhrase가 아니다.
- 대안(더 확실히 하려면)
  - A. w-prep을 살리는 안: `Pulse is fading — prep to start compressions on anesthesia's call.` / chunks `Pulse` / `is fading` / `— prep to start compressions` / `on anesthesia's call` / `.` / ko 「맥박이 약해지고 있어요. 마취과가 부르면 바로 압박을 시작할 수 있게 준비하세요.」 단점: 10낱말로 길다. words에 w-anesthesia를 더한다.
  - B. 짧은 안: `Pulse is fading — get ready to start compressions.` / chunks `Pulse` / `is fading` / `— get ready` / `to start compressions` / `.` / ko 「맥박이 약해지고 있어요. 바로 압박을 시작할 수 있게 준비하세요.」 단점: w-prep의 쓰임이 0이 된다(카드를 지우거나 예문을 옮겨야 한다).
  - C. en은 두고 seed만: goals 1을 「순환 허탈에 대비해 CPR을 준비하고, 마취과가 부르면 바로 시작한다」로. 문장을 바꾸지 않고 롤플레이의 빈 곳만 메운다. **셋 가운데 이것을 권한다.**

### 15.2 `Call for help and start the algorithm.` — **충분히 보완됨**
- en 자체는 도움 요청을 맨 앞에 둔다. 늦어 보이는 것은 문장이 아니라 keyPhrase 셋 가운데 세 번째라는 자리다.
- 보완: why(「도움은 쇼크라는 말을 들은 순간 부르고」), order 15 줄 1(`please call for help right now`가 첫 줄이고 카드 why가 「사람을 부르는 일이 맨 먼저」), slider 15·0과 swap 15·2가 둘 다 도움 부르기 연습이다. 오답 둘은 도움이 온 뒤의 말이라 요청을 미루지 않는다. Stanford 매뉴얼도 첫 줄이 `Inform team · Call for code cart`다(원문 읽음).
- 남는 약점: 15.0과 order 줄 1은 앞 절이 같은데 첫 부탁이 다르다(에피 뽑기 / 도움 요청). 롤플레이가 keyPhrases 배열 순서(15.0 → 15.1 → 15.2)로 흐르면 도움 요청이 세 번째가 된다. 「알고리즘을 시작」하는 주체가 마취과라는 점은 why에만 있다.
- 대안
  - A. en은 두고 seed의 keyPhrases 배열에서 15.2를 맨 앞으로 옮긴다(문장·카드는 그대로). **이것을 권한다.** 배열 순서가 롤플레이 프롬프트에 쓰이는지는 확인하지 않았다.
  - B. `Call for help first, then start the algorithm.` / chunks `Call for help` / `first` / `, then start` / `the algorithm` / `.` / ko 「먼저 도움을 요청하고, 그다음 알고리즘을 시작하세요.」 단어 카드는 그대로다.

## 5. 오너 확인 (keyPhrase en·seed 방향 — 고칠 것에 넣지 않음)

1. **16.1 `every few minutes`** — 정맥 에피네프린의 지침 간격은 1~2분(ANZAAG 카드)·2분(Stanford)이고 근육 주사는 5분이다(모두 원문 읽음). `few minutes`는 틀리지 않지만 정맥 기준으로는 느슨하고, ko의 의문사 문제(§1)도 이 표현에서 나온다. 대안: `If she doesn't respond, how soon do you want to repeat it?` / chunks `If she doesn't respond` / `, how soon` / `do you want` / `to repeat it` / `?` / ko 「반응이 없으면 얼마 뒤에 반복할까요?」 간격을 넣는 사람에게 묻는 말이 되어 수치 없이도 지침과 어긋나지 않고 ko 뜻이 하나가 된다. 유지해도 사실 오류는 아니다.
2. **19.0 `an epi or norepi drip`** — Stanford 원문은 에피 점적을 먼저 시작하고 노르에피·바소프레신을 더할 수 있다고 적는다. 둘 중 하나를 고르게 묻는 꼴은 결정 요청서가 이미 단점으로 적었다. 새 대안은 내지 않는다.
3. **seed 17 goals 1**과 **seed 15 keyPhrases 배열 순서** — §4의 대안 C·A.
4. **tagline 17 `The code cart's here`** — order 17 줄 1과 17.4가 그 뒤에 `call the code`를 말해, 카트가 코드 호출보다 먼저 온 장면이 된다. 있을 수 있는 일이라 고치자는 것은 아니다. 걸리면 `I heard you need hands — where do you want me?`가 있다.

## 6. 점검했지만 잘 처리된 부류

- **안전**: 14~20의 오답 70개·빈칸·decoy를 넣어 읽었다. 에피네프린·도움 요청·압박·원인 중단을 미루는 말, 정맥로를 빼는 말, 간호사가 약·용량·경로·산소를 정하는 말, 원인 약을 다시 쓰는 말은 14.3 오답② 말고 없다.
- **새 keyPhrase 11문장**(15.0·15.1·16.0·16.1·16.2·17.2·18.2·19.0·19.1·19.2·20.1): 질문 꼴 문장(16.1·19.0·19.1)의 오답 여섯이 모두 질문 꼴이고 통보로 바뀐 것이 없다. 15.0·15.1, 16.0~16.2, 19.0~19.2의 정답이 서로의 오답으로 쓰이지 않는다.
- **정답 둘**: 오답이 정답과 같은 행동을 말하는 곳, 빈칸에서 장면상 맞는 다른 보기, decoy를 넣어 ko에 맞는 다른 문장이 되는 곳은 없다.
- **decoy**(다시 자른 14.2·17.1·18.0 포함 35문장): 자리마다 넣어 읽은 문장이 위기에서 처치를 대신하는 지시가 되는 것은 없다. 대부분 우스운 말이다(검토 B 기준으로 통과).
- **길이**: 오답 둘이 모두 정답보다 긴 문장은 범위 안에 없다(공백 뺀 글자 수).
- **order 7장**: 인접 교환 21쌍이 모두 부자연스럽고 줄이 앞 줄을 가리키는 말로 묶여 있다. `And·Also·Then`으로 시작하는 줄이 없다. 네 줄 모두 학습자의 말이다.
- **공통 선**: 학습자의 첫 문장과 order 첫 줄이 새 tagline의 상황 서술을 되풀이하는 곳, 요청받지 않은 약을 「준비됐다」고 말하는 곳, 진단이나 실패를 학습자가 먼저 선언하는 곳은 없다(15.0은 `Anesthesia says`, 18.0은 why가 마취과의 소견이라고 밝힌다).
- **why**: 범위 안 35문장에서 사실과 다른 말이나 ko를 되풀이하기만 하는 why는 없다. 14.1·14.4 「병원 기준과 마취과 지시」, 16.3·19.3·19.4 「마취과가 정해요」가 들어 있다.
- **단어 예문**: 범위 안의 바뀐 카드(anaphylactic·shock·draw·repeat·respond·back·closed-loop·assign·role·own·surgical·intubate·refractory·norepi·drip·consider·glucagon·beta blocker·alongside·pressor)의 example·exKo가 새 en·ko와 같다.

## 7. 건수와 종합 판정

| 심각도 | 건수 | 항목 |
|---|---|---|
| CRITICAL | 0 | — |
| HIGH | 1 | 14.3 오답② |
| MEDIUM | 4 | 19.2·20.1 「사이」 / 새 빈칸 8문장 / 20.4 오답① / order 14 줄 4 |
| LOW | 7 | 16.1 ko / order 16 줄 2 / 17.3 why / 19.2 ko↔w-alongside / 20.1 ko↔w-secure / order 20 줄 1 / 18.3 오답① 출처 확인 못 함 |
| NIT | 2 | 15.0 오답② 앞 절 / w-back·w-assign |

**종합 판정: HIGH 1건과 MEDIUM 4건을 고치면 상황 14~20은 내보낼 수 있다. 유지 문장 17.0·15.2는 둘 다 「충분히 보완됨」이고, 롤플레이 쪽 빈 곳은 seed 두 군데(§4)로 메울 수 있다.**
