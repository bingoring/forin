# 묶음 12 결과 검토 오너 결정 반영 — 바뀐 값 독립 리뷰(Fable)

- 대상: `git diff 4a21fb34 ba9651d0`의 or-position-injury 상황 1·6·10과 낱말 예문, or-positioning 상황 12 tagline(seed r2).
- 기준: `prompts/batch12/fable-owner.md`의 「볼 것」, `pipeline/TASK.md` B 절과 실패 목록, `BRIEF.md`의 v46 필드 기준.
- 결함 수: CRITICAL 0 · HIGH 0 · MEDIUM 1 · LOW 4 · NIT 6. 「범위 밖」 3건은 따로 적었다.
- 세 결정 자체는 뜻대로 반영됐다. 해부·높이 사실문에 틀린 곳은 없고, 높이로 읽히는 keyPhrase·문장·order 줄은 상황 6·10에 남지 않았다. 아래 결함은 모두 바뀐 문자열이 옆 값(청크·decoy·빈칸·뉘앙스)과 새로 어긋난 곳이다.

## 확인 방법

- 사본: `/private/tmp/claude-501/s/078067594189/scratchpad/rev/copy/`에 lesson yaml 둘과 changes 둘을 복사하고, 아래 제안 값을 모두 넣어 `verify_one_theme.py or <사본>`을 돌렸다.
  - or-position-injury: 통과(위반 0·경고 0). or-positioning: 통과(위반 0·경고 0).
  - `check_theme_repetition`(W18~W21): 두 주제 모두 0건.
  - V20(`length_tell`): 0건. 「오답 하나는 정답 길이 이하」를 못 채운 문장: 0건.
  - 오답 전용 어간(`_ko_stems`, 상한 5): 제안 뒤 「모으」 4·「매트」 3·「높이」 3·「잠금」 2·「등자」 4·「압박」 2(position-injury), 「스크」 1·「가세」 1(positioning). 상한을 넘는 어간은 없다.
  - 빈칸 오답 `tray` 1회, decoy `the iv pole in` 1회·`the outer thigh` 1회(W18 상한 3 안).
- 모양 단서 수(position-injury 오답 전체, 4a21fb34 → ba9651d0): 「~려고」 11 → 11, 「~기 전에」 10 → 10, 「~기에 앞서」 4 → 4, 「~면」 42 → 41, 「~고 나서」 4 → 4, 「~고 나면」 3 → 3. 새로 늘지 않았다. 제안 값을 넣어도 같다.
- 지금 값(ba9651d0)의 V20·W18~W21·길이 이하 규칙도 0건이다.
- 처음 넣어 본 제안 둘은 사본 검사에서 떨어져 뺐다: 6.4② 「팔 받침대는 매트와 같은 높이로 맞춰 둬요.」(V20, 18자 대 정답 24자), 1.0 빈칸 `covered` → `taped`(정답 `compressed`만 더 길어짐).

## 사실 판정

출처를 열어 보지 않았다. 아래는 모두 「기억」에 기댄 판정이다.

| 값 | 판정 | 근거(기억) |
|---|---|---|
| 1.0 `The peroneal nerve can get compressed at the fibular head.` | 맞다 | 총비골신경은 비골두·비골목을 감아 돌며 피부 바로 아래를 지나고, 등자 같은 바깥 물체에 눌릴 때 단단한 비골두에 대어 눌린다. 쇄석위의 대표 신경 손상이다. |
| order 1 줄 2 `The nerve runs along the outer side…` | 맞다 | 신경이 무릎 바깥쪽(비골두 둘레)으로 지나간다. 뼈가 누른다는 옛 틀이 사라졌다. |
| 6.4② 「팔 받침대 높이는 매트와 같은 높이로 맞춰 둬요」 | 맞다 | 앙와위 팔 받침대는 매트와 같은 높이로 두고 외전 90도 미만·손바닥 위로 두라는 것이 체위 권고의 표준 문구다. |
| 10.4② 「받침대가 매트보다 낮으면 어깨가 뒤로 젖혀져요」 | 맞다 | 팔이 수술대 면보다 아래로 처지면 어깨가 신전되어 상완신경총이 당겨진다. |
| 6.2② 「팔 받침대 각도는 잠금을 풀고 조절해요」 | 맞다(기종에 따라 다름) | 레일에 끼우는 팔 받침대는 대개 잠금 레버를 풀어 옆으로 돌린다. 사실문으로 믿어도 해가 없다. |

## 결함

### M1 (MEDIUM) 1.0 chunks — 조립 정답이 둘

- 지금: `["The peroneal nerve", "can get", "compressed", "at the fibular head", "."]`, decoy `at the outer thigh`.
- 근거: `at the fibular head`가 통째로 한 조각이라 `The peroneal nerve at the fibular head can get compressed.`로도 조립된다. 문법이 맞고 ko와 뜻도 같다. 옛 문장(주어–동사–목적어)에는 없던 자리 이동이다.
- 제안: `compressed`와 `at`를 한 조각으로 묶는다.
  - chunks `["The peroneal nerve", "can get", "compressed at", "the fibular head", "."]`
  - decoy `the outer thigh`(반영 전 값. 새 조각 `the fibular head`와 같은 자리·같은 모양)
  - 남는 다른 순서 `The fibular head can get compressed at the peroneal nerve.`는 ko 「비골신경은 비골두에서」와 갈리는 틀린 문장이다.
- 사본 확인: V5·V8(의미 조각 4)·V9 통과. 전치사로 끝나는 조각이지만 `dangling_chunks`에 걸리지 않는다. 주제 관례(전치사를 명사구에 붙임)와 다르다는 점은 메인 세션이 판단한다.

### L1 (LOW) 1.0 ko·exKo — 배운 낱말 뜻이 오답에만 남음

- 지금: w-compress ko는 「압박하다」인데 1.0 ko와 세 낱말 exKo는 「눌릴 수 있어요」다. 그대로 둔 오답① 「등자 가장자리가 비골신경을 압박할 수 있어요」만 「압박」을 품는다.
- 근거: `compressed`를 듣고 배운 뜻을 찾으면 오답①로 끌린다. 오답①은 참이라 해는 없지만, 정답을 낱말 뜻으로는 못 고르게 됐다.
- 제안: 1.0 ko와 w-fibular·w-compress·w-peroneal exKo를 「비골신경은 비골두에서 압박될 수 있어요.」로. why 첫 문장은 「can get compressed는 압박될 수 있다는 가능성을 말해…」로 맞춘다.
- 사본 확인: 길이 정답 18자, 오답 20·17자(V20 통과, 하나는 정답 이하). 오답 전용 어간 「압박」은 2회로 준다. 오답①과는 들리는 낱말(`fibular head` ↔ 등자 가장자리)로 갈린다.

### L2 (LOW) 6.2 chunks — `a bit`·`closer in` 자리 바꿈

- 지금: `["Let's reposition", "the arm board", "a bit", "closer in", "."]`.
- 근거: `Let's reposition the arm board closer in a bit.`도 구어로 자연스럽고 뜻이 같다.
- 제안: `["Let's", "reposition", "the arm board", "a bit closer in", "."]`. `Let's`를 따로 떼는 꼴은 positioning 12.0에 선례가 있다. decoy `the foot board`는 그대로 `the arm board` 자리에 맞는다.
- 사본 확인: V5·V8(의미 조각 4)·V9 통과.

### L3 (LOW) 6.4 decoy `the pillow` — 동사가 바뀌어 맞는 문장이 됨

- 근거: 옛 `I'll lower the pillow…`는 말이 안 됐지만, 지금은 `I'll bring the pillow so we don't stretch the plexus.`로 조립된다. 고개가 돌아가도 신경총이 당겨진다는 것이 같은 상황 6.1②의 사실문이라, 장면에서 그럴듯한 다른 행동이다. 또 정답 조각이 `the board in`으로 바뀌어 `in`이 없는 decoy는 모양도 어긋난다.
- 제안: decoy `the IV pole in`(같은 자리·같은 모양, 조립하면 신경총과 이어지지 않는 문장).
- 사본 확인: V18 통과, 주제에서 1회.

### L4 (LOW) context 6 장면 1 `looks high` — swap 6과 어긋남

- 지금: `The abduction on the left arm looks high to me.`(그대로 둔 값). 같은 상황 swap 6은 `looks high` → `looks wide`로 바뀌었다.
- 근거: 상황 6·10의 영어 문자열 가운데 `high`가 남은 곳은 여기뿐이다. 각도가 크다는 뜻으로도 읽히지만, 이번 결정이 없애려던 높이 읽기가 한 장면에 남는다.
- 제안: `The abduction on the left arm looks over ninety to me.`(`abduction`이 그대로 있어 W14에 걸리지 않는다. 6.0·6.3의 90도 기준을 그대로 쓴다. N2에서 팔에 `wide`를 쓰는 것이 어색하다고 본 것과 같은 이유로 `wide`는 쓰지 않았다).
- 사본 확인: 통과.

### N1 (NIT) slider 6 cue 「조금 많이 벌어져 보인다」

- 근거: 「조금」과 「많이」가 부딪힌다. 옛 「조금 높아 보인다」를 기계적으로 옮긴 자리다.
- 제안: 「…팔 받침대가 조금 넓게 벌어져 보인다.」

### N2 (NIT) 영어 어순 두 곳

- swap 6 보기 `That arm looks way too wide — fix it…`: 팔이 「넓어 보인다」는 말이 어색하다. 제안 `That arm is out way too far — fix it before we do anything else.`(options·before·notes 키를 함께 바꾼다. 사본에서 확인).
- slider 10 scale[0] `The board might be out a little far.`: 제안 `The board might be a little far out.` 세기 순서(약함 → 의견 → 분명한 제안)와 answerAt 2는 그대로 맞는다.

### N3 (NIT) 10.1 tag 「받침대 모음」

- 근거: 「모음」이 명사로는 다른 뜻(모아 둔 것)으로 먼저 읽힌다.
- 제안: 「한 칸 조정」(6.2 「받침대 조정」, 10.4 「추가 조정」과 나란하다).

### N4 (NIT) w-lower tag 「체위·자세」

- 근거: 예문이 9.4(`…to lower the pressure at the sacrum.`)로 옮겨져 압력을 줄이는 뜻이 됐다. cue 「수치나 높이를…」는 수치를 포함하므로 그대로 써도 된다. exKo 「줄이도록」과 ko 「낮추다」가 다른 것은 9.4 ko(범위 밖)를 따른 결과다.
- 제안: tag 「압박·피부」(주제에서 이미 쓰는 tag).

### N5 (NIT) positioning 12.2① 「패딩이 제자리면 수술포를 덮으세요.」

- 근거: 새 tagline의 테크는 아직 스크럽 전이라, 수술포를 덮으라는 말이 한 단계를 건너뛴다. 오답이라 해는 없다.
- 제안: 「패딩이 제자리면 스크럽하러 가세요.」(「~면」을 늘리지 않는다. 정답 18자, 제안 16자).
- 사본 확인: positioning 통과, W19 0건.

### N6 (NIT) 10.4 빈칸 오답 `pad` — 넣어 읽으면 장면에서 통하는 말

- 근거: `I'll bring the pad in a bit more to protect the nerve.`는 패딩으로 신경을 보호하는 이 주제에서 그대로 통하는 문장이다. 옛 `I'll lower the pad a bit more…`도 같은 사정이었고 앞선 리뷰를 통과했으므로 새로 생긴 결함은 아니다. 다만 `bring … in`이 패드와 더 잘 붙게 됐고, 빈칸은 ko 없이도 정답이 하나여야 하니 이번에 함께 바꿀 만하다.
- 제안: 보기 `pad` → `tray`(`tray`·`cart`·`rail`·`board`). 정답 칸 위치는 그대로다.
- 사본 확인: W17·W18 0건(`tray`는 주제 빈칸 오답에서 1회).

## 결함 없음으로 본 곳

- 각도 말: `bring the board in`·`in a notch`·`closer in`은 팔 받침대를 몸 쪽으로 돌려 외전을 줄이는 말로 읽힌다. 6.4 `I'll bring the board in`만 떼면 「들여오다」로도 읽히지만 뒤의 `so we don't stretch the plexus`가 풀어 준다.
- 「몸 쪽으로 모으다」: 「몸 쪽으로」가 붙은 곳(6.2·6.4·10.1 ko, order 6·10 줄 3)은 자연스럽다. 「몸 쪽으로」 없이 「모으다」만 쓴 곳(10.4 ko, swap 6·10 ko, slider 10 exKo, order 줄 4)은 받침대 하나에 쓰기에는 조금 낯설지만 앞 문장이 뜻을 정해 준다. 「당기다」는 신경이 「당겨지다」와 겹쳐 대안으로 맞지 않는다. 고치자는 제안은 하지 않는다.
- 높이 말 잔존: 상황 6·10의 ko·why·cue·notes에 「낮추/내리/높」은 없다. 남은 「높이」는 6.4②의 바른 사실문뿐이다. 10.3 빈칸 보기 `height`는 넣어 읽어도 문장이 되지 않는 오답이라 그대로 둔다. 정본(`topics/or.yaml`·`gen-or.yaml`·`lexicon/or.yaml`)과 in-json에도 옛 문자열은 없다(L4의 한 장면 제외).
- 오답:
  - 6.2① 「모으기에 앞서 팔을 받쳐 들게요」, 10.1① 「모으려고 잠금을 풀게요」는 정답 동사를 종속절에 남긴 바로 앞 단계다. 옛 값과 같은 꼴이라 표지 수가 늘지 않았다.
  - 6.4① 「모으고 나서 팔 끈을 고정할게요」, 10.4① 「조금 더 모으고 나면 각도를 잴게요」는 정답 행동 뒤의 다음 단계다. 옛 값의 틀을 그대로 옮긴 것이고 en의 이유절(`so we don't…`·`to protect…`)과 갈린다.
  - 확인 대상 바꾸기·방향 뒤집기·반의어 뒤집기는 새로 생기지 않았다. 옛 10.4② 「낮추면 팔이 어깨 아래로 내려와요」(틀린 쪽을 사실처럼 말함)가 바른 사실문으로 바뀐 것은 개선이다.
- 조각 순서(M1·L2와 같은 잣대로 본 나머지):
  - 6.4 `["I'll bring", "the board in", "so we don't", "stretch the plexus"]`: 다른 순서로는 문장이 되지 않는다.
  - 10.1 `["Let's bring", "the arm board", "in a notch"]`: `Let's bring in a notch the arm board.`는 어색하다.
  - 10.4: `I'll bring the board in to protect the nerve a bit more.`도 문법은 맞지만 뜻이 달라져(보호를 조금 더) ko 「조금 더 모을게요」와 갈린다. 반영 전 `I'll lower the board to protect the nerve a bit more.`와 같은 꼴이라 새로 생긴 것이 아니다. M1·L2는 뜻까지 같은 문장이 새로 생긴 경우라 따로 잡았다.
- 빈칸(N6과 같은 잣대로 본 나머지):
  - 1.0 `covered`·`guided`·`followed`: 수동태에 넣어도 신경에 맞는 말이 되지 않는다. `covered`는 패딩 장면이라 가장 가깝지만, 덮이는 것은 무릎이지 신경이 아니고 `can get covered`는 위험을 말하는 문장이 되지 않는다. 정답 `compressed`가 넷 중 가장 길지만 W17(모든 보기와 크게 다름)에는 걸리지 않는다.
  - 6.2 `band`·`cuff`·`sling`: `reposition the arm cuff a bit closer in`은 옛 `…a bit lower`일 때보다 오히려 덜 통한다.
  - 6.4 `muscle`·`tendon`: `so we don't stretch the muscle`은 그럴듯하지만 이유절은 이번에 바뀌지 않았다(반영 전과 같음).
  - 10.1 `foot`·`head`·`side`: `Let's bring the foot board in a notch.`는 문장은 되지만 반영 전 `…down a notch`와 같은 사정이고, 팔 외전 장면에서는 맞지 않는다.
- decoy: 1.0·6.2·10.1·10.4는 조립해도 ko와 갈린다. 6.3 `the hip angle`은 고치자고 하지 않는다(지시).
- order 1: 줄 2의 `too`·`the outer side`가 줄 1을, 줄 3의 `that side`가 줄 2를, 줄 4의 `that padding`이 줄 3을 받는다. 인접 교환 셋 모두 어색하다.
- order 6·10: 줄 2가 줄 1의 `how far out`을 받고, 줄 3의 `the team's okay`·`their okay`가 줄 2의 `tell the team`을 받고, 줄 4의 `Once it's in`이 줄 3을 받는다. 인접 교환 셋 모두 어색하다. why도 「조정한 뒤」·「모은 뒤」로 맞다.
- 뉘앙스 6: slider 세기 순서(같이 보자 → 당장 고쳐야 → 멈춰)와 answerAt 0이 cue 「부담 주지 않고」와 맞다. swap의 options·before·answer·notes 키·ko·why가 서로 맞다.
- 뉘앙스 10: slider answerAt 2가 cue 「분명히 말한다」, why의 인용(「일지도 몰라요」·「모아야 할 것 같아요」·「모으자」), example·exKo와 맞다. context는 세 장면 모두 `arm board`를 쓰고 fix·why가 「편한 각도」로 맞다. swap도 서로 맞다.
- tagline 12: `He's positioned — should I go scrub in?` 뒤에 12.0 `Let's pad every bony prominence.`와 order 12 줄 1 `…before the drapes go on.`이 「스크럽 전에 이것부터」로 이어진다. 상대가 keyPhrase를 먼저 말하지 않는다. speakingStyle 「다음 단계를 묻는다」와 맞다. 줄 2·3이 시키는 패딩 확인도 비멸균 상태의 테크라 어긋나지 않는다. `gen-or.yaml`의 SCN-OR-00617 tagline도 같은 값이다.

## 범위 밖

- tagline 12의 장면 설정(기억): 스크럽 테크는 보통 환자 입실 전후에 이미 스크럽해 기구대를 차린다. 체위를 다 잡은 뒤에야 스크럽하러 가는 테크는 드문 장면이다. 결정 (a)는 문장 사이의 모순을 풀었지만, 현실감까지 맞추려면 상대 sub를 바꾸는 (c) 쪽 판단이 다시 필요하다. 지금 값으로도 학습에 해는 없다.
- position-injury 상황 10 tagline `I've set up the arm board — okay to start draping?`(신규 순회간호사): 결정 3과 같은 이유가 걸린다. 수술포는 멸균 팀이 덮으므로 순회간호사가 「덮기 시작해도 되느냐」고 묻는 꼴이다. `okay for them to start draping?`처럼 읽어 줄 수는 있다. 이번 세 결정의 대상이 아니라 적어만 둔다.
- position-injury 11.1① 「환자의 체형에 맞춰 팔 받침대 높이를 조정할게요.」: 새 6.4②(매트와 같은 높이)와 나란히 놓이면 받침대 높이를 체형에 따라 바꿔도 된다는 말로 읽힌다. 상황 11은 이번 범위가 아니다.

## 종합 판정

세 결정은 뜻대로 반영됐고, 해부와 받침대 높이에 관한 새 문장·오답은 기억으로 대조한 범위에서 모두 사실이며, 높이로 읽히는 keyPhrase·문장·order 줄은 상황 6·10에 남지 않았다. CRITICAL·HIGH는 없다. 머지 전에 고칠 만한 것은 M1(1.0 조립 정답 둘) 하나이고, L1~L4는 바뀐 동사와 수동태 때문에 옆 값(ko 낱말 뜻, 6.2 청크, 6.4 decoy, context 6 장면)이 새로 어긋난 곳이라 같은 반영 스크립트에서 함께 고치면 된다. NIT 여섯은 표현 다듬기와, 반영 전부터 같은 사정이던 10.4 빈칸 보기다. 제안 값은 모두 사본에서 위반 0·경고 0, V20 0, W18~W21 0, 오답 전용 어간 상한 이내로 확인했다. 「범위 밖」 세 건은 이번 반영을 막지 않는다.
