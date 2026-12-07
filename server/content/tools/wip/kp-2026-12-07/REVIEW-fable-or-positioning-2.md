# or-positioning 독립 리뷰(Fable) — 상황 11~20

대상: `merge/or-positioning.yaml` 상황 11~20(문장 60, 뉘앙스 30, order 10)과 `REVIEW-input-or-positioning-2.md`, `B-facts-or-positioning.md`의 범위 안 항목. 파일은 읽기만 했다.

읽는 법
- finding 머리의 `[신규]`는 검토 B 뒤에 새로 쓰였거나 바뀐 값(또는 새 seed·새 chunks 때문에 생긴 문제), `[B 통과 값]`은 검토 B가 본 그대로인 값이다.
- distractorsKo 제안 값은 「길이만 확인」이라고 적은 것을 빼고, 모두 한꺼번에 넣은 상태에서 검사기 함수(`length_tell`, `_ko_stems`)로 V20 길이와 오답 전용 어간 상한(5회, 의문사·숫자 7회)을 다시 계산해 넘는 것이 없음을 확인했다. 한 칸에 대안이 둘이면 둘 다 그렇게 확인했다.
- 「(기억)」은 원문을 다시 열지 않고 기억에 기댄 사실 판정이다. 「(검토 A §0 F1)」처럼 적은 것은 검토 A가 원문으로 확인해 둔 표를 근거로 했다.

## 기계 점검 결과(스크립트)

- V20 길이: 11~20의 오답 120칸 위반 0. 오답 둘 다 정답보다 긴 문장 0(공백 뺀 글자 수).
- 대화 상대 3인칭 호칭: 학습자의 말(문장 en·ko, order 줄, slider scale, swap options)에 `anesthesia`·「마취과」·`the surgeon`·「집도의」를 상대 앞에서 쓴 곳이 없다. 15.4 `Let's tell the surgeon…`은 상대가 마취과 의사라 맞다. 남은 것은 why·notes의 해설과 수술 기록 장면(`anesthesia notified`)뿐이다.
- 단어 은행 연쇄: `w-anesthesia`·`w-brace` 삭제 확인. `w-grab`·`w-fluid` 예문은 새 15.2, `w-concern`·`w-lower`·`w-compartment`·`w-syndrome`은 새 16.2, `w-lose`는 새 17.2, `w-notice`는 새 19.4다.
- 오답 둘 다 사실문인 문장: 11~20에서 4문장(16.5·17.4·17.5·20.5).
- 조건·때 절 표지(정의를 둘로 나눠 셈)
  - 「정답 행동을 마친 뒤의 다음 단계」 꼴(`~았/었으면`·`~고 나면`·`~고 나서`·`~ㄴ 다음에`·`~뒤에`): 11~20에서 오답 17칸(17문장), 정답 ko 0문장. 주제 전체는 오답 27칸, 정답 2문장(5.4·6.5). 지시문이 말한 「약 20칸」과 같은 부류다.
  - 그 밖의 `~면` 조건절(사실문의 「누우면」 「길면」 포함): 11~20에서 오답 36칸, 정답 5문장(11.2·13.1·16.5·17.2·17.5).
- decoy 낱말 되풀이(W18은 같은 문자열만 셈): `light(s)` 6회(9.1·10.3·11.4·12.3·14.4·18.1), `pillow` 6회(0.1·0.5·3.0·8.1·12.0·12.4), `bed` 9회.
- 새 tagline 10개와 빈칸 선택지·decoy·오답 대조: tagline이 말한 것 때문에 정답이 하나 더 생기는 곳은 15.2 빈칸 `tape` 한 곳이다. 나머지 9상황은 없다.

## 주제 단위

- [MEDIUM][B 통과 값] `distractorsKo 모양 단서(11~20 전반)` — 「다음 단계」 꼴이 오답에만 17칸 있고 정답에는 0이다(12.1·12.4·13.2·13.3·15.1·15.3②·15.4·15.5·16.1·17.1·18.1·18.2·18.3②·18.4·18.5·19.1·20.4). 「~았/었으면·~고 나서가 붙은 보기는 오답」이라는 요령으로 듣지 않고 거를 수 있다. 이번 교체로 늘지는 않았다(새로 쓴 15.2·16.2·17.2·20.2·16.5·17.5 오답에는 없다). 제안: 아래에서 고치는 칸(15.1①의 둘째 대안, 16.5①, 14.1①)은 표지 없는 꼴로 쓰고, 다음 손볼 때 17칸 가운데 절반쯤을 「해 없는 세부만 바꾼 같은 틀」로 바꾼다. 잠금·붙잡기·호출 동사는 그대로 남겨야 한다(18.x에서 동사를 바꾸면 안전 시험에 걸린다).

## 11. 체위 변경 관·라인 보호 (마취과 간호사)

- tagline·persona: 그대로. `We're about ready to turn him — anything you need first?`는 마취과 간호사가 순회간호사에게 할 수 있는 첫마디이고, 11.0 `Who's securing the airway during the turn?`과 order 줄 1로 바로 이어진다. 학습자의 말을 먼저 하지 않는다.
- 문장·뉘앙스·order 역할: 맞음. 고칠 곳 없음.
- 점검하고 넘어간 것: 11.3 오답②(새 사실문 `…돌리는 중에 쉽게 꼬여요.`)는 사실이고 안전하다. swap 11 ko `돌리는 동안 튜브와 기도를 맡아 주시나요?`는 정답 en과 맞는다. slider·context의 청자(마취과 간호사)와 notes의 「마취과의 몫」은 해설이라 3인칭 문제가 아니다. order 11은 `Good.`·`During the turn`·`Once he's turned`로 순서가 하나다.

## 12. 압력점 패딩 (수술 테크)

- tagline·persona: 그대로(오너 확인 1건, 아래). `He's positioned — should I start draping?` → 12.0·order 줄 1 `Let's pad every bony prominence before the drapes go on.`으로 자연스럽게 이어진다.
- 문장·뉘앙스·order 역할: 맞음. 내용 결함은 아래.
- [MEDIUM][B 통과 값] `12.3` 오답② `수술포를 덮기 전에 패딩을 끝내 두면 나중에 다시 손볼 일이 없어요.` — 사실이 아니다. 같은 상황의 12.2·12.4·12.5와 swap 12가 「패딩은 한 번 대고 끝이 아니다」를 가르치고, swap 12의 오답 `I padded him already, so we're done.`과 같은 주장이다. 틀린 안심을 사실문으로 읽힌다. 제안: `수술포가 덮인 팔꿈치와 발꿈치는 수술 중에 눈으로 살피기가 어려워요.`
- [LOW][신규] `12.0` decoy `every pillow` — 메인 세션 질문: 자리·모양은 맞고(`Let's pad every pillow.`) ko와 다른 문장이라 그 점은 통과다. 다만 `pillow`가 주제 decoy에 6번째이고 같은 상황 12.4 decoy도 `that the pillow`라 낱말만 보고 걸러진다. 제안: `every table edge`.
- [오너 확인·LOW][신규] `tagline 12` — 수술포를 덮겠다는 테크는 이미 소독 가운을 입은 상태일 가능성이 높은데, order 12 줄 2·3은 그 테크에게 팔꿈치·발꿈치·엉치뼈 패딩(비멸균 부위)을 확인하라고 시킨다. sub를 그대로 두는 결정 안에서는 tagline을 `He's positioned — should I go scrub?`처럼 아직 스크럽 전인 말로 두면 어긋나지 않는다. 방향은 오너 결정이라 확인만 요청한다.
- 점검하고 넘어간 것: 12.0 오답① `뼈가 튀어나온 곳은 두 겹으로 패딩할게요.`(메인 세션 질문)는 통과로 본다. 바꾼 자리가 `every`에서 들리고 뜻(빠짐없이 ↔ 두껍게)이 달라, 「해 없는 세부만 바꾼 같은 틀」이다. 정답 둘이 아니다. 다만 두껍게 겹칠수록 좋다는 근거는 없으니(기억) 재료를 바꾼 `…폼으로 패딩할게요.`가 더 무난하다(선택). 12.5 오답①(B 사실문) `압력점 패딩이 얇아지면 새 패드로 바꿀게요.`는 안전하다. 12.0 새 chunks(`Let's / pad / every bony prominence`)와 빈칸(`soft·swollen·loose`)은 어긋나지 않는다. order 12는 `it`·`those three`로 묶여 순서가 하나다.

## 13. 관절 과신전 방지 (마취과 의사)

- tagline·persona: 그대로. `I'm adjusting his arm and neck — how do you want them?` → 13.0 `Keep the joints in a natural, neutral range.`와 order 줄 1이 그 질문의 답이 된다.
- 문장·뉘앙스·order 역할: 맞음. slider 13의 새 cue·scale(목 하나 → 어깨·팔 → 온몸)은 정답이 하나다. 내용 결함은 아래.
- [HIGH][B 통과 값] `13.1` 오답① `목과 어깨가 과하게 꺾이면 안 돼요.` — 정답 둘. `over-extended`(과신전)는 「과하게 젖혀지다·꺾이다」이고, 이 문장의 why도 「정상 범위를 넘게 젖혀졌다」, order 13 줄 2 ko도 「과하게 젖히지 마세요」라고 옮긴다. 정답 ko `과하게 늘어나면`보다 오답①이 오히려 원뜻에 가깝다. 제안: 오답① `목과 어깨가 과하게 눌리면 안 돼요.`(다른 참인 경고, `over-extended`에서 갈림). 함께 권함: keyPhrase ko를 `목과 어깨가 과하게 젖혀지면 안 돼요.`로(결정 11 범위, `w-extend` exKo도 같이). 오답② `목과 어깨는 과하게 꺾이면 아파요.`는 참인 이유라 그대로 둬도 된다.
- [LOW][신규] `13.2` decoy `so it doesn't beep` — 메인 세션 질문: 자리·모양은 맞지만 `Support the limb so it doesn't beep.`은 장면과 동떨어져 읽기만 해도 걸러진다(팔다리는 울리지 않는다). 제안: `so it doesn't get wet`(같은 자리, 수술실 분야, ko 「늘어지지 않게」와 다른 뜻이고 조립해도 체위를 해치는 지시가 아니다).
- 점검하고 넘어간 것: 13.0 decoy `in a natural, fixed angle`은 정답 조각과 한 군데만 다른 같은 모양이고 `Keep the joints in a natural, fixed angle.`은 ko(중립 범위)와 다른 문장이라 통과. 13.2 오답①(B 사실문) `사지를 지지한 다음에 맥박을 봐 주세요.`는 안전하다. 13.2 빈칸 `cord·hose·pad`는 장면에서 틀린 같은 분야 말이다. order 13은 `That goes for…too`·`Once everything is supported`·`that range`로 순서가 하나다. swap 13 why의 「집도의·마취과와 함께」는 해설이다.

## 14. 장시간 수술 체위 재점검 (순회간호사)

- tagline·persona: 그대로. `This one's turning into a long case — they're only about halfway done.`은 상황만 전하고, 14.0 `It's been a while — let's reassess…`가 학습자의 판단으로 남는다.
- 문장·뉘앙스·order 역할: 맞음. 내용 결함은 아래.
- [MEDIUM][B 통과 값] `14.1` 오답① `바로잡을 발적이나 밀림을 보셨어요?` — 정답 `…발적이나 밀림이 있나요?`와 같은 것을 묻는다. 「묻는 길만 바꾼다」는 허용 꼴이지만, 동료에게 「있나요」와 「보셨어요」는 같은 질문이고 en에 `see`가 없어 들어서 갈리지 않는다. 새 tagline에서는 상대가 아직 아무것도 보지 않았으니 더 그렇다. 제안: `바로잡아야 할 발적이나 밀림을 적어 두셨어요?`
- [MEDIUM][B 통과 값] `14.2` 오답② `자세 확인은 기록에 남아요.`, `14.5` 오답② `교정 내용과 확인한 사람은 기록에 남아요.` — 정답(「자세 확인 내용을 기록할게요」 「무엇을 바로잡았고 누가 확인했는지 기록할게요」)을 주어만 빼고 사실문으로 되풀이한 말이다. 바뀐 자리가 en에서 들리지 않아 정답 둘이다. 제안: 14.2② `자세 확인은 정해진 간격으로 해요.`, 14.5② `교정한 자리는 수술이 끝날 때 다시 살펴봐요.`
- [LOW][B 통과 값] `order 14` 2↔3 — 줄 3 `Let's fix what we find right away.`의 `what we find`는 줄 1 `let's reassess`에도 그대로 붙는다. 「재평가하자 → 찾은 건 바로 고치자 → 고칠 발적이나 밀림 있어요? → 기록할게요」도 자연스럽다. 제안: 줄 3 `If there is any, let's fix it right away.`(ko `있으면 바로 바로잡아요`) — `any`·`it`이 줄 2를 가리키고 답을 「예」로 전제하지 않는다.
- [LOW][신규] `14.0` decoy `It's only been a short while` — 메인 세션 질문: 첫 자리에 넣으면 `It's only been a short while — let's reassess the pressure points.`라는 온전한 문장이 되고, 정답 조각의 뒤집기다(decoy를 반대말로 만들기). ko와는 반대 뜻이라 정답 둘은 아니고 위험한 지시도 아니다. 제안: `It's been a quiet shift`(같은 자리·같은 모양, 뒤집기 아님).
- 점검하고 넘어간 것: 14.2 decoy `the supply check`는 `I'll document the supply check.`이 ko(자세 확인)와 다른 문장이라 통과. 14.4 오답②(새 사실문) `장시간 눌린 자리는 붉은 자국이 남아요.`는 사실 범위 안이고 안전하다. 14.5 새 chunks(`and` 단독)에서 decoy `what we ordered`는 `what we corrected` 자리에 맞는다. slider·context·swap의 청자는 순회간호사로 맞다.

## 15. 체위 변경 중 활력 급강하 (마취과 의사)

- tagline·persona: 그대로. `He's turned — I'm just re-securing the tube. How's he looking?` → 15.0 `His blood pressure dropped right after the position change.`가 답이 된다. 다만 이 tagline 때문에 15.2 빈칸에 정답이 하나 더 생겼다(아래 HIGH).
- 문장·뉘앙스·order 역할: 맞음(slider 15 why 1건 아래). 15.x 문장과 order 15에 상대를 3인칭으로 부르는 곳은 없다(`tell you about any change`, `what else you need`). slider 15의 새 scale(알림 → 수액 시작 → 눕히고 수액 급속)은 정답이 하나다.
- [HIGH][신규] `15.2` 빈칸 선택지 `tape` — 새 tagline에서 상대가 지금 튜브를 다시 고정하고 있다. `Do you want me to grab some tape?`는 이 장면에서 가장 자연스러운 제안이라 정답이 둘이다(빈칸은 ko 없이도 정답이 하나여야 한다). 제안: `tape` → `sponges`(주제의 빈칸 오답에 아직 없음). 선택지 `gloves·fluids·sponges·towels`, 정답 칸 그대로(둘째).
- [MEDIUM][신규] `15.2` 오답① `제가 담요를 가져올까요?` — 메인 세션 질문: 묻는 꼴은 지켰지만 처치 물품을 바꿨다(처치·검사·약 바꿔치기, 질문의 항목을 바꾸면 끌어낼 답이 바뀜). 혈압이 떨어지는 순간에 담요는 「위기의 옆 일」이다. 제안: `제가 수액을 연결할까요?`(항목은 그대로, 동사만 바꿈. `grab`에서 갈리고, 묻는 말이라 결정은 상대에게 남는다). 오답② `수액은 혈압을 올리는 데 써요.`는 사실이고 길이도 통과다. decoy `some gauze`는 `Do you want me to grab some gauze?`가 ko와 다른 문장이고 묻는 꼴이라 통과.
- [LOW][신규] `15.1` 오답① `중립으로 되돌렸으면 말씀드려요.` — ko를 「되돌려요」로 고치면서 어미를 따라 바꾼 탓에 뜻이 흐려졌다(누가 되돌렸고 누구에게 말하자는 것인지 읽히지 않는다. 상대는 눈앞의 마취과 의사다). 제안(둘 다 확인): 검토 B 값 `중립으로 되돌렸으면 말씀드릴게요.`로 되돌리거나, 조건절 표지를 줄이려면 `테이블을 되돌리려고 리모컨을 잡을게요.`
- [LOW][신규] `slider 15` why — 「…눕히고 수액을 빨리 넣겠다고 하면 마취과가 정할 처치를 간호사가 먼저 정하는 말이 돼요」가 눕히는 것까지 범위 밖으로 읽힌다. 같은 상황 keyPhrase 15.1 `Let's bring the table back to neutral.`, 15.3, order 15 줄 2는 학습자가 테이블을 되돌리자고 제안한다. 제안: why 뒷문장을 `수액을 시작하겠다거나 급속으로 넣겠다고 통보하면 마취과 의사가 정할 처치를 간호사가 먼저 정하는 말이 돼요. 테이블을 되돌리는 것은 함께 하자고 제안해요.`로.
- [LOW][B 통과 값] `order 15` 2↔3 — 줄 3 `I'll bring whatever fluids you ask for.`가 줄 2 앞에 와도 읽힌다(줄 2의 `what else you need`가 수액 다음에 오히려 잘 붙는다). 제안: 줄 3 `With the table level, I'll bring whatever fluids you ask for.`(ko `테이블은 수평이에요. 요청하시는 수액은 제가 가져올게요`). 줄 3·4가 수액 요청을 전제하는 것은 줄 2의 물음에 상대가 답한 뒤로 읽혀 문제 삼지 않는다.
- [LOW][신규] `15.4` 빈칸 선택지 `voice·gown·chart` — en과 chunks가 바뀐 문장이다. `his gown is dropping`·`his chart is dropping`은 장면과 동떨어져 읽기만 해도 걸러진다. 제안: `pressure·temperature·sugar·output`(같은 분야의 다른 지표, 정답 칸 그대로 첫째).
- 점검하고 넘어간 것: 15.4 오답①(B 사실문으로 되돌린 값) `혈압이 떨어진다고 알린 다음에 시각을 적을게요.`는 알림을 품고 있어 안전하고, 오답② `낮은 혈압은 장기로 가는 피를 줄여요.`는 사실이다. 15.4 decoy `his pressure cuff`는 새 chunks의 `his pressure` 자리에 맞고 뜻이 달라 통과. 15.2 why는 「결정은 상대에게」를 바르게 말한다. swap 15 words에서 `w-anesthesia`가 빠졌다. context 15의 수술 기록 `anesthesia notified`는 기록문이라 맞다.

## 16. 쇄석위 구획증후군 위험 (외과 의사)

- tagline·persona: 그대로(NIT 1건). `We've still got a couple of hours to go on this one.`은 수술에 몰두한 집도의가 할 말이고, 학습자가 16.0 `His legs have been elevated for a long time now.` → 16.2 우려와 질문으로 이어 가는 계기가 된다. 학습자의 우려를 먼저 말하지 않는다.
- 문장·뉘앙스·order 역할: 맞음. 16.2 `…can we lower the legs?` → 16.5 `Once you give the okay, we'll lower his legs together.`로 이어지고, order 16은 「우려 → 판단 요청 → 기다리며 확인 → 기록」으로 「묻고 → 상대가 정하고 → 따름」과 맞는다. 학습자의 말에 `the surgeon`·「집도의」는 없다.
- [MEDIUM][신규] `16.2` 빈칸 선택지 `relieved·pleased·excited` — 메인 세션 질문: `I'm relieved/pleased/excited about compartment syndrome`은 감정을 뒤집은 우스운 말이라 읽기만 해도 걸러진다(파일럿 2번). `concerned` 자리는 틀리면서 그럴듯한 형용사가 `worried`류 동의어뿐이라 빈칸을 옮기는 편이 낫다(파일럿 2-c). 16.5(`lower`)와 겹치지 않는 자리 제안: 정답 `legs`, 선택지 `drapes·rails·legs·screens`(정답 칸 그대로 셋째, `legs`는 en에 한 번, `w-leg`가 words에 있음, 세 오답 모두 주제의 빈칸 오답에 아직 없음). `arms`는 문장만 읽으면 성립하므로 넣지 않는다.
- [MEDIUM][신규] `16.5` 오답①② — 둘 다 사실문인데, 이 문장은 해 없는 세부(`together`)가 있어 같은 모양 오답을 쓸 수 있다. 또 오답② `구획증후군은 다리 근육과 혈관에 손상을 줘요.`는 정확하지 않다. 구획 안 압력으로 손상되는 것은 근육과 신경이다(기억). 오답① `장시간 올려 둔 다리는 근육이 부어올라요.`도 단정이 지나치다. 제안: 오답① `선생님이 괜찮다고 하시면 다리를 천천히 낮출게요.`(`together`에서 갈림. 다리를 천천히, 두 다리를 함께 움직이는 것이 원문 권고라 안전하다 — 검토 A §0 F1), 오답② `구획증후군은 다리 근육과 신경에 손상을 줘요.` 「한쪽씩 낮출게요」는 쓰지 않는다(같은 근거).
- [LOW][신규] `16.5` decoy `and move the bed` — 새 chunks의 끝자리에 넣으면 `Once you give the okay, we'll lower his legs and move the bed.`라는 다른 행동의 맞는 문장이 된다(TASK 실패 7의 `and sign` 꼴). 제안: `to the floor`.
- [LOW][신규] `16.4` decoy `before the next check` — 검토 B 뒤에 chunks가 `before / it gets worse`로 바뀌어 decoy가 어느 한 자리에도 맞지 않는다(`before before the next check`). 제안: `the next check`.
- [NIT][신규] `persona 16` speakingStyle `수술에 집중한다` — 학습자를 묘사하지는 않지만 말투가 아니라 태도이고 personality `수술에 몰두함`과 같은 말이다. 제안: `수술 부위에서 눈을 떼지 않고 짧게 답한다`.
- 점검하고 넘어간 것: 16.2 오답① `…다리를 언제 낮출까요?`는 메인 세션 질문에 답하면 통과다. 묻는 꼴을 지켰고, 낮추는 것을 전제하지만 시점을 상대에게 묻는 말이라 통보가 아니며, `can we`와 들어서 갈린다. 오답② 「근육 압력이 높아져 생겨요」는 사실이다. decoy `about a pressure sore`는 같은 자리·같은 모양이고 ko와 다른 문장이다. 16.0 빈칸 `padded·wrapped·strapped`는 장면에서도 참일 수 있는 말이지만 문장이 짚는 위험 요인은 `elevated`뿐이라 검토 B 판정대로 둔다. goals[1] `다리를 낮출지 집도의와 정하고 팀에 알린다`는 새 문장과 맞는다. slider·context·swap 16은 새 keyPhrase와 같은 방향이다.

## 17. 복와위 기도 이탈 (마취과 의사)

- tagline·persona: 그대로. `Something's off — can you get down and look at his face for me?`는 복와위에서 얼굴을 볼 수 없는 마취과 의사의 말로 자연스럽고, 17.0 `The airway looks displaced and his sats are falling.`이 본 것을 알리는 답이 된다.
- 문장·뉘앙스·order 역할: 고칠 곳 2건(아래). 17.2(준비를 물음)와 17.5(지시에 맞춰 돌리겠다는 약속)는 ko가 분명히 달라 정답 둘이 아니다. order 17 줄 4 `Tell us if you want him turned supine, and we'll be ready.`는 「상대가 정하고 학습자가 따름」과 맞는다.
- [MEDIUM][신규] `order 17` 줄 3 `Please look at the airway — we're holding his head steady.` — 새 tagline에서 상대가 학습자에게 얼굴을 봐 달라고 했고 학습자가 보고 줄 1로 알렸다. 그 뒤에 학습자가 상대에게 「기도를 봐 주세요」라고 하면 같은 부탁을 되돌리는 꼴이다. 제안: `We've got his head steady, so the airway is all yours.`(ko `머리는 저희가 잡고 있으니 기도를 맡아 주세요`, note `인계`). `his head steady`가 줄 2를 가리켜 순서는 그대로 하나다.
- [LOW][신규] `17.3`과 `order 17` 줄 1의 `I need help now` — 옛 tagline(마취과 의사의 말)을 그대로 옮긴 문장이다. 새 장면에서 기도를 맡아 도움이 필요한 사람은 상대이고, 학습자가 그 사람에게 `I need help`라고 하면 역할이 거꾸로 들린다. 제안: en만 `we need help now`(chunk도 `we need help now`, ko는 주어가 없어 그대로). 도움을 부르는 것 자체는 누구나 하는 일이라 방향은 맞다.
- [LOW][B 통과 값] `17.4` 오답② `머리를 고정하면 튜브도 함께 안정돼요.` — 튜브가 밀린 위기에서 틀린 안심이 되는 사실문이다(머리를 잡아도 밀린 튜브는 제자리로 가지 않는다). 제안: `머리가 움직이면 튜브가 더 밀릴 수 있어요.` 이 문장은 오답 둘 다 사실문인데, 처치 세부를 바꾸면 위험해지는 위기 문장이라 그 점은 둬도 된다.
- [LOW][B 통과 값] `17.5` decoy `if we lose the signal,` — 두 조각(`If we lose` + `the airway,`)을 합친 모양이라 어느 한 자리에도 맞지 않는다. 제안: `the signal,`.
- 점검하고 넘어간 것(메인 세션 질문): 17.2 오답① `…돌릴 준비는 누가 할까요?`는 통과. 묻는 꼴을 지켰고, 결정 대상(앙와위로 돌릴지)을 다른 사람으로 바꾸지 않으며, 준비를 미루는 말이 아니라 준비를 전제하고 손을 정하는 말이다. `누가`는 오답 전용 어간 2회다. 빈칸 `clear·suction·open`은 `if we clear/open the airway`가 문법은 맞고 「돌릴 준비」의 조건으로는 틀린 같은 분야 말이라 통과이고, 넣어 읽어도 위험한 지시가 되지 않는다. decoy `the monitor`는 끝자리에 맞고 ko와 다르다. 17.0 decoy `and his lines`는 `and his sats` 자리에 맞는다. 17.5 오답 둘(「산소포화도가 바로 떨어져요」 「여러 사람이 필요해요」)은 사실이고 안전하며, 세부를 바꾸면 위험해지는 문장이라 둘 다 사실문이어도 된다. slider 17의 새 scale 셋째(`I'll re-tape the tube`)와 why는 범위를 바르게 가른다.

## 18. 이동 중 낙상 위험 (이송 담당)

- tagline·persona: 그대로. `I've got the foot end — ready to slide him over?`는 서두르는 이송 담당이 그냥 옮기자고 하는 말이고, 학습자가 18.0·18.1·18.2로 바로잡는다. swap 18의 오답 `He'll be fine, so just slide him over.`가 상대의 태도와 같은 쪽이라 장면이 맞물린다.
- 문장·뉘앙스·order 역할: 맞음. order 18 줄 4 `move only on my count`는 상대가 구령을 말하지 않으므로 구령을 두 사람이 맡지 않는다.
- [LOW][신규] `18.1` decoy `the lights on` — 메인 세션 질문: 끝자리에 넣으면 `Don't move until we all have the lights on.`으로 문법은 맞지만 이동 장면과 동떨어지고, `light(s)`가 주제 decoy에 6번째다. 제안: `a clear path`(정답 조각 `a firm hold`와 같은 모양, ko 「확실히 붙잡을 때까지」와 다른 뜻).
- [LOW][신규] `18.5` decoy `before the break` — 검토 B 뒤에 chunks가 `before / we transfer him`으로 바뀌어 어느 한 자리에도 맞지 않는다(`before before the break`). 제안: `we weigh him`.
- 점검하고 넘어간 것: 18.2 decoy `we scrub in`은 `we transfer` 자리에 맞고 ko와 다른 문장이다(`scrub`은 주제 decoy에 세 번째라 더 늘리지 않는 것이 좋다). 18.4 오답①·18.5 오답①②(B 사실문)는 사실이고 안전하다. 18.0은 새 tagline 뒤에 와도 어색하지 않다.

## 19. 급성 신경 압박 발견 (마취과 의사)

- tagline·persona: 그대로. `Can you check his arms from your side? I can't see them under the drapes.` → 19.0 `His arm has been compressed against the rail.`이 답이다.
- 문장·뉘앙스·order 역할: 맞음. slider 19의 새 scale(알리고 바로 풂 / 기다릴지 물음 / 끝날 때까지 둠)은 「눌린 팔다리는 바로 풀어 준다」는 기준과 맞고 정답이 하나다. order 19 줄 4 `I'll tell you`는 2인칭이다.
- [LOW][B 통과 값] `19.2` 오답② `시각을 적고 신경 징후를 살펴볼게요.` — 정답 `이걸 기록하고 신경 징후를 살펴볼게요.`와 반만 다르고 뜻이 겹친다(시각을 적는 것은 기록의 일부다). 제안: `이걸 보고하고 신경 징후를 살펴볼게요.`
- [NIT][신규] `19.4` ko `방금 팔이 눌린 걸 발견했어요.` — 「방금」이 「눌린」에 걸리는 것으로도 읽힌다. 제안: `팔이 눌린 걸 방금 발견했어요.`(`w-notice` exKo도 같이). 바꾸면 오답①은 `팔이 눌린 걸 한참 뒤에 발견했어요.`로 맞춘다.
- 점검하고 넘어간 것: 19.4 오답① `한참 팔이 눌려 있던 걸 발견했어요.`는 `just`에서 갈리고 덜 안심되는 쪽이라 통과, 오답② `눌린 팔은 감각이 둔해져요.`는 사실이다. decoy `on his chest`는 끝자리에 맞고 ko와 다르다.

## 20. 척추 손상 주의 이동 (정형외과 의사)

- tagline·persona: 그대로. `I need him on his side so I can check his back.` → 20.0 `We'll log-roll him as one unit to protect the spine.`이 방법을 정하는 학습자의 답이 된다. 상대가 구령을 말하지 않고 문장·order가 모두 `on the count`라 구령을 두 사람이 맡지 않는다.
- 문장·뉘앙스·order 역할: 맞음(NIT 1건). swap 20의 정답 `…who's calling the count and who has the head?`와 새 ko가 맞는다.
- [MEDIUM][B 통과 값] `20.0` 오답② `척추 손상이 의심되면 머리와 몸통을 함께 돌려요.` — 정답(한 몸처럼 통나무 굴리듯 옮긴다)을 일반 사실로 되풀이한 말이라 정답 둘이다(14.2②·14.5②와 같은 부류). 제안: `척추 손상이 의심되면 목 보호대를 채운 채로 둬요.`(기억)
- [LOW][B 통과 값] `20.3` decoy `the backboard`, `20.5` decoy `to keep his gown in place` — 전치사가 없거나 두 조각을 합친 모양이라 어느 한 자리에도 맞지 않는다. 제안: 20.3 `onto the backboard`(`on the count` 자리), 20.5 `to keep his gown`(`to keep his spine` 자리).
- [NIT][신규] `20.3`·`order 20` 줄 1 — 학습자가 정형외과 의사에게 척추 손상 가능성을 알리는 말이 된다. 팀 전체에 방법을 못 박는 말로 읽으면 맞으니 en은 두고, 20.3 why에 「방 안의 모두가 듣게 말해요」를 덧붙이는 정도를 권한다.
- 점검하고 넘어간 것(메인 세션 질문): 20.2 오답① `구령에 맞춰서 천천히 움직이세요.`는 통과로 본다. 바꾼 자리가 `only`에서 들리고 지시의 성격(구령이 있을 때만 ↔ 속도)이 다르며, 그대로 해도 해가 없다. 12.0①·16.5① 제안과 같은 「해 없는 세부만 바꾼 같은 틀」이다. 정답 행동을 품고 있어 약한 오답이기는 하지만, 틀을 지키면서 더 안전한 값을 찾지 못했다. 오답② `구령은 짧고 크게 붙여요.`는 사실이다. 빈칸 `Stop·Talk·Wait`는 같은 품사이고 넣어 읽어도 위험한 지시가 되지 않는다. 20.3 오답① 「가능성이 높아요」는 덜 안심되는 쪽이고 오답②는 사실이다. 20.5 오답 둘은 사실이고, 세부를 바꾸면 위험해지는 문장이라 둘 다 사실문이어도 된다. order 20은 `To do that`·`After we roll`로 순서가 하나다.

## 종합 판정

고친 뒤 내보낼 수 있다. HIGH 2건(15.2 빈칸 `tape`, 13.1 오답① 「꺾이면」)과 MEDIUM 9건(15.2①, 16.2 빈칸, 16.5 오답, order 17 줄 3, 12.3②, 14.1①, 14.2②·14.5②, 20.0②, 조건절 모양 단서)을 반영하면 되고, 새 seed 10상황의 tagline·persona는 모두 그대로 둘 수 있으며 안전 결함(호출·처치 지연, 방향 뒤집기, 구령 중복, 상대 3인칭 호칭)은 찾지 못했다.
