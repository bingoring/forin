# or-surgical-fire 독립 리뷰(Fable) — 상황 11~20

- 대상: `REVIEW-input-or-surgical-fire.md`의 상황 11~20(문장 50, 뉘앙스 30, order 10), `B-facts-or-surgical-fire.md`의 11.0~20.1, `merge/or-surgical-fire.yaml`(단어 예문 연쇄 확인용).
- 사실 근거: 검토 A §0의 F3·F4·F5·F12(원문 확인분)만 원문 근거로 썼다. 그 밖의 사실 판정은 「기억」으로 표시했다.
- 제안한 distractorsKo 8개와 18.1 ko 제안은 worktree `verify_lesson_content.py`의 `length_tell`(V20)과 `_ko_stems`(W19)로 확인했다. 아래 최종 제안 값을 모두 넣고 다시 세어 V20 위반 0, 오답 전용 어간 상한 초과 0이고, 문장마다 오답 하나는 정답 길이 이하다. 빈칸·decoy 제안 값은 주제 안 사용 횟수가 3회 이하다(W18).
- order 제안은 인접 교환 셋(1↔2, 2↔3, 3↔4)을 써 보고 통과한 것만 남겼다.
- CRITICAL·HIGH는 없다. MEDIUM 7, LOW 11, NIT 7.

## 1. 고칠 것

### MEDIUM

1. `[MEDIUM]` **order 16 줄 3** `Once the fire is out, the airway has to be re-established.`
   - 문제: 새 16.2는 `What do you need to re-establish the airway?`이고 why가 「어떻게 다시 확보할지는 마취과 의사가 정하고, 간호사는 필요한 것을 묻고 도와요」라고 가르친다. 그런데 order에서는 같은 간호사가 마취과 의사에게 「기도를 다시 확보해야 합니다」라고 그 사람의 처치를 일러 준다. BRIEF가 이 줄을 「지시대명사가 흐리지 않으면 둔다」고 정한 것은 알고 올린다. 흐림이 아니라 새 16.2 why와 어긋나는 것이 이유다.
   - 제안: `Once the fire is out, what do you need to re-establish the airway?`(13단어) · ko `불이 꺼지면 기도를 다시 확보하는 데 무엇이 필요하세요?` · note `필요`. order why의 「불이 꺼진 뒤 기도 재확보」 → 「불이 꺼지면 기도 재확보에 무엇이 필요한지 묻고」.
   - 인접 교환: 1↔2는 `that tube`가 받을 말이 없어지고, 2↔3은 불이 꺼진 뒤의 질문이 식염수보다 앞서고, 3↔4는 `With the airway secured`가 받을 말이 없어진다. 순서가 하나다.

2. `[MEDIUM]` **18.4 why, order 18 why** `…before we go further`
   - 문제: 18.4 why가 before we go further를 「다음 단계로 넘어가기 전의 관문」이라고 풀고, order 18 why도 「그 상태가 유지되는지 보며 다음 단계로 가요」라고 한다. 장면은 얼굴 근처 드레이프 아래에 불길이 있는 순간이라, 가스 확인이 끝날 때까지 다음 일을 하지 않는다고 읽힌다. ASA(F4)는 정해진 일을 서로 기다리지 않고 바로 하라고 하고, 같은 상황 18.3 why도 「서로 기다리지 않는다」고 가르친다. 둘이 어긋난다.
   - 제안(en과 order 줄은 그대로): 18.4 why → `make sure ... is off로 끝났다고 믿지 않고 확인한 결과를 요구해요. before we go further는 수술을 다시 이어 가기 전이라는 뜻이고, 불을 끄고 타는 것을 치우는 일은 이 확인을 기다리지 않아요.` order 18 why 끝 → `…그 상태가 유지되는지 보며 수술을 이어 갈지 정해요. 불을 끄는 일은 이 확인을 기다리지 않아요.`

3. `[MEDIUM]` **tagline 19 ↔ order 19 줄 1 · 19.3**(메인 표시 값)
   - 문제: 새 tagline `It's spreading past the field — what do we do?!` 바로 뒤에 학습자의 order 첫 줄이 `Everyone, this is spreading past the field!`다. `Everyone,`을 붙여 방 전체에 알리는 말로 바꿨지만 줄의 내용은 상대가 방금 한 말 그대로이고, 「어떻게 해요?」에 대한 답이 없다. 19.3 `This is spreading past the field — do we evacuate the room or can we knock it down?`도 앞 절이 tagline과 같다. DECISIONS 2026-12-03 기준(tagline이 학습자 대사와 겹치면 seed를 고친다)에 걸린다.
   - 제안 (가)(권고, seed라 오너 확인): tagline 19 → `It's getting bigger — what do we do?!` 새 사실을 넣지 않고, 「수술 부위를 넘어 번진다」는 판단이 학습자의 말(order 줄 1·19.3)로 남는다. 이어 읽으면 19.0·order 줄 1·19.3 모두 자연스럽다(`It's not going out`은 19.3 `can we knock it down?`과 부딪혀 쓰지 않았다).
   - 제안 (나)(tagline을 두는 경우): order 줄 1 → `Everyone, stop — we have a fire past the field!`(ko `모두 멈추세요 — 불이 수술 부위를 넘었어요`). 줄 2 `So pull the alarm…`이 그대로 받아 순서가 하나다. 19.3의 겹침은 남는다.
   - 19.3이 지시를 구하는 상대에게 결정을 되묻는 꼴인 점은 올리지 않는다. KP 19.2 `Let's decide: contain it or clear the room.`과 같은 꼴이고 검토 A §9-1이 일부러 둔 값이다.

4. `[MEDIUM]` **15.0 blank** `Fire ← ['Smoke', 'Steam', 'Sparks', 'Fire']`
   - 문제: 새 tagline이 `Is that smoke coming off the drape?!`다. 그 뒤에 `____ on the drapes — pour saline now!`를 채우면 `Smoke`가 장면에서 맞는 말이 된다(상대가 방금 연기라고 했다). `Sparks`도 식염수를 붓는 이유로 읽힌다. ko 없이 정답이 하나가 아니다. decoy `Smoke near the drapes`도 자리 0에 넣으면 새 tagline과 이어지는 문장이 되지만, ko와 다르고 끄는 행동이 남아 그대로 둬도 된다.
   - 제안: `['Blood', 'Steam', 'Fluid', 'Fire']`(정답 칸 그대로). `pour saline now`와 이어 읽으면 Fire만 남는다.

5. `[MEDIUM]` **18.3 decoy** `the supply boxes away`
   - 문제: 자리 3에 넣으면 `While you shut off the gas, I'll pull the supply boxes away!`가 된다. 문법이 맞고, 타는 드레이프를 치우는 일을 다른 물건 옮기기로 바꾼 문장이다. BRIEF 「위기 장면에서 처치를 대신하는 조립이 되어도 안 된다」에 걸린다.
   - 제안: `the burning towels away`. 조립해도 「타는 것을 치운다」는 행동이 남고 ko(드레이프)와는 다르다.

6. `[MEDIUM]` **18.3 blank** `burning ← ['dry', 'burning', 'folded', 'sterile']`
   - 문제: 환자 위에 덮인 드레이프는 멸균 드레이프이고, ASA(F4)는 드레이프와 타는 물질을 모두 환자에게서 치우라고 한다. `I'll pull the sterile drapes away!`는 이 장면에서 맞는 말이라 정답이 둘이다.
   - 제안: `sterile` → `spare`.

7. `[MEDIUM]` **order 11 줄 1 ↔ tagline 11**
   - 문제: 새 tagline은 `…the surgeon's reaching for the Bovie.`(발화원이 곧 켜진다)인데, 학습자의 첫 줄이 원리 설명 `Trapped oxygen needs a path to escape.`이고 멈추고 환기하자는 말은 줄 2에 온다. 옛 seed(급하지 않은 제안 장면)에서는 맞던 순서가 새 tagline 뒤에서는 요청을 한 박자 늦춘다.
   - 제안 (가): order를 요청부터 시작하게 다시 묶는다.
     - ① `Hold on — let's ventilate under the drapes before we start.` · ko `잠깐만요 — 시작 전에 드레이프 아래를 환기시킵시다` · note `요청`
     - ② `Trapped oxygen under there needs a path to escape.` · ko `그 아래 갇힌 산소는 빠져나갈 경로가 필요합니다` · note `이유`
     - ③ `To give it that path, let's open up the drapes a bit.` · ko `그 경로를 만들도록 드레이프를 조금 열어 둡시다` · note `방법`
     - ④ `I'll check the airflow through that gap before we begin.` · ko `시작 전에 그 틈으로 공기가 통하는지 확인할게요` · note `점검`
     - order why → `먼저 멈추고 환기하자고 말하고, 갇힌 산소라는 이유를 대고, 드레이프를 조금 열어 길을 만들고, 그 틈의 공기 흐름을 확인해요.`
     - 인접 교환: 1↔2는 `under there`가 받을 말이 없어지고, 2↔3은 `that path`가, 3↔4는 `that gap`이 받을 말이 없어진다. 순서가 하나다.
   - 제안 (나)(order를 두는 경우, seed라 오너 확인): tagline 11 → `Drapes are all up — are we good to start?`

### LOW

8. `[LOW]` **16.1 distractorsKo**(메인 표시 값: 둘 다 사실문)
   - 사실 여부: ① 「생리식염수는 기도에 남은 불씨를 끄고 열을 식혀요」는 F3과 맞는다. ② 「불붙은 튜브를 빼면 기도 안의 불길도 약해져요」는 방향은 맞지만(타는 물질을 빼는 것) 근거 문장을 찾지 못했다(기억). 둘이 서로 어긋나지는 않는다.
   - 같은 모양: 쓸 수 있었다. ASA 원문은 「생리식염수나 물」이라, 물건만 바꾼 같은 틀이 안전하다. 2026-11-24 기준(하나는 같은 모양)에 못 미친다.
   - 제안: ② → `튜브를 빼시면 바로 기도에 부을 물 준비됐어요.`(20자, 정답 24자)
   - 빈칸 `remove ← label/trim/mark`는 정답이 하나이고 위험한 조립이 없다. decoy `Saline's warm`도 통과다.

9. `[LOW]` **18.3 distractorsKo**(메인 표시 값: 둘 다 사실문)
   - ① 「가스를 차단하면 환자 쪽으로 가던 가스 흐름이 끊겨요」는 참이지만 같은 말을 되풀이한 문장이다(차단하면 끊긴다). ② 「불길은 산소가 짙게 모여 있는 쪽으로 훨씬 더 빨리 번져요」는 참이다(기억).
   - 같은 모양: 쓸 수 있었다. 치우는 물건만 바꾸면 「타는 것을 치운다」가 남아 안전하고 `drapes`에서 들린다.
   - 제안: ① → `선생님이 가스를 차단하시는 동안 제가 타는 거즈를 치울게요!`(26자, 정답 28자)

10. `[LOW]` **19.4 distractorsKo** `['도움 요청 번호는 벽 전화기 옆에 있어요.', '병원 비상 번호는 전화기에 붙어 있어요.']`
    - 문제: 두 사실문이 같은 말이다(비상 번호가 전화기 근처에 있다). 위치는 서로 다르게 적혀 있고 기관마다 다른 내용이다.
    - 제안: ② → `도움이 오면 환자를 옮길 손이 늘어요.`(16자, 정답 17자). 기관마다 다른 사실을 새로 주장하지 않는 값으로 골랐다.

11. `[LOW]` **19.1 distractorsKo ②**(B-facts) `경보를 울리면 병원 전체에 화재가 알려져요.`
    - 문제: 병원 화재 경보는 구역별로 울리거나 교환실·대응팀에만 전달되는 곳이 많다. 「병원 전체」는 사실로 가르치기에 넓다(기억).
    - 제안: `경보를 울리면 방 밖에도 화재가 알려져요.`(18자, 정답 17자). 범위를 주장하지 않는다.

12. `[LOW]` **질문 문장에서 묻는 항목을 바꾼 오답 2개** — 16.2 ① `…누가 필요하세요?`(무엇 → 누가), 20.2 ① `…중환자실 협진이 필요할까요?`(이송 → 협진)
    - 문제: TASK 2026-12-02는 질문 문장의 묻는 항목을 그대로 두고 묻는 길만 바꾸라고 한다. 둘 다 묻는 항목을 바꿨다. 다만 둘 다 간호사가 처치를 정하는 말이 아니고, 그대로 물어도 해가 없어 안전에는 걸리지 않는다.
    - 제안: 20.2 ① → `조기 삽관과 중환자실 이송이 결정됐나요?`(18자, 정답과 같음). 16.2 ①은 묻는 길만 바꾼 값(`무엇을 가져올까요?` 등)이 정답과 뜻이 겹쳐 더 나은 값을 찾지 못했다. 그대로 둬도 된다.

13. `[LOW]` **다시 자른 chunks와 decoy 모양이 어긋난 곳 4문장**(decoy가 옛 조각 모양으로 남아 어느 자리에도 맞지 않는다)
    - 13.4 `with the front`(새 조각 `with the whole team`) → `with the front office`
    - 14.3 `the parking garage's`(새 조각 `this case's fire risk`) → `the parking garage's fire risk`
    - 19.4 `while you mop`(새 조각 `while` / `you pull the alarm`) → `until`
    - 20.4 `of the lobby`(새 조각 `for any signs of swelling`) → `for any signs of the lobby`
    - 낱말은 검토 B가 통과시킨 것을 두고 모양만 새 조각에 맞춘 값이다. 19.4만 낱말을 바꿨다(`you mop the floor`로 맞추면 경보를 다른 일로 바꾼 문장이 된다).
    - KP 재절단 12.0·13.0·17.2와 12.3은 decoy가 새 조각 자리에 맞는다.

14. `[LOW]` **16.3 decoy** `the front desk`
    - 문제: 새 chunks 네 자리 어디에 넣어도 모양이 맞지 않고(`I'll call for help the front desk…`), 장면과 동떨어진 말이다.
    - 제안: `until`(자리 2). `and disconnect the …` 꼴은 마취과 처치의 대상을 바꾼 문장이 되어 피했다.

15. `[LOW]` **새 문장의 빈칸 오답이 장면과 동떨어진 곳 3문장**(TASK 실패 6번)
    - 16.3 `circuit ← pager/chart/drain`: `disconnect the pager`·`the chart`는 낱말만 보고 걸러진다. → `['warmer', 'camera', 'drain', 'circuit']`
    - 18.0 `oxygen ← monitor/pager/phone`: `to the patient`와 맞지 않아 셋 다 읽자마자 걸러진다. → `['fluid', 'suction', 'oxygen', 'irrigation']`. `gas`·`air`는 장면에서 맞아 쓰지 않는다.
    - 16.4 `pieces ← sponges/labels/pages`: `pages`는 소리만 닮은 말이다. → `needles`

16. `[LOW]` **19.1 decoy** `in the hall`(검토 B 통과 값, finding 5와 같은 시험)
    - 문제: 자리 1에 넣으면 `Pull the alarm in the hall now.`가 된다. 문법이 맞고 도움 요청이 빠진 문장이다.
    - 제안: `and call for lunch`. 조립해도 뜻이 통하지 않아 도움 요청을 대신하는 문장이 되지 않는다.
    - 15~19의 나머지 위기 문장은 `decoy@N` 조립을 모두 읽었다. 뜻이 통하지 않거나(15.1~15.4, 17.0~17.4, 18.0~18.2, 19.0, 19.2, 19.3) 정답 행동이 남는다(15.0, 16.0, 18.4).

17. `[LOW]` **16.4** `Let's check the tube for any missing pieces once it's out.`
    - 문제: `it`이 튜브인지 불인지 흐리다. ko는 튜브로 옮겼고 why의 둘째 문장은 「불이 꺼진 뒤」라고 한다. 같은 주제의 `once it's out`은 불을 가리킨다(order 15 줄 4, 옛 16.2). K3을 바꾼 이유와 같은 흐림이다. ko 「튜브를 빼면 빠진 조각」도 빼다·빠지다가 겹쳐 읽기 어렵다.
    - 제안: `Once the tube is out, let's check it for any missing pieces.` · chunks `Once / the tube is out / , let's check it / for any missing pieces / .` · ko `튜브를 빼면 떨어져 나간 조각이 없는지 같이 확인해요.`(V5·V8·V9는 확인하지 않았다). en을 두려면 ko만 고친다.

18. `[LOW · 오너 확인]` **18.1 ko** `산화제를 끊으면 불에 가는 산소가 끊겨 불길이 약해집니다.`
    - 문제: 고친 ko도 「불에 가는 산소가 끊겨」라고 해서, 같은 문장 why의 「공기 중 산소는 남아서」와 어긋난다. en `starves the fire`의 과장(검토 B 지적)이 ko에 남았다.
    - 제안: `산화제를 끊으면 불을 키우던 산소가 줄어 불길이 약해집니다.` 지금 오답 둘과 V20을 통과한다. w-starve의 exKo도 함께 맞춘다.

### NIT

19. `[NIT]` **20.1 distractorsKo ②**(B-facts) `협착음은 들이쉴 때 나는 높은 소리예요.` 협착음은 날숨이나 양쪽에서도 난다(기억, 검토 A F11은 확인 못 함). → `협착음은 주로 들이쉴 때 나는 높은 소리예요.`(19자)
20. `[NIT]` **15.1 distractorsKo ①**(B-facts) `덮어 끌 때는 젖은 수건을 주로 써요.` 「주로」는 근거가 없다(기억). → `덮어 끌 때는 젖은 수건을 쓰기도 해요.`
21. `[NIT]` **11.3 distractorsKo ②**(B-facts) `조금만 열어도 갇힌 기체가 빠집니다.` 확인 없이 다 빠진다고 읽힌다(11.4는 흐름을 확인하라고 가르친다). → `조금만 열어도 갇힌 기체가 덜 고입니다.`(17자)
22. `[NIT]` **order 20 줄 3** `If you see those, do we need…` 앞 줄이 `soot, stridor, or facial swelling`이라 `any of those`가 맞다. → `If you see any of those, do we need early intubation and ICU transfer?`(14단어). 인접 교환 판정은 그대로다.
23. `[NIT]` **order 20 줄 1 ↔ tagline 20** 새 tagline `Okay, it's out — the drapes are off now.` 뒤에 학습자의 첫 줄이 `The fire's out — …`을 다시 말한다. 같은 줄에 새 내용(평가 제안)이 이어지고, order 카드는 tagline 없이 네 줄만 보이므로 그대로 둬도 된다. 줄이려면 `With the fire out, let's assess for airway burns and inhalation injury.`
24. `[NIT]` **decoy·빈칸 낱말 되풀이** `label`이 16~17에서 다섯 번 나온다(16.1 빈칸 `label`, 16.4 빈칸 `labels`·decoy `for the label`, 17.2·17.4 decoy `with a label`). `lobby`는 12.0·13.1·20.4 decoy와 19.2·20.2 빈칸에 나온다. 보고만 한다.
25. `[NIT]` **12.0 distractorsKo ①** `알립니다: 소작기가 곧 활성화됩니다.` 정답과 「지금/곧」만 다르고 `is going active`는 「곧」으로도 옮겨진다. 뜻 차이가 약하다(검토 B 통과 값이라 보고만).

## 2. 메인 세션이 표시한 값 — 항목별 답

- **16.0**: 통과. ① 「연기가 있어요」는 같은 틀·들리는 자리·안전. 빈칸 `Airway ← Drape/Gown/Hair`는 `in the tube`로 정답이 하나다. decoy `in the circuit`은 ko와 다른 문장이고 알리는 행동이 남는다.
- **16.1**: 사실문 둘은 사실과 안전에 걸리지 않는다. 같은 모양 하나를 쓸 수 있었다(finding 8). 빈칸 `remove`는 통과.
- **16.2**: why·decoy 통과(`did you use`는 ko와 다른 질문이 된다). ①은 finding 12(그대로 둬도 됨). 빈칸 `kit`·`incision`은 `re-establish`와 어울리지 않아 약하지만 정답은 하나다.
- **18.0 ①** 「환자에게 가는 산소를 차단해 주실래요?」: 통과. 정답은 상태를 묻고 오답은 요청해서 뜻이 분명히 다르다. 요청 꼴은 검토 A 기준(산소는 묻고·확인하고·요청한다)이 허용하는 말이고, 간호사가 차단을 정하거나 직접 하는 말이 아니다. 「환자에게 가는」이 남아 벽 밸브로 읽히지도 않는다. 빈칸만 finding 15.
- **20.2**: why·chunks·decoy 통과. ①만 finding 12.
- **order 16**: 줄 1·2는 새 문장과 맞고(`that tube`가 줄 1을 받는다) 인접 교환 셋 모두 부자연스러워 순서가 하나다. 줄 2는 식염수를 기도에 붓는다고 말하고 행동을 미루지 않는다. 줄 3만 finding 1.
- **order 18 줄 1**: 통과. 줄 2 `Once it's shut, confirm…`의 `it`이 줄 1을 받아 순서가 하나다. 「묻고, 닫히면 소리 내어 확인받는다」로 why와 맞는다. why의 「다음 단계로」만 finding 2.
- **order 20 줄 3**: 질문 꼴이 why(「필요한지 묻고」)와 맞고 `Either way`가 그 질문을 받아 순서가 하나다. finding 22만.
- **order 19 줄 1**: 되풀이로 읽힌다(finding 3).
- **swap 14 오답** `…with anesthesia later.`: 통과. 집도의를 그 사람 앞에서 3인칭으로 부르지 않게 됐고 note 「한 사람과 나중에」와 맞는다.
- **상황 16 goal 순서 [1,2,2,1,2]**: 맞다. 16.0 알림·16.3 도움 요청이 goal 1, 16.1 식염수·16.2 필요 묻기·16.4 조각 점검이 goal 2다.
- **personality 제안 값 11·13·15·17**: 넷 다 상대를 묘사하고 tagline과 맞는다(11 진행 상황을 알림, 13 묻는 쪽, 15 머뭇거리며 물음, 17 놀라 외침). 학습자를 묘사하는 값은 없다.
- **16.3**: 사실문 둘 다 참이다(F3). 같은 모양은 어렵다. 학습자 쪽을 바꾸면 도움 요청이 준비로 바뀌고, 상대 쪽을 바꾸면 마취과 처치를 바꾼다. 사실문 둘을 허용한다. 다만 ②는 「분리하면 떨어진다」는 되풀이라 약하다.
- **16.4**: 사실문 둘 다 참이다(①은 F3, ②는 기억). 같은 모양은 확인 대상이나 확인 동사를 바꾸게 되어 어렵다. 허용.
- **18.3**: finding 9(같은 모양 가능).
- **18.1 ①** 「산화제는 불이 붙는 데 필요한 세 요소 가운데 하나입니다」: 참이고 상황 0과 맞는다. ②도 참이다(기억). 원리 문장이라 사실문 둘을 허용한다.
- **18.3 ①**: 참이지만 같은 말을 되풀이한다(finding 9).
- **12.3**: 새 상대와 맞는다. `you`가 집도의이고 ko가 「선생님이 켜시기 전에」다. tagline `Bovie, please — I'm ready to start.` 뒤에 스크럽이 하는 말로 이어진다. 오답 둘(팁 주변 살피기, 출력 읽기)은 같은 틀이고 안전하다.
- **11.2**: 새 ko와 오답 둘(온도·습도)이 같은 틀이고 `concentration`에서 들린다. 통과.
- **17.3**: 새 ko와 오답 둘 통과. ① 「얼굴」은 불이 난 곳만 바꾸고 지시는 그대로다.

## 3. seed가 바뀐 상황 — 상황별 판정

| 상황 | tagline·persona | 문장·뉘앙스·order 역할 |
|---|---|---|
| 11 | 그대로 둬도 됨(order를 두려면 tagline 고침, finding 7 (나)). personality 제안 값 맞음 | 뉘앙스 맞음(순회간호사 → 스크럽). order 줄 1 순서를 고침(finding 7). 11.3 ① 「집도의에게」는 상대가 스크럽이라 3인칭이 맞다 |
| 12 | 그대로 | 맞음. 12.3·context fix(환자에게 `The surgeon is…`)·order 모두 집도의를 그 앞에서 3인칭으로 부르지 않는다 |
| 13 | 그대로. personality 제안 값 맞음 | 맞음(순회간호사 → 수술팀, 상대는 그 팀의 스크럽). 13.4 decoy 모양만(finding 13) |
| 14 | 그대로 | 맞음. tagline `…anything else before we begin?` → 14.0·order 줄 1로 이어진다. 14.3 decoy 모양만(finding 13) |
| 15 | 그대로. personality 제안 값 맞음 | 역할 맞음(스크럽 → 순회). 15.0 빈칸이 새 tagline과 부딪힘(finding 4). slider의 머뭇거리는 보기가 상대의 말투와 겹치지만 오답 보기라 맞다 |
| 16 | 그대로. brief·goals 맞음 | 문장·swap·slider·context 맞음. swap 16 정답·note는 새 KP와 어긋나지 않는다. order 줄 3(finding 1), 16.3 decoy·빈칸(14·15), 16.4(17) |
| 17 | 그대로. personality 제안 값 맞음 | 맞음(순회간호사 → 스크럽). tagline `Wait — her gown's smoking!` → 17.0 지시로 이어진다 |
| 18 | 그대로. brief·goals 맞음 | 문장·뉘앙스 맞음. swap 18 오답(옛 18.0 문자열)은 「명령하는 모양」 오답으로 새 18.0과 맞는다. 18.4 why·order why(finding 2), 18.3 decoy·빈칸·오답(5·6·9) |
| 19 | 고침 제안: `It's getting bigger — what do we do?!`(finding 3, 오너 확인) | 뉘앙스 맞음(책임 간호사 → 팀). order 줄 1·19.3이 tagline을 되풀이함. 19.4 오답·decoy(10·13), 19.1 오답·decoy(11·16) |
| 20 | 그대로 | 맞음. order 줄 1이 tagline을 조금 되풀이함(finding 23, 둬도 됨). 20.2 ①(12), 20.4 decoy(13) |

## 4. 찾아봤지만 잘 처리된 부류

- 단어 예문 연쇄: 새 KP 5문장을 예문으로 쓰는 단어(w-remove·w-reestablish·w-shut·w-off·w-early·w-intubation·w-icu·w-transfer)의 example·exKo가 새 en·ko와 같다. w-flood는 지워졌고 w-stop·w-disconnect·w-circuit은 16.3으로 옮겨졌다. 옛 문자열(`flood the field`·`at the source`·`stop the gas`·`We may need early`)은 swap 16·18의 오답 보기에만 남았다.
- 새 KP 5문장의 오답: 간호사가 환기 중단·회로 분리·튜브 제거·산소 차단·삽관을 정하거나 하는 말로 되돌린 값이 없다.
- 안전: 식염수를 기도가 아닌 곳에 붓는 값, 벽 밸브를 첫 단계로 잠그는 값(18.2의 옛 복도 밸브 오답은 바뀜), 확인 없는 안심, 호출·보고 대상을 바꾼 값을 찾지 못했다.
- 3인칭: 집도의 상황 12·14에서 「집도의」·`the surgeon`으로 상대를 부르는 대사가 없다. 마취과 상황 16·18·20의 대사에 `Anesthesia,` 호격이나 「마취과에서」가 남지 않았다(why·note의 설명 문장에만 있다).
- 오답 어미: 새로 쓴 오답은 정답과 같은 격식이다. `~답니다`·`~려고`와 관형절 앞 단계 꼴이 새 값에 없다.
- order 12·13·14·15·17: 인접 교환이 모두 부자연스럽고 새 tagline 뒤에 이어진다.
- B-facts(11.0~20.1) 가운데 위에 적지 않은 값(11.0, 11.3 ①, 12.2, 13.2, 14.0, 14.4, 17.0, 17.2 둘, 19.0, 19.1 ①, 19.3 둘, 20.0 둘): 사실과 안전에 걸리지 않는다(F4·F5와 기억).
- context 12·16·17·18의 고친 장면과 slider 12·15·17·18의 고친 보기: 화자·청자가 새 seed와 맞고 why가 F4(대피는 처음 시도로 꺼지지 않을 때)와 맞는다.

## 5. 오답 둘이 모두 사실문인 문장(상황 11~20, 50문장 가운데 19문장)

13.3 · 14.1 · 15.1 · 15.4 · 16.1 · 16.3 · 16.4 · 17.0 · 17.1 · 18.1 · 18.2 · 18.3 · 18.4 · 19.0 · 19.1 · 19.2 · 19.3 · 19.4 · 20.1

- 13.0도 주어(「가슴 위쪽 수술은」)만 같은 사실문 둘이다. 넣으면 20문장이다.
- 같은 모양을 쓸 수 있었던 것: 16.1(finding 8), 18.3(finding 9).
- 약하게 가능: 18.2는 전달 방식만 바꾸는 길(`손을 들어 확인하세요`)이 있지만, 팀이 듣지 못하게 되는 말이라 사실문을 두는 쪽이 안전하다.
- 나머지는 원리·판단·위기 지시 문장이라 사실문 둘을 허용한다.

## 종합 판정

고친 뒤 내보낼 수 있다: CRITICAL·HIGH는 없고, MEDIUM 7건(order 16 줄 3, 18.4·order 18 why의 「관문」, tagline 19 되풀이, 15.0 빈칸, 18.3 decoy, 18.3 빈칸, order 11 줄 1)을 고치면 새 KP 5문장과 seed 10상황은 역할·안전 기준에 맞는다.
