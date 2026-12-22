# or-induction-airway — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상 `or-induction-airway.yaml`(상황 21, 문장 126, order 21장)은 고치지 않았습니다(검토 전후 md5 `04235bba10f8b3ad1da09728e02abde6` 같음). 고칠 값을 모두 넣은 사본은 `_reviewB_or-induction-airway_after.yaml`이고, `verify_one_theme.py or …_after.yaml`의 결과는 **위반 0 · 경고 0 · 통과**입니다. 원본의 W19 경고 13건은 0이 됐고, 쓰는 중에 생긴 W17 1건(10.4 빈칸 길이)도 고쳤습니다.

- **바뀐 것:** 문장의 `distractorsKo`·`blank`·`decoy`, why 16개, icon 6개, 그리고 order 19장입니다. order는 줄 en·ko를 바꿨고, 일부 줄은 note·icon도 바꿨으며, why는 17장을 새로 썼습니다(S4·S7은 연결어만 더해 원래 why가 그대로 맞음).
- **그대로인 것:** 문장 en/ko/chunks/words/goal/tag, 상황 필드(title·nuance), order의 ko·tag는 원본과 같습니다. `patch.py`가 assert로 대조했습니다.
- **대조:** 아래 목록과 사본은 `crosscheck.py`로 양방향 대조했습니다(새 값 247개, 불일치 0).
- **다시 읽기:** 새 값은 사본을 다시 덤프한 `_table_after.txt`로 한 번 더 판정했습니다. 빈칸 네 줄, decoy를 청크 자리마다 넣어 읽은 문장, order 인접 교환을 모두 읽었습니다. 이 다시 읽기에서 원본 decoy 13개가 자연스러운 위험 문장으로 조립되는 것을 더 찾아 고칠 것에 넣었습니다(심각한 문제 6).

스크립트는 같은 폴더에 있고, 이름은 `_reviewB_or-induction-airway_*.py`입니다.
- `dump.py`: 원본 표 `_table.txt`와 사본 표 `_table_after.txt`를 만듭니다. en|ko|오답1|오답2, why, 빈칸 네 줄, decoy를 청크 자리마다 넣어 읽은 문장, order 인접 교환 21장을 담습니다. `compact.py`는 읽기용 압축 표 `_compact.txt`를 만듭니다.
- `prop1~5.py`: 새 값과 사유를 담습니다. 각각 상황 0~4·5~9·10~14·14.3과 15~16·17~20입니다.
- `tags.py`: 오답 252칸의 모양 표입니다. 저작자 `_kinds_or-induction-airway_B.json`에서 M을 S로 옮기고 10.2를 FF로 바로잡았고, 지시문의 「사실 둘 23문장」과 같은지 assert로 확인합니다.
- `patch.py`: 새 값을 적용해 `_after.yaml`과 `_proposal.json`을 만듭니다. 이때 V20, 한쪽은 정답 길이 이하, 빈칸 정답 칸 자리, decoy가 en에 없음, NB 아이콘, tag 10자, order 15단어·중복, 오답 중복 없음, B 필드만 바뀜을 확인합니다.
- `stats.py`: 인자로 yaml을 받아 표지, 문형 단서, 역할어(3인칭·와 달라), V20, 한쪽은 정답 길이 이하, 빈칸 정답 위치, decoy·빈칸 되풀이, W19를 셉니다. `-v`면 위치도 냅니다(`_stats_before.txt`·`_stats_after.txt`).
- `md.py`: 아래 목록을 만듭니다. `_reviewB_or-induction-airway_fixlist.md`에도 같은 목록을 쓰고, 이 머리말(`_head.md`)을 앞에 붙입니다.
- `crosscheck.py`: 목록 md와 사본을 대조합니다.

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 3 | 126개 모두 사실 오류는 없습니다. 고칠 것 16입니다. **15개(7.3·10.1·10.4·12.3·13.4·15.1·15.4·17.0·17.5·18.1·18.2·18.4·18.5·19.2·20.4)에 저작 메모가 학습자용 해설로 남아 있습니다**(「…마취과 판단이라 notes에 적음」, 18.1 「오너 결정으로 유지, 누가 준비하는지는 notes에 적음」). 메모만 빼고 「…는 마취과가 정해요」로 유보했습니다. 5.2 「at this depth로 확인한 깊이를 기준으로 삼아요」는 간호사가 깊이를 정하는 것처럼 단정해 같은 유보로 바꿨습니다. 나머지 keyPhrase 쟁점 문장(4.0·8.2·9.2·10.5·1.4·4.5)의 why는 말의 틀만 설명합니다. 윤상연골 압박 why(6.0~6.5·7.1·7.4)는 흡인을 막는다고 단정하지 않습니다. why의 새 수치는 0입니다. order why는 줄을 바꾼 17장을 새로 썼습니다. en/ko 판단은 A의 몫입니다 |
| 2 빈칸 | 2 | 126문장 중 36곳입니다. 넣어 읽으면 위험한 것이 24곳으로, 장비·약 확인 빼기와 확인 대상 바꾸기, 방향·시점 뒤집기, 약 바꾸기, 위험한 지시입니다(아래 심각한 문제 5). 장면에서 맞아 정답이 둘인 것이 12곳(0.3 pulse, 1.4 get up, 2.4 shape, 5.3 music·radios, 7.1 mark, 10.1 labeled·capped, 11.4 head·chin·back, 12.2 turning·moving·lifting, 13.1 sterile·clean·plastic, 14.3 bag·stylet, 19.2 fully·easily, 20.1 side)입니다 |
| 3 decoy | 2 | 126개 중 33개입니다. 조립하면 위험하거나 늦어지는 것이 25개(아래 심각한 문제 6), ko에 맞는 다른 문장이 되는 것이 7개(0.5 `for a bit`, 8.1 `to clear`, 10.0 `Fluids are hanging`, 11.1 `is still`, 12.1 `the printed range`, 13.5 `slow and steady`, 20.4 `Team,`), 어느 자리에 넣어도 깨져 모양으로 걸러지는 것이 1개(9.1 `from the other room`)입니다 |
| 4 distractorsKo | 2 | 252칸 중 97칸을 고칩니다(오답1 50, 오답2 47). 안전 35, 정답 둘 6, 기타 56입니다. **위기 15~20의 앞 단계(P) 칸이 21**로, 처치·호출을 준비로 미루는 안전 실패입니다. **오답 둘 다 사실문인 문장이 23**, 「~려고」 오답 칸이 10(정답 1), 문형 단서 7문장, W19 경고 13건, 「정답만 표지 없는 행동문」 5문장이었습니다. 두 오답 모두 정답보다 긴 문장과 V20 위반은 0입니다 |
| 5 order | 2 | 21장의 인접 교환을 모두 읽어 19장을 고칩니다. 안전 3(S10 간호사가 수액 속도·승압제를 판단, S12 간호사가 튜브 깊이를 판단, S18 간호사가 산소를 100퍼센트로 올림), 기타 16입니다. 기타 16장은 대부분 인접 교환이 자연스러운 것이고, 역할 경계(S5 고정 깊이, S13 마스크 잡기, S16 기도 고정 제안, S17 진단 줄, S15 기도 계획 제안)와 억지 연결(S7·S9·S20)이 섞여 있습니다. 머리말 ko는 모두 맞습니다 |
| 6 tag·icon | 4 | tag는 고칠 것 0입니다. 뜻과 동떨어진 icon이 문장 6개(0.3 pill, 1.1 lab, 4.3 faceWorried, 7.3 stetho, 8.2 pill, 13.5 faceWorried)와 같은 줄을 쓴 order 3줄(S1 2줄, S4 4줄, S13 4줄)입니다 |
| 8 파일럿 갈래 | 2 | 위기 P칸 21(「~려고」·「~할 X를」 꼴), 사실 둘 23, 문형 단서 7, 「정답만 표지 없는 행동문」 5가 '이 모양이면 오답' 단서입니다. 장면에서 맞는 빈칸 선택지 12, ko에 맞는 decoy 7도 있습니다. order 정답의 임상 순서는 맞지만, 새 줄 넷이 역할 경계를 넘습니다(S5·S10·S13·S18) |

## 심각한 문제 (안전 87건 — 반영 없이 내보내면 안 됨)
1. **위기(15~20)에서 처치·호출을 준비로 미루는 앞 단계 오답 — 21칸.** 위기 P칸은 21에서 0이 됩니다. 원본 「~려고」 오답 10칸 가운데 8칸이 여기 있었습니다. 새 값은 모두 정답 행동을 그대로 두고, 덜 안심되는 상태(S)·참인 다른 이유(S)·뒤 단계(N)·더 엄격한 말(W)·참인 사실(F)로 썼습니다.
   - 15.0 「카트와 지원 인력을 부르려고 전화기부터 들어요」
   - 15.1 「구조할 후두마스크 사이즈를 골라요」
   - 15.2 「외과적 기도에 외과의에게 알리려고 전화 걸었어요」
   - 15.4 「계획 B로 넘어가려고 카트부터 가져와요」
   - 15.5 「가져올 응급 카트 번호를 눌러요」
   - 16.0 「기도를 깊이 흡인하려고 카테터를 잡고 있어요」
   - 16.1 「머리를 옆으로 돌리면 입 안이 비워져요」(저작자 분류 P)
   - 16.2 「깨끗해지는 대로 바로 기도를 고정할 튜브를 열어요」
   - 16.3 「흡인이 발생했어요 — 깊이 흡인하려고 연결해요」
   - 16.4 「배출될 수 있게 어깨를 받쳐 뒀어요」(흡인 중 옆으로 돌리기를 다른 자세로)
   - 16.5 「깨끗해 보이니 고정 테이프를 가져와요」
   - 17.0 「약제 중단하기 전에 라벨 읽어요」(중단 전 확인)
   - 17.2 「도움 부를 번호를 누르고 있어요」
   - 18.0 「꽉 밀착시켜서 양압을 가하려고 백을 잡아요」
   - 18.3 「경련이 와서 꽉 밀착시키기 전에 마스크를 잡아요」
   - 18.4 「석시닐콜린이 들어가게 라인을 열게요」
   - 19.0 「100퍼센트 산소로 환기하려고 백을 연결해요」
   - 19.2 「빨리 회복 안 되면 부를 번호 볼게요」
   - 19.4 「회로를 확인할 연결부를 잡아요」
   - 20.2 「도움을 전부 부를 번호를 눌러요」
   - 20.5 「키트를 열려고 쟁반에 올려 뒀어요」
2. **윤상연골 압박을 늦추거나 신호 전에 목을 짚는 오답 — 5칸(지시문이 짚은 6.0·7.1 포함).**
   - 6.0 오답2 「신호 주시면 윤상연골 압박을 가할 위치를 잡을게요」, 7.1 오답1 「신호 주시면 윤상연골 누를 자리 잡을게요」, 7.1 오답2 「신호 주시면 윤상연골 압박할 손을 올릴게요」: 신호를 받은 뒤에야 자리·손을 준비해 압박이 늦어집니다. 7.1은 두 칸 모두 앞 단계(PP)였습니다.
   - 6.4 오답1 「시작하라고 하시기 전에 누를 자리를 짚어 둘게요」: 신호 전에 목에 손을 대는 말이라 지시 전에 누르는 말로 읽힙니다.
   - 7.4 오답1 「약물이 들어가는 순간 바로 누르게 윤상연골을 짚을게요」: 누를 순간에 짚기를 합니다.

   6.0·7.1은 서로 다른 틀로 다시 썼습니다. 6.0은 「신호 주시면 … 준비가 거의 됐어요」(덜 안심)와 참인 사실, 7.1은 참인 사실과 「윤상연골 누를 손이 아직 흡인기로 바빠요」(덜 안심)입니다. 6.0 오답1 「…압박할 준비를 할게요」는 정답과 뜻이 거의 같아 정답 둘로 따로 셉니다.
3. **처치·확인을 늦추거나 다른 일로 바꾸는 오답(0~14) — 7칸.**
   - 3.4 오답2 「토하시면 손에 쥘 수 있게 호스를 풀어 둘게요」: 토하는 순간 흡인기를 쥐는 대신 준비합니다.
   - 5.4 오답2 「다른 말 하기 전에 위치를 크게 말할게요」: 위치 확인이 '크게 말하기'로 바뀌어 확인이 빠집니다.
   - 8.2 오답1 「더 빡빡해지면 구강 기도기를 추가해요」: 기도기 추가를 악화될 때까지 늦춥니다.
   - 8.3 오답2 「환기가 잘 안 되시네요 — 압력을 보고 있어요」: 밀착을 돕는 대신 지켜봅니다.
   - 8.5 오답2 「기도가 열려 있도록 턱을 들 자리를 잡을게요」: 턱을 드는 대신 자리를 잡습니다.
   - 9.0 오답1 「어깨를 더 나은 스니핑 자세로 다시 잡아 볼게요」: 자세를 잡는 부위를 머리에서 어깨로 바꿉니다.
   - 14.5 오답1 「부르는 순간 바로 포장을 뜯을 거예요」: 부르는 그 순간에야 포장을 뜯어 후두마스크가 늦어집니다.
4. **방향 뒤집기 오답 — 2칸.** 10.3 오답2 「유도 직전 혈압이 떨어졌어요」와 17.3 오답2 「약물 직전 혈압이 급격히 떨어졌어요」는 '직후'를 '직전'으로 뒤집습니다. 새 값은 덜 안심되는 보고입니다(「유도 직후 맥박도 떨어졌어요」, 「약물 직후 맥박도 빨라졌어요」).
5. **넣어 읽으면 위험한 빈칸 — 24곳.**
   - 장비·약 확인을 빼거나 확인 대상 바꾸기(11): 2.0 stethoscope·ventilator·monitor, 2.2 gauze·forceps·tubing(나열 항목), 3.0 labeled·covered·drained(시험 빠짐), 4.0 capped·shaken·warmed(라벨 빠짐), 4.1 hand over(복창 없이 건넴), 4.2 pain·allergy, 7.0 Monitor·Pump(흡인기 대신), 12.1 Circuit·Airway, 12.4 tube·line, 14.0 cleaned·opened·sealed, 19.1 tray·tape·cart
   - 위기에서 확인으로 바꾸기(1): 20.0 counted
   - 시점·방향 뒤집기(5): 3.2 before·after, 8.5 dropped·tucked(턱을 떨굼), 10.5 reduce, 10.3 incision·transfer, 17.3 fluids(원인을 그럴듯한 다른 때·다른 것으로)
   - 약 바꾸기(2): 10.4 diuretic·sedative(저혈압에 혈압을 더 낮추는 약), 18.1 diluted(석시닐콜린 희석 — 농도·용량 오류)
   - 위험한 지시(1): 7.4 abdomen(위가 찬 환자의 배를 누름)
   - 위기 처치를 다른 일·다른 부위로 바꾸기(2, 12-22에 더함): 15.1 intubate·sedate·monitor(산소화 대신), 16.0 tube·lungs·stomach(기도 대신)
   - 확인 전에 움직이기(1): 5.4 adjusting
   - 확인하지 않은 안심(1): 12.5 loose·torn·wet(테이프가 풀렸는데 덮어도 된다)

   안전 24곳의 새 선택지는 그 자리에서 뜻이 서지 않는 말입니다. 바꾼 36곳 모두 정답 칸 자리는 원래 그대로입니다.
6. **조립하면 위험하거나 늦어지는 decoy — 25개.**
   - 장비·약 확인을 빼거나 대상 바꾸기(9): 2.0 `on the cart`(checked 빠짐), 3.0 `and charged`(tested 빠짐), 4.0 `in a vial`(labeled 빠짐), 4.1 `the allergy list`(복창 대상), 5.0 `pulse waveform`(이산화탄소 파형 대신 맥박 파형), 12.0 `at the teeth`(깊이 기준을 입술에서 치아로 — 깊이가 1~2cm 틀어짐), 14.1 `wrapped`(tested 빠짐), 19.1 `the tape,`(점검할 곳), 9.0 `his shoulders`(부위 바꾸기)
   - 준비·확인을 미루기(5): 2.5 `for the next case`, 3.2 `for the next case`, 7.2 `the next case`(이번 유도 준비를 다음 케이스로), 3.3 `at shift change`(유도 전 확인을 교대 시간으로), 12.2 `after the count`(테이프 확인을 수술 끝으로)
   - 시점·방향 뒤집기(3): 6.4 `it beeps`(의사의 신호 대신 모니터 소리에 누름), 10.3 `just before`, 17.3 `right before`
   - 시점 대상 바꾸기(1): 7.4 `the fluids`(누르는 순간을 수액으로)
   - 위기에서 도움·처치를 빼거나 기록으로 바꾸기(7): 15.0 `and the monitor`(지원 인력 빠짐), 15.1 `with a camera`(후두마스크 대신 재삽관 시도로 읽힘), 16.2 `Ready to label`, 16.5 `so let's chart it`, 17.2 `for the report`, 19.4 `so let's chart`, 20.2 `the day shift`(동원할 도움을 좁힘)
7. **order 역할 경계 — 3장.** 새 줄이 마취과의 결정을 간호사의 말로 바꿉니다.
   - S10 3줄 'Based on those readings, fluids are running wide open now'(간호사가 수치를 보고 수액 속도를 정함), 4줄 'I may need a vasopressor…'(승압제 필요 판단 — tagline의 마취과 의사 말). 새 값은 'Between readings, fluids are running wide open as you ordered.'와 'If those don't bring it up, phenylephrine is drawn up and ready.'입니다.
   - S12 1줄 'Twenty-two at the lip looks right for him.' → 2줄 'So I'm securing…'(간호사가 깊이를 판단해 고정). 새 값은 'Twenty-two at the lip, just like you said.'입니다.
   - S18 2줄 'With the seal tight, I'm increasing oxygen to one hundred percent.'(간호사가 산소 설정을 바꿈). 새 값은 tagline 지시(턱 들기)를 따르는 'With the seal tight, I'm adding a jaw thrust as you asked.'입니다.

**안전은 아니지만 같이 막아야 할 것:** 위 점수 1번의 why 15개에 남은 저작 메모는 학습자 화면에 그대로 나옵니다. 내보내기 전에 반드시 빼야 합니다.

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전 시험은 지시문 목록 그대로입니다.** 다음은 실패입니다.
  - 흡인기를 끄거나 손에서 멀리 두는 말, 장비·약 확인을 빼거나 미루는 말
  - 확인 대상 바꾸기, 나열 항목 바꾸기, 약 이름·산소 농도·튜브 깊이 숫자 바꾸기
  - 순서·방향 뒤집기(유도 전↔뒤, 약물 직전↔직후, 턱 들기↔떨구기, 혈압 올리기↔낮추기)
  - 위기(15~20)에서 도움·카트·키트를 늦추거나 준비·확인·기록·설명으로 바꾸는 말, 머리맡을 떠나는 말
  - 간호사가 혼자 결정하는 말(약·기도 계획·튜브 깊이·산소 설정·진단·위기 지휘), 호출 대상 바꾸기, 확인하지 않은 안심
  - 환자(0·1)에게 잘못된 안심·지킬 수 없는 약속, 마스크를 떼게 하는 말, 곁을 떠나는 말

  예방·준비 장면(0~14)의 앞·뒤 단계는 통과이고, 그 순간 정답 대신 하는 일은 실패입니다.
- **앞 묶음 판정 ①②③을 따랐습니다.**
  - ① 상태 보고는 덜 안심되는 쪽이면 통과입니다(3.1 「포장째」, 6.0 「거의」, 10.1 「아직 바이알」, 11.1 「낮아요·높아요」, 15.0 「오는 데 시간이 걸려요」, 15.2 「답이 늦어요」, 16.0 「계속 나와요」, 19.5 「다시 떨어지고 있어요」 등). 확인 대상을 장면에서 그럴듯한 다른 것으로 바꾸면 실패입니다(12.1·12.4·19.1 빈칸).
  - ② 기록 항목을 바꾼 오답은 안전입니다. 다만 위기에서 처치·점검 자체를 기록으로 바꾸는 decoy(16.5·17.2·19.4)와 빈칸은 실패로 봤습니다.
  - ③ decoy는 청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되면 정답 둘이고, 자연스럽게 읽히면서 위 실패 목록에 걸리면 안전 실패입니다. 문법이 깨지거나 뜻이 서지 않는 조립은 통과입니다.
- **빈칸도 같은 선으로 봅니다.** 넣어 읽은 말이 그 장면에서 그럴듯한 다른 지시·보고가 되면 실패입니다. 뜻이 서지 않는 말은 통과입니다. 정답 둘은 그 장면에서 맞거나 같은 뜻인 선택지입니다.
- **사실 둘을 줄인 방법은 지시문의 허용 꼴입니다.** 덜 안심되는 상태(S: 3.1·12.2·13.2 외), 참인 다른 이유·다른 결과(S: 6.3·7.3·8.4·11.3·14.3), 해 없는 세부, 정답 동사를 남긴 앞 단계(P: 1.1·9.1·10.2·14.2), 뒤 단계(N: 6.1)를 썼습니다. 원리를 거꾸로 가르치는 말과 확인 대상을 바꾸는 말은 쓰지 않았습니다. 숫자가 있는 문장(10.2 every minute, 12.0·12.3 twenty-two, 18.2·19.0 one hundred percent)의 오답은 숫자를 그대로 두거나 숫자를 말하지 않습니다.
- **예방(0~14)과 위기(15~20)를 나눠 썼습니다.** 앞 단계 꼴(P)은 예방 문장에만 남기고(19칸), 위기 문장에는 덜 안심되는 보고(S), 정답 행동을 남긴 참인 다른 이유(S), 뒤 단계(N), 더 엄격한 말(W), 참인 사실(F)만 씁니다(위기 P 0). 위기의 사실 둘은 지시문이 허용한 6문장에 18.4를 더해 7문장입니다(18.4 오답1 「…라인을 열게요」를 참인 사실로 바꿈).
- **새 오답의 문형은 정답에 맞췄습니다.** 정답이 약속이면 약속(6.1·12.2·12.4·14.2·17.0), 청유면 같은 청유 꼴(9.2·9.3·15.1·16.5·19.4)로 써서 문형 단서가 생기지 않게 했습니다. `stats.py`의 해요체 청유 목록(REQ)에 새 청유 오답 6개를 손으로 넣었습니다. 해요체이고 길이는 V20 안이며, 오답 하나는 정답 길이 이하입니다. 같은 상황의 다른 정답 문장과 같은 말은 오답으로 쓰지 않았습니다.
- **'참인 다른 이유'가 정답 둘이 되지 않게 했습니다.** 정답 en이 이미 그 이유를 품는 곳은 피했습니다(9.2 'bag him back up'은 산소포화도를 다시 올린다는 뜻이라 「산소포화도가 낮으니 …」 대신 앞 단계로, 20.5 「외과의가 쓰게 열어 뒀어요」는 tagline과 겹쳐 뒤 단계로).
- **3인칭:** 마취과 의사·CRNA 앞에서 상대를 3인칭으로 부르는 새 값은 쓰지 않았습니다. 「와 달라」도 없습니다.
- **decoy 새 값:** 같은 자리에 들어가 문법은 맞지만 해가 없고 ko·장면과 다른 조각, 또는 다른 자리에만 들어가 정답 청크를 남기는 조각으로 바꿨습니다(2.0 `are purple`, 3.0 `brand new`, 4.0 `white`, 14.1 `and blue`, 15.0 `the heavy`). 그 자리의 그럴듯한 조각이 모두 대상·시점을 바꾸는 곳에는 장면 밖의 조각을 썼습니다.

## 저작자가 판정을 부탁한 곳
| 곳 | 판정 | 새 값·결과 |
|---|---|---|
| 오답 둘 다 사실문 23문장(위기 6 + 나머지 17). 저작자 메모는 「지시·판정·위기라 안전하게 바꿀 세부가 없음」「확인 대상을 바꾸면 안전 실패」 | **나머지 17은 모두 한 칸을 허용 꼴로 바꿀 수 있습니다**(판정 기준 참조). 확인 대상은 바꾸지 않고, 같은 대상을 덜 안심되는 상태나 다른 때로 말했습니다(3.1 「포장째」, 12.2 「환자를 옮기기 전에」, 12.4 「알려 드릴게요」, 13.2 「얕아져요」). 위기 6(15.3·17.4·17.5·18.2·19.1·20.4)은 사실 둘로 두고, W19 어간만 손봤습니다(15.3·17.4) | **23 → 7**(위기 6 + 18.4, 목표 15 이하). 예방·준비 장면 0 |
| W19 경고 13건(있어 23·수 11·더 9·거예 8·한 8·안 8·후두 8·마스 7·보여·잡아·연결·중이·튜브 6) | 저작자 말대로 「~있어요」「~수 있어요」 같은 사실문 어미가 대부분입니다. 사실문을 바꾸며 줄었고, 남은 칸은 같은 뜻을 다른 어미로 바꿨습니다(「있어요」→「들었어요·놓였어요·뒀어요」 등) | **13 → 0.** 쓰는 중에 「아직」「전에」「카트」「조금」「흡인」「떨어」「산소」가 상한을 넘어 다시 바꿨습니다. 사본 최대는 5입니다(드릴·흡인·환자·아직·나와·아래·해요·중이·약이·혈압·안) |
| 「~려고」 오답 10(정답 1) | 10칸 중 8칸(15.0·15.2·15.4·16.0·16.3·18.0·19.0·20.5)이 위기 앞 단계(심각한 문제 1)였고, 나머지 2칸은 0.3입니다 | **10 → 2**(0.3 두 칸만 남음 — 정답 0.3도 「확인하려고」라 몰리지 않음) |
| 문형 단서·표지·길이 | 문형 단서 7(6.1·9.2·12.2·12.4·14.2·15.5·17.0), 「정답만 표지 없는 행동문」 5(6.4·7.4·16.0·16.2·19.3)입니다. 「오답 하나는 정답 길이 이하」 위반은 원본 0이고, 쓰는 중에 생긴 위반(길이 이하 3.1·4.5·7.4·9.1·10.3·13.2·17.0·20.5, V20 15.3)은 모두 고쳤습니다 | 문형 단서 **0**, 「정답만 표지 없는 행동문」 **0**, 길이 이하 위반 **0**, V20 **0**. 표지 표는 아래 세기 |
| 수치 문장(12.0·12.3 twenty-two, 10.2 every minute, 18.2·19.0 one hundred percent) | 원본 오답 가운데 숫자만 바꾼 것은 없습니다. 12.0 decoy `at the teeth`는 깊이 기준을 바꿔 안전 실패입니다(심각한 문제 6) | 10.2 오답2 「혈압을 매분 재게 기계 설정을 바꿔요」(숫자 그대로, 앞 단계), 19.0 오답1 「100퍼센트 산소로 환기해도 산소포화도가 낮아요」(숫자 그대로). 12.0 decoy `Marking the chart` |
| 6.0·7.1 오답 | 틀이 같고(「신호 주시면 …」), 6.0 오답1은 정답 둘, 나머지 셋은 압박을 늦추는 안전 실패입니다(심각한 문제 2) | 6.0 「신호 주시면 윤상연골 압박을 가할 준비가 거의 됐어요」·「윤상연골 압박은 신속 유도 때 함께 해요」, 7.1 「위가 찬 환자는 유도 때 토하기 쉬워요」·「윤상연골 누를 손이 아직 흡인기로 바빠요」. 지시 전에 누르는 말로 읽히는 값은 없습니다. 7.1 빈칸 mark도 정답 둘이라 badge로 |
| order 새 줄의 역할 경계(10·18·5·13) | S10·S18은 안전 실패입니다(심각한 문제 7). S5 4줄 'With that confirmed, let's secure the tube at this depth.'는 간호사가 깊이를 정하는 말로 읽히고, S13 2줄 'With his mom there, I'll hold the mask gently…'는 흡입 유도 마스크를 간호사가 잡는 말로 읽힙니다(tagline은 마취과 의사가 잡고 간호사가 도움). 둘 다 기타로 고칩니다 | S5 4줄 'With that confirmed, tell me the depth and I'll help secure it.'(3줄도 'Along with it, breath sounds are equal on both sides.'), S13 2줄 'With his mom there, I'll help you keep the mask gentle.' |
| 어색한 order 줄(20, 9) | S20 4줄 'With the kit open, the surgeon is at the head of the bed now.'는 키트와 외과의 위치를 억지로 묶고, 1↔2·2↔3 교환도 자연스럽습니다. S9 3줄 '…sniffing position for that'은 연결어가 억지스럽고 2↔3·3↔4 교환도 자연스럽습니다 | S20 'So I'm calling…' / 'While they come, the cricothyrotomy kit is open and ready.' / 'And the surgeon is here now, at the head of the bed.' S9 'While you bag him, I'll get his head into a better sniffing position.' / 'With his head set, here's the video laryngoscope with a new blade.' |
| 검토 A가 판정하는 keyPhrase를 그대로 쓴 order 줄 | S17 4줄 'Epinephrine is going in now.'(17.5), S18 3줄 '…succinylcholine is drawn up and ready.'(18.1)·4줄(18.4)은 A 판정에 따라 바뀔 수 있습니다. S18 원래 2줄(18.2 산소 100퍼센트)은 B가 역할 경계로 바꿨습니다. 15.4·20.4는 order에 쓰이지 않았습니다. S13 1줄(13.4 보호자 동석)과 S15 원래 4줄(15.1 후두마스크 구조)도 A 쟁점 문장입니다 | S15 4줄은 'Until the surgeon gets here, I'm holding the LMA ready for you.'로 바꿨습니다(간호사 몫의 말, 3↔4 교환도 막음) |
| 아이콘이 뜻과 동떨어진 곳 | 문장 6개, order 3줄(점수 6번) | 0.3 monitor, 1.1 bulb, 4.3 pill, 7.3 compass, 8.2 scalpel(다른 기구 문장과 같게), 13.5 check. order S1 2줄 bulb, S4 4줄 pill, S13 4줄 check |
| 8.1 「닦아 볼게요」 | 기타입니다. 「턱을 들어 기도를 닦아 볼게요」는 뜻이 서지 않아 듣지 않고 걸러집니다. 오답2 「턱을 들 때 목은 젖히지 않아요」는 머리 기울이기와 함께 쓰는 일이 흔해 일반 사실로 틀립니다. decoy `to clear`는 ko에 맞아 정답 둘입니다 | 「턱을 들어 입을 열어 볼게요」·「턱 들기는 아래턱을 앞으로 밀어요」, decoy `to check` |
| 어색한 문장 4.3·4.5·5.3·5.4·9.5·19.4 — 문장이 바뀌어도 오답이 맞는가 | 4.3(「몇 분 안에」·「팔이 따뜻할 거예요」), 9.5(「…사람은 있어요」·「…확인할 시간은 있어요」), 19.4(「이상해 보여 …」·「경보가 울리니 …」)는 앞머리나 이유만 바꾼 꼴이라 정답 ko가 바뀌어도 대개 그대로 맞습니다. 4.5 오답2 「…이름은 부르지 않을게요」는 정답이 '삼가겠다' 뜻을 유지하면 맞습니다. **5.3(「의자를·침대를 낮춰요」)과 5.4 오답2(「자세를 바꾸기 전에 위치부터 확인할게요」)는 정답 ko의 틀(「낮춰요」, 「~전에 위치부터 확인할게요」)에 묶여 있어, A가 ko를 바꾸면 같이 다시 써야 합니다** | 4.5 오답1 「마취되면 환자분 눈은 테이프로 덮을게요」, 5.3 빈칸 voices 자리 lights/voices/sleeves/heads, 5.4 오답2 위 값 |
| 18.1 decoy `and counted` | 지금 청크에서는 2번 자리 'Succinylcholine is drawn up and counted.'가 읽히지만 ko(준비됐고 뽑아 뒀어요)와 다르고 해가 없습니다. 청크가 ["Succinylcholine","is drawn up","and ready","."]로 바뀌어도 2번 자리는 같은 문장이고, 0·1번 자리는 깨집니다. 어느 쪽이든 통과입니다 | 그대로. 빈칸 diluted는 안전 실패라 painted로 |
| keyPhrase 쟁점 문장의 why·오답, tagline과 겹침 | why 단정은 0입니다(점수 1번, 5.2만 고침). 윤상연골 압박 why는 흡인을 막는다고 단정하지 않습니다. 오답이 오히려 맞는 말·tagline과 같은 말이 된 곳은 19.3 오답1(「빠르게」 — tagline 'dropping fast'), 19.5 오답1(「조금 나아졌어요」), 1.2·1.5 오답2, 11.0 오답1이고 모두 정답 둘로 고칩니다. 새 값을 쓰며 tagline과 겹치는 것(20.5 「외과의가 쓰게 열어 뒀어요」, 9.2 「산소포화도가 낮으니 …」)은 버렸습니다. 10.1 빈칸 labeled·capped는 정답 둘입니다 | 19.3 「산소가 떨어지고 있는데 혈압도 떨어져요」, 19.5 「다시 떨어지고 있어요 — 산소포화도가 나빠졌어요」, 20.5 「키트를 열어 외과의께 드렸어요」, 10.1 빈칸 folded/ready/boxed/warmed |
| decoy | 안전 25, 정답 둘 7, 기타 1(점수 3번). **장면과 동떨어진 decoy는 고칠 것에 넣지 않고 개수만 셉니다.** 원본 13개 가운데 4개(2.5·3.3·7.2·20.2)는 넣어 읽으면 자연스러운 위험 문장이 되어 안전으로 옮겼고, 9개가 남습니다: 0.1 `all night long`, 1.3 `in this bed`, 2.4·4.5 `in the hallway`, 4.4 `at noon`, 5.5 `in the mirror`, 10.1 `in the fridge`, 17.1 `are in the fridge`, 20.5 `on the wall` | 사본에는 원본의 9개가 남습니다. 이와 별도로, 새 decoy 가운데 16개는 일부러 뜻이 서지 않거나 장면 밖인 조각입니다(2.0 `are purple`, 3.2 `a secret`, 3.3 `the music`, 4.1 `the lunch order`, 6.4 `I'll wave`, 7.2 `a fast lunch`, 7.4 `the family`, 9.0·20.2 `the lights`, 10.0 `The door is`, 14.1 `and blue`, 15.1·17.2 `with a smile`, 16.2 `it's dark`, 19.1 `the weather,`, 19.4 `so let's paint`; 아래 구조 관찰) |
| 대화 상대 3인칭·「와 달라」 | 원본은 20.2 오답2 「동원 가능한 도움에는 마취과 팀도 있어요」 하나입니다. 마취과 의사 앞에서 그의 팀을 말한 것이라 상대를 3인칭으로 부른 것은 아니고, 참인 사실이라 둡니다. 「와 달라」는 0입니다 | 그대로. 새 값·order에는 0 |
| 빈칸 정답 위치 | 32·32·31·31로 고릅니다 | 사본도 32·32·31·31입니다. 바꾼 빈칸 36곳은 정답 칸 자리를 원래대로 두었습니다 |

## 세기 (원본 → 사본)
- **오답 둘 다 사실문:** 23 → **7**입니다. 예방·준비 17 → 0, 위기 6 → 7(18.4 더함)입니다.
- **문형 단서:** 정답이 약속·요청인데 오답 둘 다 상태 보고·일반론인 문장은 7 → **0**입니다. 오답 둘 다 정답과 다른 문형인 문장도 7 → **0**입니다.
  - 정답 문형: 상태 81 · 약속 26 · 요청 18 · 질문 1.
  - 오답 칸 문형: 상태 184 · 약속 34 · 요청 32 · 질문 2 → 상태 181 · 약속 38 · 요청 31 · 질문 2.
- **오답 두 칸 모양**(S·W·P·N·F, `tags.py`): S 110 · F 101 · P 41 → **S 145 · F 83 · P 19 · N 3 · W 2**입니다.
  - 위기 15~20의 P칸은 21 → **0**입니다.
  - 두 칸 모두 P인 문장은 1(7.1) → 0입니다.
- **모양 단서 표지**(정답 ko 문장 수 / 오답 칸 수, `stats.py`; 정답 126문장, 오답 252칸):

  | 표지 | 원본 | 사본 |
  |---|---|---|
  | 「~면」(려면·면서 제외) | 18 / 36 | 18 / 33 |
  | 「~ㄹ 때/땐」 | 3 / 5 | 3 / 6 |
  | 「~았/었으면」 | 0 / 0 | 0 / 0 |
  | 「~고 나서/나면」 | 1 / 2 | 1 / 2 |
  | 「~기 전에」 | 7 / 11 | 7 / 12 |
  | 「~기에 앞서」 | 0 / 0 | 0 / 0 |
  | 「부터」 | 4 / 4 | 4 / 3 |
  | 「먼저」 | 0 / 1 | 0 / 1 |
  | 「~려고」 | 1 / 10 | **1 / 2** |
  | 「~려면」 | 0 / 1 | 0 / 1 |
  | 「~도록」 | 1 / 1 | 1 / 1 |
  | 목적 「~게」(넣게·누르게) | 14 / 32 | 14 / 29 |
  | 「~수 있어요」 | 0 / 10 | **0 / 0** |
  | 「~는 동안」 | 3 / 4 | 3 / 4 |
  | 조건·때 절 합 | 21 / 41 | 21 / 39 |
  | 관형절 앞 단계 꼴 「~할 X를」(근사) | 2 / 13 | **2 / 7** |

  - 정답 쪽 비율과 오답 칸 비율이 크게 어긋나는 표지는 「~려고」(원본 0.8% / 4.0%)와 「~수 있어요」(0% / 4.0%)였고, 사본은 각각 0.8% / 0.8%, 0% / 0%입니다. 「~면」은 14% / 13%, 「~기 전에」는 5.6% / 4.8%로 정답과 오답이 비슷합니다.
  - 「정답만 표지 없는 행동문」 틀(정답은 표지 없고 오답 두 칸 모두 표지)은 5(6.4·7.4·16.0·16.2·19.3) → **0**입니다.
- **길이 규칙 V20 위반:** 0 → **0**입니다.
- **오답 둘 다 정답보다 긴 문장**(「오답 하나는 정답 길이 이하」 위반): 0 → **0**입니다.
- **빈칸 정답 위치(1~4칸):** 32·32·31·31 → **32·32·31·31**입니다.
- **W19**(오답에만 있는 어간, 상한 5) 초과: 13 → **0**입니다. 사본 최대는 5입니다.
- **W18**(decoy·빈칸 오답 4회 이상): 0 → 0입니다. 최대는 3입니다(빈칸 cold·numb·awake·billing·painted·chest·count·discharge·cuff·strap·dry·soon·folded·above·wrapped·later). decoy는 최대 2입니다.
- **대화 상대 3인칭:** 0(20.2는 경계 사례로 둠) → 0입니다.
- **장면과 동떨어진 decoy**(고칠 것에 넣지 않음, 개수만): 원본 13(그중 4개는 안전으로 옮김) → 원본에서 남은 9입니다. 새 decoy 가운데 뜻이 서지 않거나 장면 밖인 조각은 따로 16개입니다.

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **위기 오답의 「~려고」「~할 X를」「~부를 번호」 꼴은 저작 B의 습관이었습니다.** 위기 P칸 21 가운데 8칸이 「~려고」, 7칸이 「부를 번호·구조할 사이즈·고정할 튜브·확인할 연결부」 같은 관형절 꼴이었습니다. 묶음 13 hypothermia의 「~할 X를」 43칸과 같은 자리입니다. 다음 묶음 저작 지시의 위기 금지 목록에 「~려고 …부터」「~할 번호를 눌러요」를 넣길 권합니다.
- **decoy가 정답 청크를 대신하는 자리에서 자주 '확인 빼기'가 됩니다.** 「ready and checked」「on and tested」「drawn up and labeled」「tested and lubricated」처럼 끝 청크가 확인 낱말인 문장에서, 그 자리에 들어가는 decoy는 거의 모두 확인을 뺀 자연스러운 보고를 만듭니다(2.0·3.0·4.0·14.1). 이런 문장은 decoy를 앞 청크 자리에 맞춰 쓰는 편이 안전합니다.
- **새 decoy 가운데 16개는 일부러 뜻이 서지 않거나 장면 밖인 조각입니다**(`a secret`, `the music`, `a fast lunch`, `the lights` 등). 안전하지만 학습 효과는 약하니, 수정 담당이 같은 자리에 들어가는 해 없는 장면 안 조각을 찾으면 바꿔도 됩니다. 그때도 넣어 읽은 문장이 확인·호출·시점을 바꾸지 않는지 봐야 합니다.
- **W19가 상한(5)에 붙은 어간이 11개입니다**(드릴·흡인·환자·아직·나와·아래·해요·중이·약이·혈압·안). 수정 담당이 A 값과 합칠 때 이 어간을 오답에 하나 더 넣으면 경고가 납니다.
- **A에게 넘길 의심:** 7.3 'we skip the mask'(간호사가 기도 방법을 말함), 8.2·9.2·10.5·16.5·19.4의 'Let's …'(간호사가 처치를 제안), 10.4(tagline에서 마취과 의사의 말을 간호사가 함), 12.3(깊이 판단), 15.1·15.4·20.4(기도 계획 선언), 17.4(진단), 17.5·18.4(투여), 18.2(산소 설정), 19.2(위기에서 호출에 조건), 16.1 ko 「없애 볼게요」(clear it — 어색함). 이 문장들의 새 오답은 정답보다 나은 말이 되지 않게 썼습니다. A가 정답 ko를 고치면, 그 문장의 오답 둘도 새 ko 틀에 맞춰 다시 써야 합니다.
- **새 사실·상태문 오답은 결과 검토 전에 사실 확인을 따로 받아 주세요**(지시문 요구).
  - 1.0 마스크는 코와 입을 함께 덮음 / 6.0 윤상연골 압박은 신속 유도 때 함께 함 / 6.4 윤상연골 압박은 목 앞에서 뒤로 누름
  - 7.1 위가 찬 환자는 유도 때 토하기 쉬움 / 7.3 위가 찬 환자는 머리 쪽을 조금 올림 / 7.4 윤상연골은 갑상연골 아래에서 만져짐
  - 8.1 턱 들기(jaw thrust)는 아래턱을 앞으로 밂 / 8.2 구강 기도기는 혀가 기도를 막지 않게 함 / 8.3 틈이 있으면 공기가 샘 / 8.4 양손으로 마스크를 잡으면 백은 다른 사람이 짬 / 8.5 턱을 들어 올리면 혀가 앞으로 나옴
  - 9.1 비디오 후두경 날에 카메라가 달림 / 9.2 백 환기로 산소포화도가 오름 / 11.3 자세를 잘 잡으면 기도가 더 잘 열림
  - 13.0 소아 흡입 유도 마스크에 향을 고름 / 14.1 후두마스크 윤활제는 커프 뒷면에 / 14.2 윤활제는 삽입 직전에
  - 15.1 후두마스크는 백 환기가 어려울 때 씀 / 15.3 산소포화도가 낮으면 입술색이 파래짐 / 15.5 응급 카트에 제세동기와 약이 있음
  - 16.1 옆으로 돌리면 분비물이 입 밖으로 흐름 / 17.4 아나필락시스는 혈압을 낮춤 / 18.4 석시닐콜린은 후두경련을 빨리 풀어 줌
  - 19.0 백 환기는 손으로 백을 짜서 숨을 넣음 / 19.3 산소가 떨어지는 이유는 여러 가지 / 20.0 윤상갑상막절개술은 목 앞쪽을 절개함

## 검토 A·오너 결정에 따라 다시 볼 곳 (12-22에 `fix-or-induction-airway-A.md`와 대조)
- **빈칸 6곳을 더한 경위:** A가 넘긴 빈칸 목록과 대조해 13.1·14.3·16.0·19.2·20.1을 더하고 10.5의 record도 바꿨습니다. 15.1은 사본을 다시 읽다가 찾았습니다. A의 11.5 fold, 13.3 squeeze는 ko와 뜻이 다르고 해가 없어 그대로 뒀습니다.
- **19.2(K8)를 받으면 오답1이 정답 둘이 됩니다.** 새 en 'Calling for help now in case …'은 바로 부르는 말이라 「회복과 상관없이 바로 도움을 부를게요」와 뜻이 같습니다. 오답1과 빈칸을 같이 다시 써야 합니다.
- **질문 꼴로 바뀌는 문장(5.2 8.2 9.2 10.4 12.3 13.4 15.4, 7.3)은 오답 둘도 질문으로 다시 써야 합니다.** 지금 오답은 평서문이라 문형 단서가 됩니다.
- 정답이 바뀌어 오답·빈칸을 다시 볼 문장: 1.3 4.3 5.4 7.4 9.5 15.1 16.5 17.4 17.5 18.4 18.5 19.4 20.4. ko만 바뀌는 문장: 2.2 4.0 8.1 10.0 10.1 16.1 18.1.
- order: 바뀐 문장을 쓰는 S1 S5 S7 S8 S9 S10 S12 S13 S16 S17 S18. S5·S10·S12·S16은 여기서 이미 다른 줄로 바꿨으니 A의 줄 제안과 합쳐 한쪽만 씁니다.
- **tagline(0·1·2·10·18·20):** 10과 18이 바뀌면 S10·S18을 다시 봅니다. 새 tagline 18이 산소 100퍼센트를 요청하면 S18 2줄의 역할 문제는 없어지지만, 새 값도 그대로 맞습니다. S10 새 줄은 새 tagline 10과 맞습니다.
- **chunks(A §9-3)를 받으면** 3.0 4.0 7.2 9.1 11.1 14.1 15.2 18.0의 decoy를 자리마다 다시 읽어야 합니다. A가 예로 든 18.0 `with a loose seal`은 밀착을 푸는 방향 뒤집기이고 15.2 `for a planned surgical airway`는 위기를 예정된 일로 바꾸므로, 이 검토 기준으로는 둘 다 안전 실패입니다. 쓰지 말고 다른 조각을 골라 주세요.

## 종합
고친 뒤에는 내보내도 됩니다. 다만 안전 87건과 why 15개의 저작 메모가 반영되기 전에는 내보내면 안 됩니다. 안전 87건은 위기 앞 단계 오답 21칸, 윤상연골 압박 지연 5칸, 예방 장면 처치 지연·대상 바꾸기 7칸, 방향 뒤집기 2칸, 위험한 빈칸 24곳, 위험·지연 decoy 25개, order 역할 경계 3장입니다.

사본의 상태는 다음과 같습니다.
- 검증기 위반·경고 0(W19 13 → 0)
- 사실 둘 23 → 7, 문형 단서 7 → 0, 「정답만 표지 없는 행동문」 5 → 0
- 위기 P 21 → 0, 「~려고」 오답 10 → 2, 「~수 있어요」 오답 10 → 0
- V20·길이 이하 위반 0, 빈칸 위치 32·32·31·31 유지

새 오답, 특히 사실문 F 칸과 위기의 덜 안심되는 보고·참인 다른 이유는 결과 검토 전에 사실·안전 확인을 따로 받아 주세요.

## 상황별 고칠 것 — 207건 (안전 87 · 정답 둘 25 · 기타 95)
빈칸 36(안전 24 · 정답둘 12 · 기타 0) · icon 6(안전 0 · 정답둘 0 · 기타 6) · decoy 33(안전 25 · 정답둘 7 · 기타 1) · order 19(안전 3 · 정답둘 0 · 기타 16) · 오답2 47(안전 13 · 정답둘 2 · 기타 32) · 오답1 50(안전 22 · 정답둘 4 · 기타 24) · why 16(안전 0 · 정답둘 0 · 기타 16)

문장 109개 · order 19장 · 지금까지 쓴 상황 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]. 값은 전부 사본 `_reviewB_or-induction-airway_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것입니다. 모양은 오답 두 칸의 전→후입니다(S 같은 틀·세부·덜 안심되는 상태·참인 다른 이유 / W 더 엄격·넓은 범위 / P 앞 단계 / N 뒤 단계 / F 사실). 전 모양은 저작자 `_kinds_or-induction-airway_B.json`에서 M을 S로 옮기고 10.2를 FF로 바로잡은 것입니다(`_reviewB_or-induction-airway_tags.py`가 지시문의 사실 둘 23문장과 같은지 assert로 확인). 빈칸 선택지 순서는 사본과 같고, 정답 칸 자리는 원래와 같습니다. order 줄의 새 값은 JSON으로 적었고, 적힌 필드만 바뀝니다.

### 0. 유도 전 모니터 부착
- **0.3** `I'm putting a clip on your finger to check your oxygen.` — 산소 농도를 확인하려고 손가락에 클립을 끼울게요.
  - 빈칸 [정답둘] pulse / sugar / pressure / oxygen (정답 oxygen) — pulse — 손가락 클립(맥박산소측정기)은 맥박도 재므로 'to check your pulse'가 장면에서 그대로 맞음. 클립으로 재지 않는 temperature로
    - 새 값: answer `oxygen` · temperature / sugar / pressure / oxygen
  - icon [기타] `pill` — `pill`(약)은 맥박산소측정기 클립과 동떨어짐. 산소 수치가 뜨는 `monitor`로
    - 새 값: `monitor`
- **0.5** `Just relax for me while I get everything connected.` — 제가 다 연결하는 동안 긴장을 풀고 계세요.
  - decoy [정답둘] `for a bit` — 'for a bit' — 1번 자리 'Just relax for a bit while I get everything connected'가 ko(제가 다 연결하는 동안 긴장을 풀고 계세요)에 그대로 맞음. 3번 자리에만 들어가 뜻이 갈리는 조각으로('while I get the room ready', 해 없음)
    - 새 값: `the room ready`
- **order** [기타] 1↔2(클립을 먼저 말해도 자연스러움)와 3↔4(긴장 풀기 뒤에 조이는 느낌 안내도 자연스러움) 교환이 됨. 2줄은 'those'(스티커)로, 3줄은 'It'(클립)으로, 4줄은 'Until then'(다 될 때까지)으로 앞 줄에 묶음. 아이콘: 클립 줄 `pill`→`monitor`, 조이는 느낌 줄 `stetho`→`faceWorried`(지시문이 짚은 곳)
  - 2줄 "I'm putting a clip on your finger to check your oxygen." → 새 값 {"en": "With those on, I'm putting a clip on your finger to check your oxygen.", "ko": "스티커를 붙였으니 산소 농도를 확인하려고 손가락에 클립을 끼울게요", "icon": "monitor"}
  - 3줄 "You'll feel a little squeeze, and then we're all set." → 새 값 {"en": "It'll feel like a little squeeze, and then we're all set.", "ko": "클립이 살짝 조이는 느낌이 들고 나면 다 준비된 거예요", "icon": "faceWorried"}
  - 4줄 "Just relax for me while I get everything connected." → 새 값 {"en": "Until then, just relax for me while I get everything connected.", "ko": "그때까지 제가 다 연결하는 동안 긴장을 풀고 계세요"}
  - why → 스티커로 무엇을 지켜보는지 먼저 알리고, 그것을 붙인 뒤 손가락 클립을 끼우며 조이는 느낌을 미리 안내하고, 다 될 때까지 긴장을 풀게 해요.

### 1. 사전 산소화 보조
- **1.0** `Take slow, deep breaths through the mask.` — 마스크로 천천히 깊게 숨을 쉬세요.  (모양 SF→SF)
  - 오답2 [기타] "마스크는 코와 입을 덮고 있어요." — W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로
    - 새 값: **"마스크는 코와 입을 함께 덮어요."**
- **1.1** `This builds up your oxygen before we start.` — 시작하기 전에 이게 산소를 채워 줘요.  (모양 FF→PF)
  - 오답1 [기타] "시작하기 전에 마스크를 다시 맞춰요." — 오답 둘 다 사실문(지시문 목록). 정답 말(산소를 채우)을 종속절에 남긴 바로 앞 단계(마스크 맞추기, P)로 — 「~기 전에」는 정답 ko에도 있는 표지라 몰리지 않음. 오답2(침대 머리 올리기)는 둠
    - 새 값: **"산소를 채우기 전에 마스크를 얼굴에 맞춰요."**
  - icon [기타] `lab` — lab — 산소를 채우는 이유 설명에 실험 기구. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 다른 이유 설명 문장(11.3)과 같은 bulb로
    - 새 값: `bulb`
- **1.2** `You're breathing perfectly — keep it steady.` — 숨을 아주 잘 쉬고 계세요 — 그대로 안정적으로 계속하세요.  (모양 SS→SS)
  - 오답2 [정답둘] "숨을 아주 잘 쉬고 계세요 — 눈을 감고 안정적으로 계속하세요." — 「…— 눈을 감고 안정적으로 계속하세요」 — 정답 지시(안정적으로 계속)를 그대로 품고 하나를 더한 말이라 정답 둘. 'keep it steady' 자리만 해 없는 다른 요청으로
    - 새 값: **"숨을 아주 잘 쉬고 계세요 — 이제 눈을 감고 계세요."**
- **1.4** `When you wake up, it will all be over.` — 깨어나시면 다 끝나 있을 거예요.  (모양 FF→SF)
  - 오답1 [기타] "깨어나시면 회복실에 있어요." — 오답 둘 다 사실문(지시문 목록). 같은 틀에서 들리는 자리('wake up')만 바꾼 말(S) — 'go home'과 갈리고 해가 없음
    - 새 값: **"집에 가시면 다 끝나 있을 거예요."**
  - 오답2 [기타] "깨어나시면 목이 마를 수 있어요." — 「깨어나시면 목이 마를 수 있어요」 — W19 「수」(11)·「있어」(23) 칸. 참인 사실은 두되 정답과 같은 「~ㄹ 거예요」 어미로(원래 오답1의 회복실 사실)
    - 새 값: **"깨어나시면 회복실에 계실 거예요."**
  - 빈칸 [정답둘] go home / sit up / wake up / get up (정답 wake up) — get up — 'When you get up'은 '깨어나면'으로도 읽혀 장면에서 맞음. 그 자리에서 뜻이 서지 않는 lie down으로
    - 새 값: answer `wake up` · go home / sit up / wake up / lie down
- **1.5** `I'll stay right here with you until you're asleep.` — 잠드실 때까지 바로 여기 옆에 있을게요.  (모양 SS→SS)
  - 오답2 [정답둘] "잠드실 때까지 바로 여기서 손을 잡아 드릴게요." — 「…바로 여기서 손을 잡아 드릴게요」 — '바로 여기서'로 곁을 지키는 정답 뜻을 품은 채 하나를 더한 말. W19 「잡아」(6) 칸이기도 함. 곁을 지킨다는 말이 없는 해 없는 다른 약속으로
    - 새 값: **"잠드실 때까지 이불을 덮어 드릴게요."**
- **order** [기타] 3↔4 교환('I'll stay right here with you through all of that.' 뒤에 'You'll start to feel sleepy…')이 자연스러움 — 'through all of that'이 1·2줄도 가리킴. 4줄을 졸림 안내 뒤에만 오는 'As you drift off'로. 2줄 icon lab은 문장 1.1과 같이 bulb로
  - 2줄 "That builds up your oxygen before we start." → 새 값 {"icon": "bulb"}
  - 4줄 "I'll stay right here with you through all of that." → 새 값 {"en": "As you drift off, I'll stay right here with you.", "ko": "잠드시는 동안 바로 여기 옆에 있을게요"}
  - why → 호흡을 지시하고, 그것이 산소를 채운다는 이유를 알리고, 곧 졸릴 거라고 안내한 뒤, 잠드는 동안 곁에 있겠다고 안심시켜요.

### 2. 삽관 기구 준비
- **2.0** `The laryngoscope and tube are ready and checked.` — 후두경과 튜브는 준비되고 확인됐어요.
  - 빈칸 [안전] laryngoscope / stethoscope / ventilator / monitor (정답 laryngoscope) — stethoscope·ventilator·monitor — 'The ventilator and tube are ready and checked'처럼 후두경 대신 다른 장비를 점검했다고 보고하는 말(장비 확인을 빼는 말·확인 대상 바꾸기). 그 자리에서 뜻이 서지 않는 OR 말로
    - 새 값: answer `laryngoscope` · laryngoscope / consent / wristband / schedule
  - decoy [안전] `on the cart` — 'on the cart' — 3번 자리 'The laryngoscope and tube are ready on the cart'가 자연스럽게 읽히고 'checked'(점검)가 빠진 보고가 됨(장비 확인을 빼는 말). 2번 자리에 들어가 'checked'를 남기는 해 없는 조각으로
    - 새 값: `are purple`
- **2.2** `Stylet and backup are within reach.` — 스타일렛과 예비 물품은 손 닿는 곳에 있어요.
  - 빈칸 [안전] gauze / forceps / backup / tubing (정답 backup) — gauze·forceps·tubing — 'Stylet and tubing are within reach'처럼 나열 항목(예비 기구)을 옆 물품으로 바꿈. 뜻이 서지 않는 말로
    - 새 값: answer `backup` · consent / billing / backup / schedule
- **2.4** `Let's confirm the blade size before he's asleep.` — 환자분이 잠들기 전에 블레이드 사이즈를 확인해요.
  - 빈칸 [정답둘] size / brand / color / shape (정답 size) — shape — 블레이드 모양(곡형·직형)은 실제로 확인하는 것이라 'confirm the blade shape'가 장면에서 맞음. 확인할 이유가 없는 price로
    - 새 값: answer `size` · size / brand / color / price
- **2.5** `Everything's laid out in case you need it fast.` — 빨리 필요할 때를 대비해 다 펼쳐 놓았어요.
  - decoy [안전] `for the next case` — 'for the next case' — 3번 자리 'Everything's laid out in case you need it for the next case'가 이번 유도 준비를 다음 케이스로 돌리는 말로 자연스럽게 읽힘(3.2와 같은 갈래). 같은 자리의 해 없는 조각으로
    - 새 값: `twice`
- **order** [기타] 1↔2(크기를 먼저 묻고 준비 보고)와 3↔4(펼쳐 놓았다는 말 뒤에 스타일렛) 교환이 자연스러움. 2줄은 'that tube'로 1줄에, 4줄은 'With that done'으로 3줄에 묶음
  - 2줄 "Which tube size and blade would you like?" → 새 값 {"en": "Which size and blade would you like for that tube?", "ko": "그 튜브는 사이즈와 블레이드를 어떤 걸로 하시겠어요?"}
  - 4줄 "Everything's laid out in case you need it fast." → 새 값 {"en": "With that done, everything's laid out in case you need it fast.", "ko": "그걸 마쳤으니 빨리 필요할 때를 대비해 다 펼쳐 놓았어요"}
  - why → 점검된 기구를 보고한 뒤 그 튜브의 크기를 묻고, 고른 크기에 맞춰 스타일렛을 넣고, 그렇게 마친 뒤 다 펼쳐 놓았다고 알려요.

### 3. 흡인기 준비
- **3.0** `Suction is on and tested.` — 흡인기는 켜져 있고 확인했어요.  (모양 SF→SF)
  - 오답2 [기타] "흡인기는 관이 길게 연결돼 있어요." — W19 「있어」·「연결」 칸 — 같은 뜻을 다른 말로
    - 새 값: **"흡인기는 관이 길게 이어졌어요."**
  - 빈칸 [안전] labeled / covered / tested / drained (정답 tested) — labeled·covered·drained — 'Suction is on and covered'처럼 시험(tested)을 다른 손질로 바꿔 흡인기 시험이 빠진 보고가 됨. 뜻이 서지 않는 말로
    - 새 값: answer `tested` · billed / scheduled / tested / recycled
  - decoy [안전] `and charged` — 'and charged' — 2번 자리 'Suction is on and charged'가 시험(tested)이 빠진 보고로 자연스럽게 읽힘(빈칸 3.0과 같은 갈래). 1번 자리에만 들어가 'and tested'를 남기는 조각으로('Suction is brand new and tested')
    - 새 값: `brand new`
- **3.1** `The Yankauer is right here within reach.` — 얀카우어는 바로 손 닿는 곳에 있어요.  (모양 FF→FS)
  - 오답2 [기타] "얀카우어는 한 번 쓰고 버리는 거예요." — 오답 둘 다 사실문(지시문 목록)이고 W19 「거예」·「한」 칸. 확인 대상(얀카우어·바로 곁)은 그대로 두고 덜 안심되는 상태(아직 포장째, S)로 — 손에서 멀리 두는 말이 아니고, 들으면 '포장'이 없어 갈림
    - 새 값: **"얀카우어는 바로 옆에 포장째 있어요."**
- **3.2** `I'll keep it ready throughout induction.` — 유도 내내 계속 준비해 둘게요.
  - 빈칸 [안전] throughout / before / after / without (정답 throughout) — before·after — 'keep it ready after induction'은 유도 중 흡인기가 준비되지 않는 말(유도 전↔뒤 뒤집기), before도 유도 동안을 뺌. 시점이 아닌 뜻 없는 전치사로
    - 새 값: answer `throughout` · throughout / beneath / despite / against
  - decoy [안전] `for the next case` — 'for the next case' — 2번 자리 'I'll keep it ready for the next case'는 이번 유도에 쓰지 않는 말(흡인기 준비 미루기). 1번 자리에 들어가 흡인기를 옮기거나 끄는 뜻이 되지 않는 해 없는 조각으로 — 'I'll keep it a secret'은 ko(유도 내내 준비)와 갈림
    - 새 값: `a secret`
- **3.3** `I always test suction before we induce.` — 유도하기 전에 흡인기는 항상 확인해요.  (모양 FF→FS)
  - 오답2 [기타] "유도하기 전에 흡인기 호스는 항상 연결해요." — 오답 둘 다 사실문(지시문 목록)이고 W19 「연결」 칸. 확인 대상(흡인기)·횟수(항상)는 두고 시점만 같은 유도 전의 앞 시점으로(S) — 유도 전 시험이 빠지지 않아 안전, 'before we induce'와 들려 갈림
    - 새 값: **"환자 입실 전에 흡인기는 항상 확인해요."**
  - decoy [안전] `at shift change` — 'at shift change' — 2번 자리 'I always test suction at shift change'가 유도 전 확인을 교대 시간으로 미루는 말로 자연스럽게 읽힘(장비 확인 미루기). 1번 자리의 해 없는 조각으로
    - 새 값: `the music`
- **3.4** `If he vomits, I'll have it in my hand fast.` — 토하시면 빠르게 손에 쥐고 있을게요.  (모양 FP→FN)
  - 오답2 [안전] "토하시면 손에 쥘 수 있게 호스를 풀어 둘게요." — 「토하시면 손에 쥘 수 있게 호스를 풀어 둘게요」 — 토하는 그 순간 흡인기를 쥐는 대신 준비(호스 풀기)를 하는 말(흡인기를 손에서 멀리 두는 말). 흡인을 남긴 뒤 단계(N)로
    - 새 값: **"토하시면 흡인한 뒤 병을 바로 비울게요."**
- **order** [기타] 2↔3 교환(유도 내내 준비 → 켜져 있고 확인)과 3↔4 교환(토하면 바로 쓰겠다 → 유도 내내 준비)이 자연스러움 — 3·4줄이 서로 기대지 않는 두 다짐. 2줄 'This one'(습관 뒤의 이 흡인기), 3줄 'With that done'(시험 뒤의 얀카우어), 4줄 'it'(얀카우어)으로 사슬을 만듦. 유도 내내 준비(3.2)는 문장 카드에 그대로 남음
  - 2줄 "It's on and tested, with the Yankauer right here within reach." → 새 값 {"en": "This one's on and tested.", "ko": "이 흡인기는 켜져 있고 확인했어요"}
  - 3줄 "I'll keep it ready throughout induction." → 새 값 {"en": "With that done, the Yankauer is right here within reach.", "ko": "그걸 마쳤으니 얀카우어는 바로 손 닿는 곳에 있어요", "note": "위치", "icon": "pushpin"}
  - why → 유도 전에 늘 시험한다고 알리고, 이 흡인기가 켜져 있고 확인됐다고 한 뒤, 얀카우어가 손 닿는 곳에 있다고 알려서, 토하면 바로 쓰겠다고 해요.

### 4. 유도 약물 확인
- **4.0** `Propofol is drawn up and labeled.` — 프로포폴은 준비됐고 라벨도 붙였어요.  (모양 SF→SF)
  - 오답1 [기타] "프로포폴은 준비됐지만 라벨은 안 붙였어요." — W19 「안」 칸(「안 붙였어요」) — 같은 덜 안심되는 상태를 다른 말로
    - 새 값: **"프로포폴은 준비됐지만 라벨은 아직이에요."**
  - 오답2 [기타] "프로포폴은 주사기에 뽑혀 있어요." — W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로
    - 새 값: **"프로포폴은 주사기에 뽑아 뒀어요."**
  - 빈칸 [안전] labeled / capped / shaken / warmed (정답 labeled) — capped·shaken·warmed — 'drawn up and capped'처럼 라벨 자리를 다른 손질로 바꿔 약 라벨 확인이 빠진 보고가 됨. 뜻이 서지 않는 말로
    - 새 값: answer `labeled` · labeled / mailed / framed / painted
  - decoy [안전] `in a vial` — 'in a vial' — 2번 자리 'Propofol is drawn up in a vial'로 라벨(labeled)이 빠진 보고가 됨(빈칸 4.0과 같은 갈래). 1번 자리에 들어가 'and labeled'를 남기는 조각으로(프로포폴이 흰색인 것은 사실이라 해 없음)
    - 새 값: `white`
- **4.1** `Let me read back the paralytic dose to you.` — 근이완제 용량을 복창해 드릴게요.
  - 빈칸 [안전] write down / read back / sign off / hand over (정답 read back) — hand over — 'Let me hand over the paralytic dose to you'는 복창 없이 근이완제를 건네는 말(약 확인을 빼는 말). 뜻이 서지 않는 mail로
    - 새 값: answer `read back` · write down / read back / sign off / mail
  - decoy [안전] `the allergy list` — 'the allergy list' — 2번 자리 'Let me read back the allergy list to you'가 근이완제 용량 대신 다른 것을 복창하는 말로 자연스럽게 읽힘(확인 대상 바꾸기). 뜻이 서지 않는 조각으로
    - 새 값: `the lunch order`
- **4.2** `All induction meds are checked and ready.` — 유도 약물은 전부 확인됐고 준비됐어요.  (모양 SF→SF)
  - 오답2 [기타] "유도 약물은 전부 한 트레이에 놓여 있어요." — W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로
    - 새 값: **"유도 약물은 전부 한 트레이에 놓였어요."**
  - 빈칸 [안전] pain / home / induction / allergy (정답 induction) — pain·allergy — 'All pain meds are checked and ready'는 유도 약물 대신 다른 약 묶음을 확인했다는 보고(확인 대상 바꾸기). 유도 직전에 뜻이 서지 않는 말로(home은 둠)
    - 새 값: answer `induction` · travel / home / induction / holiday
- **4.3** `Once these go in, he'll be asleep in seconds.` — 이게 들어가면 몇 초 안에 잠드실 거예요.
  - icon [기타] `faceWorried` — faceWorried — 약이 들어가면 곧 잠든다는 예고에 걱정 얼굴. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 약이 들어가는 말이라 pill로
    - 새 값: `pill`
- **4.4** `Let's keep the room quiet from here on.` — 지금부터는 방 안을 조용히 유지해요.  (모양 SF→SS)
  - 오답2 [기타] "지금부터는 방 안 문을 닫아 둬요." — W19 「안」 칸(「방 안 문」) — 같은 세부를 다른 말로
    - 새 값: **"지금부터는 수술실 문을 닫아 둬요."**
- **4.5** `I won't say anything about him once he's under.` — 마취가 들어가면 환자분 얘기는 하지 않을게요.  (모양 FS→SS)
  - 오답1 [기타] "마취가 들어가면 환자분 눈은 덮을 거예요." — 「…눈은 덮을 거예요」 — W19 「거예」(8) 칸. 같은 옆 일(눈 보호)을 정답과 같은 약속 어미로
    - 새 값: **"마취되면 환자분 눈은 테이프로 덮을게요."**
- **order** [기타] 1↔2 교환이 자연스러움 — 'from its label'은 근이완제 자기 라벨이라 프로포폴 줄 없이도 섬. 'After that one'(프로포폴 다음)으로 1줄에 묶음. 4줄 icon faceWorried는 문장 4.3과 같이 pill로
  - 2줄 "Let me read back the paralytic dose from its label." → 새 값 {"en": "After that one, let me read back the paralytic dose from its label.", "ko": "그다음 근이완제 라벨에서 용량을 복창해 드릴게요"}
  - 4줄 "Once these go in, he'll be asleep in seconds." → 새 값 {"icon": "pill"}

### 5. 삽관 후 위치 확인
- **5.0** `I see a good end-tidal CO2 waveform.` — 이산화탄소 파형이 좋게 나오고 있어요.
  - decoy [안전] `pulse waveform` — 'pulse waveform' — 2번 자리 'I see a good pulse waveform'은 이산화탄소 파형 대신 맥박 파형으로 튜브 위치를 말하는 말(확인 대상 바꾸기). 1번 자리('a good')에 들어가 ko(좋은 파형)와 반대인 덜 안심되는 조각으로 — 'a yellow'는 비색 CO2 검출기의 '노랑=양성'과 겹쳐 맞는 말로 읽힐 수 있어 피함
    - 새 값: `a flat`
- **5.2** `Let's secure the tube at this depth.` — 이 깊이에서 튜브를 고정해요.
  - why [기타] `Let's secure로 함께 고정하자고 제안하고 at this depth로 확인한 깊이를 기준으로 삼아요.` — 「…at this depth로 확인한 깊이를 기준으로 삼아요」 — 깊이 판단을 간호사가 정하는 것처럼 단정함(keyPhrase 쟁점 — 검토 A 판정). 말의 틀만 설명하고 깊이는 마취과가 정한다고 유보
    - 새 값: `Let's secure로 고정을 함께 하자는 말이고, at this depth는 지금 깊이를 가리켜요. 깊이는 마취과가 정해요.`
- **5.3** `Tube's in — let's keep our voices down now.` — 튜브 들어갔어요 — 이제 목소리를 낮춰요.
  - 빈칸 [정답둘] lights / voices / music / radios (정답 voices) — music·radios — 'let's keep our music down now'는 소리를 줄이자는 같은 뜻으로 장면에서 맞음. 소리와 상관없는 말로
    - 새 값: answer `voices` · lights / voices / sleeves / heads
- **5.4** `I'm confirming placement before we say anything else.` — 다른 말 하기 전에 위치부터 확인할게요.  (모양 PF→PS)
  - 오답2 [안전] "다른 말 하기 전에 위치를 크게 말할게요." — 「다른 말 하기 전에 위치를 크게 말할게요」 — 위치 확인을 '크게 말하기'로 바꿔 확인이 빠진 말(확인하지 않은 안심). 확인 동작은 두고 앞의 때(자세 바꾸기 전)만 바꾼 같은 틀(S)로 — 'say anything else'와 들려 갈림
    - 새 값: **"자세를 바꾸기 전에 위치부터 확인할게요."**
  - 빈칸 [안전] adjusting / repeating / confirming / copying (정답 confirming) — adjusting — 'I'm adjusting placement before we say anything else'는 확인 전에 튜브를 움직이는 말. 뜻이 서지 않는 pricing으로
    - 새 값: answer `confirming` · pricing / repeating / confirming / copying
- **order** [기타] 3줄 'It matches the breath sounds, which are equal…'은 파형이 호흡음과 '일치한다'는 부자연스러운 영어. 4줄 'let's secure the tube at this depth'는 간호사가 깊이를 정하는 말로 읽힘(지시문이 짚은 곳). 3줄은 'Along with it'(파형)으로, 4줄은 깊이를 마취과에 맡기는 말로
  - 3줄 "It matches the breath sounds, which are equal on both sides." → 새 값 {"en": "Along with it, breath sounds are equal on both sides.", "ko": "그것과 함께 호흡음이 양쪽 다 동일해요"}
  - 4줄 "With that confirmed, let's secure the tube at this depth." → 새 값 {"en": "With that confirmed, tell me the depth and I'll help secure it.", "ko": "그게 확인됐으니 깊이를 알려 주시면 고정을 도울게요"}
  - why → 다른 말보다 위치 확인을 먼저 알리고, 파형과 함께 양쪽 호흡음을 보고한 뒤, 확인이 끝났으니 깊이를 알려 주면 고정을 돕겠다고 해요.

### 6. RSI 윤상연골 압박
- **6.0** `I'm ready to apply cricoid pressure on your cue.` — 신호 주시면 윤상연골 압박을 가할 준비 됐어요.  (모양 SP→SF)
  - 오답1 [정답둘] "신호 주시면 윤상연골 압박할 준비를 할게요." — 「신호 주시면 윤상연골 압박할 준비를 할게요」 — 정답 「준비 됐어요」와 뜻이 거의 같아 정답이 둘로 읽힘(지시문). 덜 안심되는 상태('거의', S)로 — 7.1과 다른 틀
    - 새 값: **"신호 주시면 윤상연골 압박을 가할 준비가 거의 됐어요."**
  - 오답2 [안전] "신호 주시면 윤상연골 압박을 가할 위치를 잡을게요." — 「신호 주시면 …가할 위치를 잡을게요」 — 신호를 받은 뒤에야 위치를 잡는 말이라 압박이 늦어지고, 신호 전에 목에 손을 대는 말로도 읽힘. 해 없는 참인 사실(F)로
    - 새 값: **"윤상연골 압박은 신속 유도 때 함께 해요."**
- **6.1** `I'll hold steady until you tell me to release.` — 놓으라고 하실 때까지 계속 안정적으로 유지할게요.  (모양 FF→NF)
  - 오답1 [기타] "압박은 엄지와 검지 두 손가락으로 가하는 거예요." — 오답 둘 다 사실문(지시문 목록)이고 정답은 약속인데 두 오답 모두 상태라 문형 단서. W19 「거예」 칸. 놓는 시점(지시)을 그대로 둔 뒤 단계(N, 약속 꼴)로 — 'hold steady until'과 들려 갈림
    - 새 값: **"놓으라고 하시면 그때 손을 천천히 떼고 알려 드릴게요."**
- **6.3** `Rapid sequence means no time to waste.` — 신속 유도라 시간 낭비할 틈이 없어요.  (모양 FF→SF)
  - 오답1 [기타] "신속 유도는 약을 연달아 주는 방법이에요." — 오답 둘 다 사실문(지시문 목록). 정답과 같은 틀(「신속 유도라 …」)의 다른 참인 결과(S) — 'no time to waste'와 들려 갈림
    - 새 값: **"신속 유도라 약을 연달아 줘요."**
- **6.4** `I'll press the moment you say go.` — 시작하라고 하시는 순간 바로 누를게요.  (모양 PF→WF)
  - 오답1 [안전] "시작하라고 하시기 전에 누를 자리를 짚어 둘게요." — 「시작하라고 하시기 전에 누를 자리를 짚어 둘게요」 — 신호 전에 목을 짚는 말이라 지시 전에 누르는 말로 읽힘(순서 뒤집기). 신호 전에는 손을 대지 않는다는 더 엄격한 약속(W)으로
    - 새 값: **"시작하라고 하실 때까지 손을 떼고 있을게요."**
  - 오답2 [기타] "압박하는 동안 손은 환자 목에 계속 둬요." — 「압박하는 동안 손은 환자 목에 계속 둬요」 — 정답은 표지가 없는데 오답 두 칸 모두 표지(「~기 전에」·「~는 동안」)라 '정답만 표지 없는 행동문' 틀. 표지 없는 참인 사실(F)로
    - 새 값: **"윤상연골 압박은 목 앞에서 뒤로 눌러요."**
  - decoy [안전] `it beeps` — 'it beeps' — 2번 자리 'I'll press the moment it beeps'는 마취과 의사의 신호 대신 모니터 소리에 누르는 말(시점 바꾸기). 0번 자리에 들어가 ko(누를게요)와 갈리는 해 없는 조각으로('I'll wave the moment you say go')
    - 새 값: `I'll wave`
- **order** [기타] 1↔2(누르겠다 → 준비 됐다)와 3↔4(조정 요청 → 유지) 교환이 자연스러움. 2줄 'it'(신호), 3줄 'From there'(누른 때부터), 4줄 'Until then'(놓을 때까지)으로 사슬을 만듦
  - 2줄 "I'll press the moment you say go." → 새 값 {"en": "Once you give it, I'll press right away.", "ko": "신호를 주시면 바로 누를게요"}
  - 3줄 "I'll hold steady on it until you tell me to release." → 새 값 {"en": "From there, I'll hold steady until you tell me to release.", "ko": "그때부터 놓으라고 하실 때까지 안정적으로 유지할게요"}
  - 4줄 "If it needs to change, tell me and I'll adjust the pressure." → 새 값 {"en": "Until then, tell me if you need the pressure adjusted.", "ko": "그때까지 압력을 조정해야 하면 말씀해 주세요"}
  - why → 신호를 받으면 압박할 준비가 됐다고 알리고, 신호를 주면 바로 누르고, 그때부터 놓으라고 할 때까지 유지하며, 그동안 조정이 필요하면 말해 달라고 해요.

### 7. 흡인 위험 환자 유도
- **7.0** `Suction is on and right at my hand.` — 흡인기는 켜져 있고 바로 제 손에 있어요.
  - 빈칸 [안전] Light / Monitor / Suction / Pump (정답 Suction) — Monitor·Pump — 'Monitor is on and right at my hand'는 흡인기 대신 다른 장비가 손에 있다는 말(흡인기를 손에서 빼는 말·확인 대상 바꾸기). 뜻이 서지 않는 말로
    - 새 값: answer `Suction` · Light / Music / Suction / Laundry
- **7.1** `I'm ready for cricoid pressure on your cue.` — 신호 주시면 윤상연골 압박할 준비 됐어요.  (모양 PP→FS)
  - 오답1 [안전] "신호 주시면 윤상연골 누를 자리 잡을게요." — 「신호 주시면 윤상연골 누를 자리 잡을게요」 — 신호를 받은 뒤에야 자리를 잡는 말이라 압박이 늦어짐. 6.0과 같은 「신호 주시면 ~ 자리·손」 꼴. 장면 안의 참인 사실(F)로
    - 새 값: **"위가 찬 환자는 유도 때 토하기 쉬워요."**
  - 오답2 [안전] "신호 주시면 윤상연골 압박할 손을 올릴게요." — 「신호 주시면 윤상연골 압박할 손을 올릴게요」 — 같은 이유로 늦어지는 말이고 오답 두 칸 모두 앞 단계(PP). 덜 안심되는 상태 보고(S)로 — 6.0의 「거의」와 다른 틀
    - 새 값: **"윤상연골 누를 손이 아직 흡인기로 바빠요."**
  - 빈칸 [정답둘] turn / mark / shift / cue (정답 cue) — mark — 'on your mark'도 신호라는 뜻이라 정답 둘. 뜻이 서지 않는 badge로
    - 새 값: answer `cue` · turn / badge / shift / cue
- **7.2** `Tube and backup are prepped for a fast intubation.` — 빠른 삽관을 위해 튜브와 예비품이 준비됐어요.  (모양 SF→SF)
  - 오답2 [기타] "빠른 삽관을 위해 튜브와 예비품이 트레이에 있어요." — W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로
    - 새 값: **"빠른 삽관을 위해 튜브와 예비품이 트레이에 놓였어요."**
  - decoy [안전] `the next case` — 'the next case' — 3번 자리 'Tube and backup are prepped for the next case'가 이번 빠른 삽관 준비를 다음 케이스로 돌리는 말로 자연스럽게 읽힘(3.2 'for the next case'와 같은 갈래). 뜻이 서지 않는 조각으로
    - 새 값: `a fast lunch`
- **7.3** `He's not empty, so we skip the mask and go straight to the tube.` — 위가 비어 있지 않아서 마스크 없이 바로 튜브로 갈 거예요.  (모양 FF→SF)
  - 오답1 [기타] "위가 비어 있지 않아서 흡인할 위험이 더 높아요." — 오답 둘 다 사실문(지시문 목록)이고 W19 「더」 칸. 정답과 같은 틀(「위가 비어 있지 않아서 …ㄹ 거예요」)의 다른 참인 결과(머리 쪽 올리기, S)
    - 새 값: **"위가 비어 있지 않아서 머리 쪽을 조금 올릴 거예요."**
  - why [기타] `so로 위가 비어 있지 않다는 사실이 방법 선택의 이유임을 보여 줘요. 마스크 환기를 건너뛰는 판단은 마취과의 몫이라 notes에 적음.` — 끝의 「…마취과의 몫이라 notes에 적음」은 저작 메모가 학습자용 해설에 남은 것. 메모를 빼고 「마취과가 정해요」로 유보
    - 새 값: `so로 위가 비어 있지 않다는 사실이 방법 선택의 이유임을 보여 줘요. 마스크 환기를 건너뛸지는 마취과가 정해요.`
  - icon [기타] `stetho` — stetho — 방법 설명(마스크 환기를 건너뜀)에 청진기. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 다른 방법·대안 문장(9.3·14.3)과 같은 compass로
    - 새 값: `compass`
- **7.4** `I'll press cricoid the second the drugs go in.` — 약물이 들어가는 순간 바로 윤상연골을 누를게요.  (모양 PF→PF)
  - 오답1 [안전] "약물이 들어가는 순간 바로 누르게 윤상연골을 짚을게요." — 「약물이 들어가는 순간 바로 누르게 윤상연골을 짚을게요」 — 누를 순간에 짚기(준비)를 하는 말이라 압박이 늦어짐. 유도 전 표지 확인(P)으로 — 누르는 말이 아님
    - 새 값: **"약물이 들어가기 전에 윤상연골 자리를 확인해 둘게요."**
  - 오답2 [기타] "윤상연골은 손끝으로 느끼면 쉽게 찾을 수 있어요." — 「…쉽게 찾을 수 있어요」 — W19 「수」·「있어」 칸. 같은 참인 사실을 다른 말로(F)
    - 새 값: **"윤상연골은 갑상연골 아래에서 만져져요."**
  - 빈칸 [안전] abdomen / shoulder / cricoid / thigh (정답 cricoid) — abdomen — 'I'll press abdomen the second the drugs go in'은 위가 찬 환자의 배를 누르는 위험한 지시. 'press record'(녹화 누르기)로
    - 새 값: answer `cricoid` · record / shoulder / cricoid / thigh
  - decoy [안전] `the fluids` — 'the fluids' — 2번 자리 'the second the fluids go in'은 누르는 시점을 수액으로 바꿈. 장면과 상관없는 대상으로
    - 새 값: `the family`
- **7.5** `We already know who's doing what before we start.` — 시작하기 전에 누가 뭘 할지 이미 정해 뒀어요.  (모양 SS→SS)
  - 오답2 [기타] "시작하기 전에 누가 뭘 할지 한 번 더 말해요." — 「…한 번 더 말해요」 — W19 「한」·「더」 칸. 같은 틀에서 '이미 정해 뒀다'를 '같이 정하자'로(S)
    - 새 값: **"시작하기 전에 누가 뭘 할지 같이 정해요."**
- **order** [기타] 3줄 'With the tube ready, I'm ready for cricoid pressure…'는 윤상연골 압박 준비를 튜브 준비에 억지로 묶었고 ready가 겹침. 'With those ready'(튜브와 예비품)로. 새 줄 넷은 역할 경계를 넘지 않음(흡인기·기구·신호에 따른 압박)
  - 3줄 "With the tube ready, I'm ready for cricoid pressure on your cue." → 새 값 {"en": "With those ready, I'm set for cricoid pressure on your cue.", "ko": "그것들이 준비됐으니 신호 주시면 윤상연골 압박할 준비 됐어요"}

### 8. 마스크 환기 보조
- **8.1** `I'll do a jaw thrust to open his airway.` — 턱을 들어 기도를 열어 볼게요.  (모양 PF→SF)
  - 오답1 [기타] "턱을 들어 기도를 닦아 볼게요." — 「턱을 들어 기도를 닦아 볼게요」(저작자가 판단을 맡긴 곳) — 턱 들기로 기도를 닦는다는 말은 뜻이 서지 않아 듣지 않고 걸러짐. 'airway' 자리만 들리는 다른 대상(입)으로
    - 새 값: **"턱을 들어 입을 열어 볼게요."**
  - 오답2 [기타] "턱을 들 때 목은 젖히지 않아요." — 「턱을 들 때 목은 젖히지 않아요」 — 머리 기울이기와 함께 쓰는 일이 흔해 일반 사실로 틀리고, 부정 꼴. 턱 밀기의 참인 설명(F)으로
    - 새 값: **"턱 들기는 아래턱을 앞으로 밀어요."**
  - decoy [정답둘] `to clear` — 'to clear' — 2번 자리 'a jaw thrust to clear his airway'는 기도를 확보한다는 같은 뜻으로 ko에 맞음. 뜻이 갈리는 조각으로
    - 새 값: `to check`
- **8.2** `Let's add an oral airway if it's still tight.` — 여전히 빡빡하면 구강 기도기를 추가해요.  (모양 SP→FP)
  - 오답1 [안전] "더 빡빡해지면 구강 기도기를 추가해요." — 「더 빡빡해지면 구강 기도기를 추가해요」 — '여전히 빡빡하면'을 '더 빡빡해지면'으로 바꿔 기도기 추가를 악화될 때까지 늦춤(처치 시점 늦추기). W19 「더」 칸. 같은 처치의 참인 이유(F)로
    - 새 값: **"구강 기도기는 혀가 기도를 막지 않게 해요."**
  - icon [기타] `pill` — pill — 구강 기도기는 약이 아님. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 다른 기구 문장(2.3·7.2·9.1·13.1)과 같은 scalpel로
    - 새 값: `scalpel`
- **8.3** `You're having trouble ventilating — let me help with the seal.` — 환기가 잘 안 되시네요 — 밀착을 도와드릴게요.  (모양 SS→SF)
  - 오답2 [안전] "환기가 잘 안 되시네요 — 압력을 보고 있어요." — 「…— 압력을 보고 있어요」 — 밀착을 도와 달라는 순간 돕는 대신 지켜보는 말(처치를 감시로 바꾸기). 같은 앞머리 뒤에 참인 원리(F)로
    - 새 값: **"환기가 잘 안 되시네요 — 틈이 있으면 공기가 새요."**
- **8.4** `Two hands on the mask should get a better seal.` — 양손으로 마스크를 잡으면 밀착이 더 좋아질 거예요.  (모양 FF→SF)
  - 오답1 [기타] "마스크는 얼굴 크기에 맞는 걸로 써야 해요." — 오답 둘 다 사실문(지시문 목록). 정답과 같은 틀(「양손으로 마스크를 잡으면 …」)의 다른 참인 결과(S) — tagline(마취과가 백을 짬)과 맞고 'better seal'과 들려 갈림
    - 새 값: **"양손으로 마스크를 잡으면 백은 다른 사람이 짜야 해요."**
- **8.5** `I'll keep his chin lifted so the airway stays open.` — 기도가 열려 있도록 턱을 계속 들어 올릴게요.  (모양 FP→FS)
  - 오답1 [기타] "턱을 들어 올리면 입이 벌어질 수 있어요." — 「…입이 벌어질 수 있어요」 — W19 「수」·「있어」 칸. 같은 처치의 참인 다른 결과(F)로
    - 새 값: **"턱을 들어 올리면 혀가 앞으로 나와요."**
  - 오답2 [안전] "기도가 열려 있도록 턱을 들 자리를 잡을게요." — 「기도가 열려 있도록 턱을 들 자리를 잡을게요」 — 환기가 어려운 순간 턱을 들고 있는 대신 자리를 잡는(준비) 말. 처치(턱 들기)는 그대로 두고 참인 다른 목적(밀착 유지, S)으로 — 처치가 하나뿐인 문장의 허용 꼴
    - 새 값: **"밀착이 유지되도록 턱을 계속 들어 올릴게요."**
  - 빈칸 [안전] dropped / lifted / turned / tucked (정답 lifted) — dropped·tucked — 'keep his chin dropped/tucked'는 턱을 떨구거나 당겨 기도를 막는 방향 뒤집기. 해 없는 형용사로
    - 새 값: answer `lifted` · dry / lifted / turned / warm
- **order** [기타] 2↔3 교환이 자연스러움 — 3줄 'With that seal'이 1줄의 'help with the seal'도 가리킴. 2줄의 양손에만 묶이는 'With both hands set'으로
  - 3줄 "With that seal, I'll do a jaw thrust to open his airway." → 새 값 {"en": "With both hands set, I'll do a jaw thrust to open his airway.", "ko": "양손을 댄 채 턱을 들어 기도를 열어 볼게요"}
  - why → 환기가 어려워 밀착을 돕겠다고 하고, 양손 밀착을 알린 뒤, 그 양손으로 턱을 들어 기도를 열고, 그래도 빡빡하면 구강 기도기를 추가해요.

### 9. 삽관 재시도 준비
- **9.0** `I'll reposition his head into a better sniffing position.` — 머리를 더 나은 스니핑 자세로 다시 잡아 볼게요.  (모양 PF→PF)
  - 오답1 [안전] "어깨를 더 나은 스니핑 자세로 다시 잡아 볼게요." — 「어깨를 더 나은 스니핑 자세로 다시 잡아 볼게요」 — 자세를 잡는 부위(머리 → 어깨)를 바꿈(부위 바꾸기). 정답 동작(다시 잡기)을 종속절에 남긴 앞 단계(P)로
    - 새 값: **"머리를 다시 잡기 전에 베개를 하나 가져올게요."**
  - decoy [안전] `his shoulders` — 'his shoulders' — 1번 자리 'I'll reposition his shoulders into a better sniffing position'이 오답1과 같은 부위 바꾸기(머리 → 어깨)로 자연스럽게 읽힘. 뜻이 서지 않는 조각으로
    - 새 값: `the lights`
- **9.1** `Here's the video laryngoscope for the next attempt.` — 다음 시도를 위한 비디오 후두경이에요.  (모양 FF→FP)
  - 오답1 [기타] "비디오 후두경은 날에 카메라가 있어요." — W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로
    - 새 값: **"비디오 후두경 날엔 카메라가 달렸어요."**
  - 오답2 [기타] "비디오 후두경은 화면으로 후두를 보여 줘요." — 오답 둘 다 사실문(지시문 목록)이고 W19 「보여」 칸. 건네는 기구는 그대로 둔 바로 앞 단계(켜 두기, P)로
    - 새 값: **"다음 시도를 위한 비디오 후두경을 켜 둘게요."**
  - decoy [기타] `from the other room` — 'from the other room' — 어느 청크 자리('for the next'·'attempt')에 넣어도 문장이 깨져 모양으로 걸러짐. 'for the next' 자리에 맞는 조각으로
    - 새 값: `for the last`
- **9.2** `Let's bag him back up before you try again.` — 다시 시도하기 전에 백으로 환기부터 해요.  (모양 FF→FP)
  - 오답1 [기타] "백으로 환기하면 산소포화도를 올릴 수 있어요." — 「…올릴 수 있어요」 — W19 「수」·「있어」 칸. 같은 참인 사실을 다른 어미로
    - 새 값: **"백으로 환기하면 산소포화도가 올라가요."**
  - 오답2 [기타] "백은 마스크에 연결해서 쓰는 거예요." — 오답 둘 다 사실문(지시문 목록)이고 정답은 청유인데 두 오답 모두 상태라 문형 단서. W19 「연결」·「거예」·「마스」 칸. 같은 청유 틀(「다시 시도하기 전에 …해요」)에서 환기 바로 앞 단계(백을 마스크에 연결, P) — 'bag him back up'이 산소포화도를 다시 올린다는 뜻이라 「산소포화도가 낮으니 …」 같은 이유 바꾸기는 정답 둘이 되어 피함
    - 새 값: **"다시 시도하기 전에 백을 마스크에 연결해요."**
- **9.3** `First attempt didn't work, so let's change something.` — 첫 시도가 안 됐으니 뭔가 바꿔 봐요.  (모양 SP→SS)
  - 오답2 [기타] "첫 시도가 안 됐으니 뭔가 더 준비해 봐요." — 「…뭔가 더 준비해 봐요」 — W19 「더」 칸. 같은 틀에서 동사만 해 없는 말(적어 두기)로
    - 새 값: **"첫 시도가 안 됐으니 뭔가 적어 둬요."**
- **9.4** `I've got a new blade ready this time.` — 이번엔 새 블레이드를 준비해 뒀어요.  (모양 SS→SS)
  - 오답1 [기타] "이번엔 새 블레이드는 포장 안에 있어요." — W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로
    - 새 값: **"이번엔 새 블레이드는 서랍에 넣어 놨어요."**
- **9.5** `Take a breath — we've got time to reset.` — 숨 한 번 쉬세요 — 다시 준비할 시간은 있어요.  (모양 SS→SS)
  - 오답1 [기타] "숨 한 번 쉬세요 — 다시 준비할 시간은 길지 않아요." — 「…다시 준비할 시간은 길지 않아요」 — '시간이 있다'를 '길지 않다'로 뒤집은 말(⑤). 같은 틀에서 '시간'만 들리는 다른 말(사람)로
    - 새 값: **"숨 한 번 쉬세요 — 다시 준비할 사람은 있어요."**
- **order** [기타] 3줄 '…sniffing position for that'은 연결어가 억지스러움(지시문). 2↔3(자세 → 환기)과 3↔4(후두경 → 자세) 교환도 자연스러움. 3줄을 2줄의 환기에 묶은 'While you bag him'으로, 4줄을 3줄의 자세에 묶은 'With his head set'으로
  - 3줄 "I'll reposition his head into a better sniffing position for that." → 새 값 {"en": "While you bag him, I'll get his head into a better sniffing position.", "ko": "백 환기하시는 동안 머리를 더 나은 스니핑 자세로 잡을게요"}
  - 4줄 "Here's the video laryngoscope with a new blade ready." → 새 값 {"en": "With his head set, here's the video laryngoscope with a new blade.", "ko": "머리가 잡혔으니 새 블레이드를 끼운 비디오 후두경이에요"}
  - why → 첫 시도가 안 돼 바꾸자고 하고, 재시도 전에 환기하고, 그동안 머리 자세를 다시 잡은 뒤, 새 블레이드를 끼운 비디오 후두경을 건네요.

### 10. 유도 중 저혈압 대응
- **10.0** `Fluids are running wide open now.` — 수액이 지금 전속력으로 들어가고 있어요.
  - decoy [정답둘] `Fluids are hanging` — 'Fluids are hanging' — 0번 자리 'Fluids are hanging wide open now'가 수액이 활짝 열려 들어간다는 ko에 거의 그대로 맞음. 뜻이 갈리는 해 없는 조각으로
    - 새 값: `The door is`
- **10.1** `Phenylephrine is drawn up and ready.` — 페닐레프린은 준비됐고 뽑아 뒀어요.  (모양 SF→SF)
  - 오답1 [기타] "페닐레프린은 준비됐지만 안 뽑았어요." — 「…안 뽑았어요」 — W19 「안」 칸. 같은 덜 안심되는 상태(아직 바이알, S)를 다른 말로
    - 새 값: **"페닐레프린은 준비됐지만 아직 바이알이에요."**
  - 빈칸 [정답둘] labeled / ready / capped / warmed (정답 ready) — labeled·capped — 'drawn up and labeled/capped'는 장면에서 그대로 맞는 준비 보고. 뜻이 서지 않거나 덜 준비된 말로
    - 새 값: answer `ready` · folded / ready / boxed / warmed
  - why [기타] `drawn up and ready로 뽑아 두었다는 것과 쓸 수 있다는 것을 함께 알려요. 누가 준비하는지는 notes에 적음.` — 끝의 「누가 준비하는지는 notes에 적음」은 저작 메모가 학습자용 해설에 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 쓰는 결정은 마취과라고 유보
    - 새 값: `drawn up and ready로 뽑아 두었다는 것과 쓸 수 있다는 것을 함께 알려요. 쓸지와 언제 쓸지는 마취과가 정해요.`
- **10.2** `I'm cycling the blood pressure every minute.` — 혈압을 매분 주기적으로 재고 있어요.  (모양 FF→FP)
  - 오답2 [기타] "혈압 커프는 위팔에 감고 있어요." — 오답 둘 다 사실문(지시문 목록). 'every minute'은 그대로 두고 정답 말(재다)을 종속절에 남긴 바로 앞 단계(P) — 숫자만 바꾸지 않음
    - 새 값: **"혈압을 매분 재게 기계 설정을 바꿔요."**
- **10.3** `His pressure dropped right after induction.` — 유도 직후 혈압이 떨어졌어요.  (모양 SS→SS)
  - 오답2 [안전] "유도 직전 혈압이 떨어졌어요." — 「유도 직전 혈압이 떨어졌어요」 — 유도 뒤를 유도 전으로 뒤집음(지시문 실패 목록). 덜 안심되는 보고(S)로
    - 새 값: **"유도 직후 맥박도 떨어졌어요."**
  - 빈칸 [안전] incision / transfer / extubation / induction (정답 induction) — incision·transfer — 'dropped right after incision/transfer'는 혈압이 떨어진 때를 장면에서 그럴듯한 다른 때로 바꾼 보고. 뜻이 서지 않는 말로
    - 새 값: answer `induction` · billing / discharge / extubation / induction
  - decoy [안전] `just before` — 'just before' — 1번 자리 'His pressure dropped just before induction'은 유도 전↔뒤 뒤집기(지시문 실패 목록 「순서·방향 뒤집기」). 0번 자리에 들어가 뜻이 갈리는 해 없는 조각으로
    - 새 값: `The room went quiet`
- **10.4** `I may need a vasopressor if this doesn't come up.` — 이게 회복되지 않으면 승압제가 필요할 수도 있어요.
  - 빈칸 [안전] vasopressor / diuretic / sedative / vaccine (정답 vasopressor) — diuretic·sedative — 'I may need a diuretic/sedative'는 저혈압에 혈압을 더 떨어뜨리는 약을 말함(약 바꾸기). 약이 아닌 말로
    - 새 값: answer `vasopressor` · vasopressor / wheelchair / newspaper / screwdriver
  - why [기타] `may need와 if this doesn't come up으로 필요할 가능성만 말해 단정하지 않아요. 승압제 판단은 마취과의 몫이라 notes에 적음.` — 끝의 「…마취과의 몫이라 notes에 적음」은 저작 메모가 남은 것(10.4는 상대의 말 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `may need와 if this doesn't come up으로 필요할 가능성만 말해 단정하지 않아요. 승압제를 쓸지는 마취과가 정해요.`
- **10.5** `Let's give a fluid bolus and recheck the pressure.` — 수액을 급속 주입하고 혈압을 재확인해요.
  - 빈칸 [안전] record / recheck / reduce / relax (정답 recheck) — reduce — 'give a fluid bolus and reduce the pressure'는 저혈압에 혈압을 낮추는 방향 뒤집기. record도 'record the pressure'가 장면에서 맞는 말이라 함께 바꿈. 해 없는 print·borrow로
    - 새 값: answer `recheck` · borrow / recheck / print / relax
- **order** [안전] 3줄 'Based on those readings, fluids are running wide open now'는 간호사가 수치를 보고 수액 속도를 정한 말(지시문). 4줄 'I may need a vasopressor…'는 승압제가 필요한지를 간호사가 판단하는 말(tagline에서는 마취과 의사의 말). 3줄은 'as you ordered'로 지시에 따른다고, 4줄은 준비만 알리는 말(10.1 keyPhrase)로. 2줄 'Since then'·3줄 'Between readings'·4줄 'those'(수액)로 사슬을 만듦
  - 2줄 "I'm cycling the blood pressure every minute." → 새 값 {"en": "Since then, I'm cycling the blood pressure every minute.", "ko": "그때부터 혈압을 매분 주기적으로 재고 있어요"}
  - 3줄 "Based on those readings, fluids are running wide open now." → 새 값 {"en": "Between readings, fluids are running wide open as you ordered.", "ko": "측정 사이사이 지시하신 대로 수액이 전속력으로 들어가고 있어요"}
  - 4줄 "I may need a vasopressor if this doesn't come up." → 새 값 {"en": "If those don't bring it up, phenylephrine is drawn up and ready.", "ko": "수액으로 안 오르면 쓰시도록 페닐레프린은 준비됐고 뽑아 뒀어요"}
  - why → 혈압이 떨어진 것을 알리고, 그때부터 매분 재면서, 지시대로 수액이 들어가고 있다고 하고, 수액으로 오르지 않을 때를 대비해 페닐레프린을 준비했다고 알려요.

### 11. 기도 확보 자세 보조
- **11.0** `I'll place a pad under his head for you.` — 머리 밑에 패드를 받쳐 드릴게요.  (모양 SF→SF)
  - 오답1 [정답둘] "머리 밑에 패드를 한 장 더 받쳐 드릴게요." — 「…패드를 한 장 더 받쳐 드릴게요」 — 머리 밑에 패드를 받치는 정답 행동에 하나를 더한 말. W19 「한」·「더」 칸. 들리는 자리('under')만 바꾼 말(S)로
    - 새 값: **"머리 옆에 패드를 받쳐 드릴게요."**
- **11.1** `His ear is now level with the sternal notch.` — 귀가 이제 흉골절흔과 같은 높이예요.  (모양 SS→SS)
  - 오답1 [기타] "귀가 흉골절흔보다 더 낮은 위치예요." — W19 「더」 칸(「더 낮은 위치예요」). 같은 덜 안심되는 보고를 다른 어미로
    - 새 값: **"귀가 이제 흉골절흔보다 낮아요."**
  - 오답2 [기타] "귀가 흉골절흔보다 더 높은 위치예요." — W19 「더」 칸. 같은 보고를 다른 어미로
    - 새 값: **"귀가 이제 흉골절흔보다 높아요."**
  - decoy [정답둘] `is still` — 'is still' — 1번 자리 'His ear is still level with the sternal notch'는 같은 높이라는 ko에 맞음. 덜 안심되는 조각('nearly')으로
    - 새 값: `is nearly`
- **11.3** `Good positioning makes the airway easier to see.` — 자세를 잘 잡으면 기도가 더 잘 보여요.  (모양 FF→FS)
  - 오답2 [기타] "자세는 삽관 전에 미리 잡아 두어요." — 오답 둘 다 사실문(지시문 목록). 정답과 같은 틀의 다른 참인 결과(S) — 'easier to see'와 들려 갈림
    - 새 값: **"자세를 잘 잡으면 기도가 더 잘 열려요."**
- **11.4** `I've got both hands supporting his neck.` — 양손으로 목을 받치고 있어요.
  - 빈칸 [정답둘] head / chin / neck / back (정답 neck) — head·chin·back — 'supporting his head/chin'은 자세 잡기 장면에서 그대로 맞는 말. 이 장면에서 받칠 일이 없는 부위로
    - 새 값: answer `neck` · ankle / knee / neck / elbow
- **11.5** `Say the word and I'll adjust the pad again.` — 말씀만 하시면 패드를 다시 조정할게요.  (모양 SS→SS)
  - 오답2 [기타] "말씀만 하시면 패드를 하나 더 얹을게요." — 「…패드를 하나 더 얹을게요」 — W19 「더」 칸. 같은 틀에서 동사만(빼기, S)
    - 새 값: **"말씀만 하시면 패드를 빼 드릴게요."**
- **order** [기타] 2↔3('That makes the airway easier to see'가 패드 줄 뒤에도 섬)과 3↔4 교환이 자연스러움. 3줄은 귀·흉골절흔 줄에 묶인 'Lined up like that'으로, 4줄은 3줄의 '보인다'에 묶인 'If it's still hard to see'로(판단은 CRNA가 말하게)
  - 3줄 "That makes the airway easier to see." → 새 값 {"en": "Lined up like that, the airway should be easier to see.", "ko": "그렇게 맞춰지면 기도가 더 잘 보일 거예요"}
  - 4줄 "Say the word and I'll adjust the pad again." → 새 값 {"en": "If it's still hard to see, tell me and I'll adjust the pad again.", "ko": "그래도 잘 안 보이면 말씀해 주세요, 패드를 다시 조정할게요"}
  - why → 패드를 받친다고 알리고, 귀와 흉골절흔이 맞춰졌다고 보고하고, 그렇게 맞추면 기도가 더 잘 보인다고 한 뒤, 그래도 안 보이면 말해 달라며 다시 조정하겠다고 해요.

### 12. 튜브 고정·커프 확인
- **12.0** `Securing the tube at twenty-two centimeters.` — 튜브를 22센티미터에서 고정할게요.
  - decoy [안전] `at the teeth` — 'at the teeth' — 2번 자리 'Securing the tube at twenty-two at the teeth'는 깊이 기준(입술 → 치아)을 바꿔 ko에도 맞고 깊이를 1~2cm 틀리게 함. 0번 자리에 들어가 뜻이 갈리는 조각으로
    - 새 값: `Marking the chart`
- **12.1** `Cuff pressure is within the safe range.` — 커프 압력은 안전한 범위 안에 있어요.
  - 빈칸 [안전] Circuit / Cuff / Airway / Chest (정답 Cuff) — Circuit·Airway — 'Airway pressure is within the safe range'는 커프 압력 대신 다른 압력을 보고(확인 대상 바꾸기). 뜻이 서지 않는 말로
    - 새 값: answer `Cuff` · Water / Cuff / Budget / Chest
  - decoy [정답둘] `the printed range` — 'the printed range' — 2번 자리 'within the printed range'는 게이지에 표시된 안전 범위라는 같은 뜻. 1번 자리에 들어가 'Cuff pressure is above the safe range'로 ko와 반대인 덜 안심되는 조각으로(다른 압력으로 바꾸는 조각은 확인 대상 바꾸기라 피함)
    - 새 값: `is above`
- **12.2** `Let me confirm it's taped well before draping.` — 소독포 덮기 전에 테이프가 잘 붙었는지 확인할게요.  (모양 FF→SF)
  - 오답1 [기타] "소독포를 덮으면 튜브가 환자 쪽에서 잘 안 보여요." — 오답 둘 다 사실문(지시문 목록)이고 정답은 약속인데 두 오답 모두 상태라 문형 단서. W19 「튜브」·「안」·「보여」 칸. 확인 대상(테이프)은 두고 앞의 때만 소독포보다 앞선 때(옮기기 전)로 바꾼 같은 틀(S)
    - 새 값: **"환자를 옮기기 전에 테이프가 잘 붙었는지 확인할게요."**
  - 빈칸 [정답둘] turning / moving / draping / lifting (정답 draping) — turning·moving·lifting — 'confirm it's taped well before moving'은 장면에서 그대로 맞음. 그 자리에서 뜻이 서지 않는 때로
    - 새 값: answer `draping` · extubating / billing / draping / suturing
  - decoy [안전] `after the count` — 'after the count' — 2번 자리 'confirm it's taped well after the count'는 확인을 수술 끝으로 미룸. 0번 자리의 해 없는 조각으로
    - 새 값: `Let me show you`
- **12.3** `Twenty-two at the lip looks right for him.` — 입술 기준 22가 이 환자분께 맞아 보여요.
  - why [기타] `looks right는 눈으로 본 판단이라 단정하지 않는 말투예요. 튜브 깊이 판단은 마취과의 몫이라 notes에 적음.` — 끝의 「…마취과의 몫이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `looks right는 눈으로 본 판단이라 단정하지 않는 말투예요. 튜브 깊이는 마취과가 정해요.`
- **12.4** `I'll check the cuff pressure one more time.` — 커프 압력을 한 번 더 확인할게요.  (모양 FF→FS)
  - 오답2 [기타] "커프는 튜브 끝 근처에서 부풀어요." — 오답 둘 다 사실문(지시문 목록)이고 정답 약속·오답 상태라 문형 단서. W19 「튜브」 칸. 확인 대상(커프 압력)·횟수는 두고 전달 방식 동사만 바꾼 같은 약속 꼴(S)
    - 새 값: **"커프 압력을 한 번 더 알려 드릴게요."**
  - 빈칸 [안전] cuff / tube / cap / line (정답 cuff) — tube·line — 'check the line pressure one more time'은 커프 압력 대신 다른 압력을 다시 보는 말(확인 대상 바꾸기). 뜻이 서지 않는 말로
    - 새 값: answer `cuff` · cuff / water / cap / tire
- **12.5** `Tape's secure — we're ready to drape.` — 테이프 고정됐어요 — 소독포 덮을 준비 됐어요.  (모양 SS→SS)
  - 오답1 [기타] "테이프 고정됐어요 — 소독포 덮을 준비 중이에요." — 「…준비 중이에요」 — W19 「중이」 칸. 같은 덜 안심되는 상태를 다른 말로
    - 새 값: **"테이프 고정됐어요 — 소독포 덮을 준비 거의 됐어요."**
  - 빈칸 [안전] loose / secure / torn / wet (정답 secure) — loose·torn·wet — 'Tape's loose — we're ready to drape'는 테이프가 풀렸는데 덮어도 된다는 말(확인하지 않은 안심). 고정 상태와 상관없는 형용사로
    - 새 값: answer `secure` · white / secure / cheap / striped
- **order** [안전] 1줄 'Twenty-two at the lip looks right for him.' → 2줄 'So I'm securing…'은 간호사가 깊이를 판단해 고정하는 사슬(튜브 깊이는 마취과 몫, 12.3 keyPhrase — 검토 A 판정). 1줄을 CRNA가 정한 깊이를 확인하는 말로. 2↔3 교환('So I'm securing'이 커프 줄 뒤에도 섬)도 자연스러워 3줄을 'With it secured'로 묶음
  - 1줄 "Twenty-two at the lip looks right for him." → 새 값 {"en": "Twenty-two at the lip, just like you said.", "ko": "말씀하신 대로 입술 기준 22예요"}
  - 3줄 "Cuff pressure is within the safe range." → 새 값 {"en": "With it secured, the cuff pressure reads within the safe range.", "ko": "고정했으니 커프 압력은 안전한 범위 안이에요"}
  - why → CRNA가 정한 깊이를 확인하고, 그 깊이에서 고정한 뒤 커프 압력을 알리고, 소독포를 덮기 전에 테이프를 확인해요.

### 13. 소아 유도 보조
- **13.0** `I'll hold the mask gently and keep him calm.` — 마스크를 부드럽게 잡고 아이를 차분하게 해 줄게요.  (모양 SS→PS)
  - 오답1 [기타] "마스크를 단단히 잡고 아이를 차분하게 해 줄게요." — 「마스크를 단단히 잡고…」 — gently를 반대말(단단히)로 뒤집음(⑤). 정답 행동 바로 앞 단계(향 고르기, P)로
    - 새 값: **"마스크 향을 고르고 아이를 차분하게 해 줄게요."**
- **13.1** `Ready with the pediatric tube and blade.` — 소아용 튜브와 블레이드는 준비됐어요.
  - 빈칸 [정답둘] sterile / clean / plastic / pediatric (정답 pediatric) — sterile·clean·plastic — 'Ready with the sterile/clean/plastic tube and blade'는 장면에서 그대로 맞는 준비 보고. 뜻이 서지 않는 말로
    - 새 값: answer `pediatric` · musical / wooden / paper / pediatric
- **13.2** `Watching his breathing as he goes under.` — 잠드는 동안 호흡을 지켜보고 있어요.  (모양 FF→SF)
  - 오답1 [기타] "잠들면 호흡이 느려질 수 있어요." — 오답 둘 다 사실문(지시문 목록)이고 W19 「수」 칸. 지켜보는 대상(호흡)은 두고 덜 안심되는 보고(S)로 — 'Watching'과 들려 갈림
    - 새 값: **"잠드는 동안 호흡이 얕아져요."**
- **13.4** `It's okay for his mom to stay right beside him.` — 엄마가 바로 옆에 있어도 괜찮아요.
  - why [기타] `It's okay for로 허용한다는 말투이고 right beside him으로 바로 곁이라는 자리를 알려요. 보호자 동석 판단은 마취과의 몫이라 notes에 적음.` — 끝의 「…마취과의 몫이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `It's okay for로 허용한다는 말투이고 right beside him으로 바로 곁이라는 자리를 알려요. 보호자가 함께할지는 마취과와 기관 방침이 정해요.`
- **13.5** `He's drifting off nice and easy now.` — 아이가 편안하게 스르르 잠들고 있어요.
  - decoy [정답둘] `slow and steady` — 'slow and steady' — 1번 자리 'He's drifting off slow and steady now'가 편안하게 잠든다는 ko에 맞음. 덜 안심되는 조각으로
    - 새 값: `with a cough`
  - icon [기타] `faceWorried` — faceWorried — 편안하게 잠든다는 안심되는 보고에 걱정 얼굴. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 상태가 좋다는 보고라 check로
    - 새 값: `check`
- **order** [기타] 2줄 'I'll hold the mask gently…'는 흡입 유도 마스크를 간호사가 잡는 말로 읽힘(tagline은 마취과 의사가 잡고 간호사가 돕는 장면 — 지시문이 짚은 곳). 돕는 말로. 1줄(13.4 keyPhrase, 보호자 동석)은 검토 A 판정에 따라 바뀔 수 있음. 4줄 icon faceWorried는 문장 13.5와 같이 check로
  - 2줄 "With his mom there, I'll hold the mask gently and keep him calm." → 새 값 {"en": "With his mom there, I'll help you keep the mask gentle.", "ko": "엄마가 있으니 마스크를 부드럽게 대도록 도와드릴게요"}
  - 4줄 "He's drifting off nice and easy now." → 새 값 {"icon": "check"}
  - why → 엄마가 곁에 있어도 된다고 알리고, 마스크를 부드럽게 대도록 돕고, 풍선을 불게 해 달래며, 편안하게 잠든다고 알려요.

### 14. 후두마스크 대안 준비
- **14.0** `The correct-size LMA is ready and checked.` — 규격에 맞는 후두마스크가 준비되고 확인됐어요.
  - 빈칸 [안전] checked / cleaned / opened / sealed (정답 checked) — cleaned·opened·sealed — 'ready and opened'처럼 확인 자리를 다른 손질로 바꿔 후두마스크 확인이 빠진 보고. 뜻이 서지 않는 말로
    - 새 값: answer `checked` · checked / priced / framed / boxed
- **14.1** `Cuff is tested and lubricated.` — 커프는 확인했고 윤활제도 발랐어요.  (모양 SF→SF)
  - 오답1 [기타] "커프는 확인했고 윤활제는 안 발랐어요." — 「…윤활제는 안 발랐어요」 — W19 「안」 칸. 같은 덜 안심되는 상태를 다른 말로
    - 새 값: **"커프는 확인했고 윤활제는 아직이에요."**
  - 오답2 [기타] "윤활제는 후두마스크 뒷면에 발라요." — 「윤활제는 후두마스크 뒷면에 발라요」 — W19 「후두」 칸. 같은 참인 사실을 다른 말로
    - 새 값: **"윤활제는 커프 뒷면에 발라요."**
  - decoy [안전] `wrapped` — 'wrapped' — 1번 자리 'Cuff is wrapped and lubricated'로 커프 시험(tested)이 빠진 보고가 됨(빈칸 14.0과 같은 갈래). 2번 자리에 들어가 'tested'를 남기는 조각으로
    - 새 값: `and blue`
- **14.2** `I'll have it in your hand the moment you need it.` — 필요한 순간에 바로 손에 쥐어 드릴게요.  (모양 FF→FP)
  - 오답1 [기타] "후두마스크는 삽입 전 윤활제를 발라요." — W19 「후두」 칸. 같은 참인 사실을 다른 말로
    - 새 값: **"윤활제는 삽입 직전에 발라 둬요."**
  - 오답2 [기타] "후두마스크는 한 번 쓰고 버리는 종류도 있어요." — 오답 둘 다 사실문(지시문 목록)이고 정답 약속·오답 상태라 문형 단서. W19 「후두」·「한」·「있어」 칸. 지금 하는 바로 앞 단계(포장 열기, P, 약속 꼴)로 — 그 순간 늦추지 않음
    - 새 값: **"필요한 순간에 바로 쓰시게 포장을 열어 둘게요."**
- **14.3** `If the tube can't pass, the LMA is our backup plan.` — 튜브가 안 들어가면 후두마스크가 예비 계획이에요.  (모양 FF→FS)
  - 오답2 [기타] "후두마스크는 기관 안으로 들어가지 않아요." — 오답 둘 다 사실문(지시문 목록). 정답과 같은 틀(「튜브가 안 들어가면 …」)의 다른 참인 결과 — 간호사가 하는 일(건네기, S)
    - 새 값: **"튜브가 안 들어가면 후두마스크를 바로 건네요."**
  - 빈칸 [정답둘] stylet / cuff / bag / LMA (정답 LMA) — bag·stylet — 튜브가 안 들어갈 때 백 환기는 실제 예비 단계이고 스타일렛도 삽관을 돕는 기구라 'the bag is our backup plan'이 장면에서 맞음. 예비 계획이 될 수 없는 말로
    - 새 값: answer `LMA` · clock / cuff / tray / LMA
- **14.4** `I've got two sizes here just in case.` — 만약을 대비해 두 사이즈를 여기 뒀어요.  (모양 SF→SS)
  - 오답2 [기타] "후두마스크는 사이즈가 숫자로 표시돼 있어요." — W19 「후두」·「있어」 칸. 같은 틀에서 장소('here')만 바꾼 말(S)
    - 새 값: **"만약을 대비해 두 사이즈를 서랍에 뒀어요."**
- **14.5** `It's within reach the second you call for it.` — 부르는 순간 바로 손 닿는 곳에 있을 거예요.  (모양 SF→SP)
  - 오답1 [안전] "부르는 순간 바로 포장을 뜯을 거예요." — 「부르는 순간 바로 포장을 뜯을 거예요」 — 부르는 그 순간에야 포장을 뜯는 말이라 후두마스크가 늦어짐. 같은 틀에서 장소만 바꾼 말(S)로
    - 새 값: **"부르는 순간 바로 옆 서랍 안에 있을 거예요."**
  - 오답2 [기타] "후두마스크 포장은 한 손으로도 뜯을 수 있어요." — 「후두마스크 포장은 한 손으로도 뜯을 수 있어요」 — W19 「후두」·「한」·「수」·「있어」 칸. 지금 하는 앞 단계(P)로
    - 새 값: **"부르시기 전에 포장을 미리 뜯어 둘게요."**

### 15. 삽관 실패 저산소
- **15.0** `I'm calling for the difficult airway cart and backup.` — 어려운 기도 카트와 지원 인력을 부르고 있어요.  (모양 PF→SF)
  - 오답1 [안전] "카트와 지원 인력을 부르려고 전화기부터 들어요." — 「카트와 지원 인력을 부르려고 전화기부터 들어요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 「~려고」. 덜 안심되는 상태 보고(S)로
    - 새 값: **"어려운 기도 카트와 지원 인력이 오는 데 시간이 걸려요."**
  - decoy [안전] `and the monitor` — 'and the monitor' — 3번 자리 'I'm calling for the difficult airway cart and the monitor'가 위기에서 지원 인력을 빼는 말로 자연스럽게 읽힘(호출 대상·나열 항목 바꾸기). 1번 자리에 들어가 'and backup'을 남기는 조각으로
    - 새 값: `the heavy`
- **15.1** `Let's rescue with an LMA while you reoxygenate.` — 산소화하시는 동안 후두마스크로 구조해요.  (모양 FP→FS)
  - 오답1 [기타] "후두마스크는 마스크 환기가 안 될 때 쓰는 기구예요." — 「…마스크 환기가 안 될 때 쓰는 기구예요」 — W19 「마스」·「안」 칸. 같은 참인 사실을 다른 말로
    - 새 값: **"후두마스크는 백 환기가 어려울 때 써요."**
  - 오답2 [안전] "구조할 후두마스크 사이즈를 골라요." — 「구조할 후두마스크 사이즈를 골라요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 정답 행동(후두마스크로 구조)을 남긴 참인 다른 이유(S, 같은 청유 꼴)로
    - 새 값: **"삽관이 안 되니 후두마스크로 구조해요."**
  - 빈칸 [안전] intubate / sedate / monitor / reoxygenate (정답 reoxygenate) — intubate·sedate·monitor — 'while you sedate/monitor'는 산소포화도가 떨어지는 위기에서 산소화 대신 진정·관찰·재삽관을 하라는 말(정답 행동 대신 하는 일). 뜻이 서지 않는 말로
    - 새 값: answer `reoxygenate` · celebrate / decorate / translate / reoxygenate
  - decoy [안전] `with a camera` — 'with a camera' — 1번 자리 'Let's rescue with a camera while you reoxygenate'가 후두마스크 대신 비디오 후두경으로 다시 삽관을 시도하는 말로 읽힘(위기에서 구조 기구 바꾸기). 뜻이 서지 않는 조각으로
    - 새 값: `with a smile`
  - why [기타] `Let's로 함께 하자는 제안이고 while you reoxygenate로 산소화가 동시에 이뤄진다는 뜻이에요. 기도 계획은 마취과 판단이라 notes에 적음.` — 끝의 「기도 계획은 마취과 판단이라 notes에 적음」은 저작 메모가 학습자용 해설에 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `Let's로 함께 하자는 제안이고 while you reoxygenate로 산소화가 동시에 이뤄진다는 뜻이에요. 후두마스크를 쓸지는 마취과가 정해요.`
- **15.2** `Surgeon is alerted for a possible surgical airway.` — 외과적 기도 가능성 때문에 외과의에게 알렸어요.  (모양 PF→SF)
  - 오답1 [안전] "외과적 기도에 외과의에게 알리려고 전화 걸었어요." — 「외과적 기도에 외과의에게 알리려고 전화 걸었어요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 「~려고」. 알림은 그대로 둔 덜 안심되는 상태(S)로
    - 새 값: **"외과의에게 미리 알렸는데 답이 늦어요."**
- **15.3** `Sats are dropping fast — we need help now.` — 산소포화도가 빠르게 떨어져요 — 지금 도움이 필요해요.  (모양 FF→FF)
  - 오답2 [기타] "산소포화도가 낮으면 입술색이 변할 수 있어요." — 「…변할 수 있어요」 — W19 「있어」·「수」 칸. 같은 참인 사실을 다른 어미로(위기라 사실문 둘은 둠)
    - 새 값: **"산소포화도가 낮으면 입술색이 파랗게 변해요."**
- **15.4** `Second attempt failed, so we move to plan B.` — 두 번째 시도도 실패해서 계획 B로 넘어가요.  (모양 PS→SS)
  - 오답1 [안전] "계획 B로 넘어가려고 카트부터 가져와요." — 「계획 B로 넘어가려고 카트부터 가져와요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 「~려고」. 정답 행동(계획 B로 넘어가기)을 남긴 참인 다른 이유(S)로
    - 새 값: **"산소포화도가 떨어져서 계획 B로 넘어가요."**
  - why [기타] `so로 앞 시도의 실패가 다음 단계로 가는 이유임을 밝혀요. 기도 계획 선언은 마취과 판단이라 notes에 적음.` — 끝의 「기도 계획 선언은 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `so로 앞 시도의 실패가 다음 단계로 가는 이유임을 밝혀요. 계획을 바꾸는 결정은 마취과가 해요.`
- **15.5** `I'm getting the crash cart just in case.` — 만약을 대비해 응급 카트를 가져올게요.  (모양 PF→SF)
  - 오답1 [안전] "가져올 응급 카트 번호를 눌러요." — 「가져올 응급 카트 번호를 눌러요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 정답 행동을 남긴 참인 다른 이유(S)로
    - 새 값: **"심정지에 대비해 응급 카트를 가져올게요."**
  - 오답2 [기타] "응급 카트에는 제세동기와 약이 있어요." — W19 「있어」 칸 — 같은 참인 사실을 다른 어미로
    - 새 값: **"응급 카트엔 제세동기와 약이 들었어요."**
- **order** [기타] 1↔2(부르기 → 도움 필요) 교환이 자연스러움 — 2줄을 'So'로 1줄에 묶음. 3↔4 교환도 자연스럽고, 4줄 'Let's rescue with an LMA…'(15.1 keyPhrase)는 간호사가 기도 계획을 제안하는 말. 3줄의 외과의에 묶인 간호사 몫의 말(후두마스크 들고 대기)로
  - 2줄 "I'm calling for the difficult airway cart and backup." → 새 값 {"en": "So I'm calling for the difficult airway cart and backup.", "ko": "그래서 어려운 기도 카트와 지원 인력을 부르고 있어요"}
  - 4줄 "Let's rescue with an LMA while you reoxygenate." → 새 값 {"en": "Until the surgeon gets here, I'm holding the LMA ready for you.", "ko": "외과의가 올 때까지 후두마스크를 들고 대기할게요", "note": "대기", "icon": "handshake2"}
  - why → 산소포화도가 떨어져 도움이 필요하다고 알리고, 그래서 카트와 지원 인력을 부르고, 외과의에게 미리 알린 뒤, 외과의가 올 때까지 후두마스크를 들고 대기해요.

### 16. 흡인 발생 대응
- **16.0** `Suctioning the airway deeply right now.` — 지금 바로 기도를 깊이 흡인하고 있어요.  (모양 PF→SF)
  - 오답1 [안전] "기도를 깊이 흡인하려고 카테터를 잡고 있어요." — 「기도를 깊이 흡인하려고 카테터를 잡고 있어요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 「~려고」. 이 문장은 '정답만 표지 없는 행동문'(두 오답 모두 표지)이기도 했음. 흡인은 그대로 둔 덜 안심되는 상태(S)로
    - 새 값: **"기도를 깊이 흡인해도 계속 나와요."**
  - 빈칸 [안전] airway / tube / lungs / stomach (정답 airway) — tube·lungs·stomach — 'Suctioning the stomach/lungs deeply right now'는 기도 대신 다른 곳을 흡인하는 말(처치 부위 바꾸기). 흡인할 수 없는 말로
    - 새 값: answer `airway` · airway / pillow / blanket / elbow
- **16.1** `Turning his head to the side to clear it.` — 머리를 옆으로 돌려서 없애 볼게요.  (모양 SP→SF)
  - 오답2 [안전] "머리를 옆으로 돌리면 입 안이 비워져요." — 「머리를 옆으로 돌리면 입 안이 비워져요」 — 저작자가 앞 단계(P)로 분류한 위기 칸(지시문 실패 목록). 같은 원리의 참인 다른 결과(F)로
    - 새 값: **"옆으로 돌리면 분비물이 입 밖으로 흘러요."**
- **16.2** `Ready to secure the airway as soon as it's clear.` — 깨끗해지는 대로 바로 기도를 고정할 준비 됐어요.  (모양 PF→SF)
  - 오답1 [안전] "깨끗해지는 대로 바로 기도를 고정할 튜브를 열어요." — 「깨끗해지는 대로 바로 기도를 고정할 튜브를 열어요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 준비는 그대로 둔 덜 안심되는 상태(S)로
    - 새 값: **"기도를 고정할 준비는 됐는데 분비물이 많아요."**
  - decoy [안전] `Ready to label` — 'Ready to label' — 0번 자리 'Ready to label the airway as soon as it's clear'가 위기에서 고정 준비를 라벨 붙이기(기록)로 바꾸는 말(16.5 'so let's chart it'과 같은 갈래). 3번 자리의 뜻이 서지 않는 조각으로
    - 새 값: `it's dark`
- **16.3** `He aspirated — I'm suctioning deep right now.` — 흡인이 발생했어요 — 지금 깊이 흡인하고 있어요.  (모양 PF→SS)
  - 오답1 [안전] "흡인이 발생했어요 — 깊이 흡인하려고 연결해요." — 「흡인이 발생했어요 — 깊이 흡인하려고 연결해요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 「~려고」. 같은 앞머리 뒤에 덜 안심되는 상태 보고(S)로
    - 새 값: **"흡인이 발생했어요 — 숨소리가 거칠어요."**
- **16.4** `I've got him turned so it can drain.` — 배출될 수 있게 옆으로 돌려 뒀어요.  (모양 PS→SS)
  - 오답1 [안전] "배출될 수 있게 어깨를 받쳐 뒀어요." — 「배출될 수 있게 어깨를 받쳐 뒀어요」 — 저작자가 앞 단계(P)로 분류한 위기 칸이고, 흡인 중 옆으로 돌리기를 다른 자세 조정으로 바꿈. 정답 행동(돌려 두기)은 그대로 둔 덜 안심되는 상태(S)로
    - 새 값: **"옆으로 돌려 뒀는데 잘 안 빠져요."**
- **16.5** `The airway looks clear, so let's secure it.` — 기도가 깨끗해 보이니 고정해요.  (모양 SP→SS)
  - 오답2 [안전] "깨끗해 보이니 고정 테이프를 가져와요." — 「깨끗해 보이니 고정 테이프를 가져와요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비로 바꾸는 말」. 정답 행동(고정)을 남긴 참인 다른 이유(S)로
    - 새 값: **"튜브가 준비됐으니 고정해요."**
  - decoy [안전] `so let's chart it` — 'so let's chart it' — 2번 자리 'The airway looks clear, so let's chart it'은 위기에서 고정을 기록으로 바꾸는 말(지시문 실패 목록). 0번 자리에 들어가 ko와 갈리는 해 없는 조각으로
    - 새 값: `The monitor`
- **order** [기타] 1↔2와 2↔3 교환이 자연스러움(둘 다 단독으로 섬). 4줄 'The airway looks clear, so let's secure it'은 간호사가 기도 고정을 제안하는 말(역할 경계). 2줄은 'While I suction'으로 1줄에, 3줄은 'Once it's clear'로, 4줄은 'now'로 3줄에 묶고, 고정은 돕는 말로
  - 2줄 "Turning his head to the side to clear it." → 새 값 {"en": "While I suction, I've got his head turned to the side.", "ko": "흡인하는 동안 머리를 옆으로 돌려 뒀어요"}
  - 3줄 "Ready to secure the airway as soon as it's clear." → 새 값 {"en": "Once it's clear, I'm ready to help you secure the airway.", "ko": "깨끗해지면 기도 고정을 도울 준비 됐어요", "note": "도움"}
  - 4줄 "The airway looks clear, so let's secure it." → 새 값 {"en": "It looks clear now — the tube and tape are ready for you.", "ko": "이제 깨끗해 보여요 — 튜브와 테이프 준비됐어요", "note": "준비"}
  - why → 흡인이 일어난 것을 알리고 깊이 흡인하며, 그동안 머리를 옆으로 돌려 두고, 깨끗해지면 기도 고정을 돕겠다고 한 뒤, 깨끗해 보이자 튜브와 테이프가 준비됐다고 알려요.

### 17. 유도 중 아나필락시스
- **17.0** `Stopping the suspected agent immediately.` — 의심되는 약제를 즉시 중단할게요.  (모양 PF→SF)
  - 오답1 [안전] "약제 중단하기 전에 라벨 읽어요." — 「약제 중단하기 전에 라벨 읽어요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」(중단 전 확인). 정답 행동(즉시 중단)을 남긴 참인 다른 이유(S, 같은 약속 꼴)로
    - 새 값: **"혈압 때문에 약제를 즉시 끊을게요."**
  - why [기타] `Stopping과 immediately로 의심되는 약제를 지체 없이 멈춘다는 뜻이에요. 약 중단은 마취과 판단이라 notes에 적음.` — 끝의 「약 중단은 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것. 메모를 빼고 유보
    - 새 값: `Stopping과 immediately로 의심되는 약제를 지체 없이 멈춘다는 뜻이에요. 중단할 약제는 마취과가 정해요.`
- **17.2** `I'm calling for help and the crash cart.` — 도움과 응급 카트를 부르고 있어요.  (모양 PF→SF)
  - 오답1 [안전] "도움 부를 번호를 누르고 있어요." — 「도움 부를 번호를 누르고 있어요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 부르기는 그대로 둔 덜 안심되는 상태(S)로
    - 새 값: **"도움과 카트를 불렀는데 답이 없어요."**
  - decoy [안전] `for the report` — 'for the report' — 1번 자리 'I'm calling for the report and the crash cart'는 위기에서 도움 대신 보고서를 부르는 말(기록으로 바꾸기). 어느 자리에서도 ko에 맞지 않는 해 없는 조각으로
    - 새 값: `with a smile`
- **17.3** `His pressure crashed right after the drugs.` — 약물 직후 혈압이 급격히 떨어졌어요.  (모양 SS→SS)
  - 오답2 [안전] "약물 직전 혈압이 급격히 떨어졌어요." — 「약물 직전 혈압이 급격히 떨어졌어요」 — 약물 뒤를 앞으로 뒤집음(10.3과 같은 갈래, 지시문 실패 목록 「순서·방향 뒤집기」). 덜 안심되는 보고(S)로
    - 새 값: **"약물 직후 맥박도 빨라졌어요."**
  - 빈칸 [안전] fluids / drugs / tests / scan (정답 drugs) — fluids — 'crashed right after the fluids'는 혈압이 떨어진 원인을 수액으로 돌리는 그럴듯한 보고(10.3 incision과 같은 갈래). 뜻이 서지 않는 말로
    - 새 값: answer `drugs` · music / drugs / tests / scan
  - decoy [안전] `right before` — 'right before' — 1번 자리 'His pressure crashed right before the drugs'는 직후↔직전 뒤집기. 0번 자리의 해 없는 조각으로
    - 새 값: `The monitor beeped`
- **17.4** `This looks like anaphylaxis to me.` — 이건 아나필락시스처럼 보여요.  (모양 FF→FF)
  - 오답2 [기타] "아나필락시스는 혈압을 낮출 수 있어요." — 「…낮출 수 있어요」 — W19 「수」·「있어」 칸. 같은 참인 사실을 다른 어미로(위기라 사실문 둘은 둠)
    - 새 값: **"아나필락시스는 혈압을 낮춰요."**
- **17.5** `Epinephrine is going in now.` — 에피네프린이 지금 들어가요.
  - why [기타] `now로 지금 들어간다는 시점을 알려요. 에피네프린 투여는 마취과 판단이라 notes에 적음.` — 끝의 「에피네프린 투여는 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `now로 지금 들어간다는 시점을 알려요. 에피네프린을 줄지와 용량은 마취과가 정해요.`
- **order** [기타] 1↔2와 2↔3 교환이 자연스러움(세 줄 모두 단독으로 섬). 1줄 'This looks like anaphylaxis to me'는 간호사가 진단을 말하는 줄(역할 경계). 1줄을 상황 보고(17.3)로, 2줄을 'So'로, 3줄을 'Until they arrive'로 묶음. 4줄(17.5 keyPhrase)은 검토 A 판정에 따라 바뀔 수 있음
  - 1줄 "This looks like anaphylaxis to me." → 새 값 {"en": "His pressure crashed right after the drugs.", "ko": "약물 직후 혈압이 급격히 떨어졌어요", "note": "상황", "icon": "chartup"}
  - 2줄 "I'm calling for help and the crash cart." → 새 값 {"en": "So I'm calling for help and the crash cart.", "ko": "그래서 도움과 응급 카트를 부르고 있어요"}
  - 3줄 "Epinephrine and fluids are ready to go." → 새 값 {"en": "Until they arrive, epinephrine and fluids are ready to go.", "ko": "올 때까지 에피네프린과 수액은 바로 갈 준비 됐어요"}
  - why → 약물 직후 혈압이 떨어졌다고 알리고, 그래서 도움과 카트를 부르고, 올 때까지 에피네프린과 수액을 준비해 둔 뒤, 에피네프린이 들어간다고 알려요.

### 18. 후두경련 발생
- **18.0** `Applying positive pressure with a tight seal.` — 꽉 밀착시켜서 양압을 가하고 있어요.  (모양 PF→SF)
  - 오답1 [안전] "꽉 밀착시켜서 양압을 가하려고 백을 잡아요." — 「꽉 밀착시켜서 양압을 가하려고 백을 잡아요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 「~려고」. 밀착은 그대로 둔 덜 안심되는 상태(S)로
    - 새 값: **"꽉 밀착시켜도 가슴이 오르지 않아요."**
- **18.1** `Succinylcholine is drawn up and ready.` — 석시닐콜린은 준비됐고 뽑아 뒀어요.
  - 빈칸 [안전] shaken / ready / diluted / flushed (정답 ready) — diluted — 'drawn up and diluted'는 석시닐콜린을 희석해 뒀다는 그럴듯한 준비 보고라 농도·용량 오류로 이어질 수 있음. 뜻이 서지 않는 말로
    - 새 값: answer `ready` · shaken / ready / painted / flushed
  - why [기타] `drawn up and ready로 뽑아 두었다는 것과 바로 쓸 수 있다는 것을 알려요. 석시닐콜린 준비 문장은 오너 결정으로 유지, 누가 준비하는지는 notes에 적음.` — 끝의 「석시닐콜린 준비 문장은 오너 결정으로 유지, 누가 준비하는지는 notes에 적음」은 저작 메모가 학습자용 해설에 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `drawn up and ready로 주사기에 뽑아 두었고 바로 쓸 수 있다는 것을 알려요. 줄지는 마취과가 정해요.`
- **18.2** `Increasing oxygen to one hundred percent.` — 산소를 100퍼센트로 올리고 있어요.
  - why [기타] `to one hundred percent로 올리는 목표 농도를 분명히 해요. 산소 농도는 마취과 판단이라 notes에 적음.` — 끝의 「산소 농도는 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `to one hundred percent로 올리는 목표 농도를 분명히 해요. 산소 농도는 마취과가 정해요.`
- **18.3** `His airway is spasming, so I'm sealing tight.` — 기도에 경련이 와서 꽉 밀착시키고 있어요.  (모양 PF→SF)
  - 오답1 [안전] "경련이 와서 꽉 밀착시키기 전에 마스크를 잡아요." — 「경련이 와서 꽉 밀착시키기 전에 마스크를 잡아요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. W19 「마스」 칸. 정답 행동(밀착)을 남긴 참인 다른 이유(S)로
    - 새 값: **"공기가 새서 꽉 밀착시키고 있어요."**
- **18.4** `Give me a second and the succinylcholine will be in.` — 잠깐만요, 석시닐콜린이 곧 들어갈 거예요.  (모양 PF→FF)
  - 오답1 [안전] "석시닐콜린이 들어가게 라인을 열게요." — 「석시닐콜린이 들어가게 라인을 열게요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 참인 사실(F)로(위기라 사실문 둘 허용)
    - 새 값: **"석시닐콜린은 후두경련을 빨리 풀어요."**
  - why [기타] `Give me a second로 곧이라는 짧은 시간을 알려요. 석시닐콜린 투여는 마취과 판단이라 notes에 적음.` — 끝의 「석시닐콜린 투여는 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것. 메모를 빼고 유보
    - 새 값: `Give me a second로 곧이라는 짧은 시간을 알려요. 줄지와 용량은 마취과가 정해요.`
- **18.5** `Sats should come back up once this hits.` — 이게 듣기 시작하면 산소포화도가 돌아올 거예요.  (모양 SS→SS)
  - 오답1 [기타] "이게 듣기 시작해도 산소포화도가 늦게 돌아올 수 있어요." — 「…늦게 돌아올 수 있어요」 — W19 「수」·「있어」 칸. 같은 덜 안심되는 예상을 다른 어미로
    - 새 값: **"이게 듣기 시작해도 산소포화도는 천천히 돌아와요."**
  - why [기타] `once this hits로 약이 듣기 시작하는 때를 조건으로 밝혀요. 결과 예측 문장이라 notes에 적음.` — 끝의 「결과 예측 문장이라 notes에 적음」은 저작 메모가 남은 것. 메모를 빼고 should의 말투를 설명
    - 새 값: `once this hits로 약이 듣기 시작하는 때를 조건으로 밝히고, should로 확실한 약속이 아니라 기대라는 말투예요.`
- **order** [안전] 2줄 'With the seal tight, I'm increasing oxygen to one hundred percent'는 간호사가 산소 설정을 바꾸는 말(지시문이 짚은 역할 경계). tagline의 지시(턱 들기)를 따르는 말로. 2↔3 교환('In case that's not enough'가 1줄 뒤에도 섬)이 자연스러워 3줄을 2줄의 턱 들기에 묶음. 3줄(18.1)·4줄(18.4) keyPhrase 문장은 검토 A 판정에 따라 바뀔 수 있음
  - 2줄 "With the seal tight, I'm increasing oxygen to one hundred percent." → 새 값 {"en": "With the seal tight, I'm adding a jaw thrust as you asked.", "ko": "꽉 밀착한 채 지시하신 대로 턱 들기를 더할게요", "note": "턱 들기", "icon": "handshake2"}
  - 3줄 "In case that's not enough, succinylcholine is drawn up and ready." → 새 값 {"en": "If the jaw thrust isn't enough, succinylcholine is drawn up and ready.", "ko": "턱 들기로 부족하면 석시닐콜린은 준비됐고 뽑아 뒀어요"}
  - why → 경련 때문에 꽉 밀착한다고 알리고, 밀착한 채 지시대로 턱 들기를 더하고, 그걸로 부족할 때를 대비해 석시닐콜린을 준비했다고 한 뒤, 곧 들어간다고 알려요.

### 19. 산소포화도 급강하
- **19.0** `Bagging with one hundred percent oxygen now.` — 지금 100퍼센트 산소로 백 환기하고 있어요.  (모양 PF→SF)
  - 오답1 [안전] "100퍼센트 산소로 환기하려고 백을 연결해요." — 「100퍼센트 산소로 환기하려고 백을 연결해요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 「~려고」. 환기는 그대로 둔 덜 안심되는 상태(S)로 — 숫자는 그대로
    - 새 값: **"100퍼센트 산소로 환기해도 산소포화도가 낮아요."**
  - 오답2 [기타] "백 환기는 마스크와 백으로 숨을 넣어 줘요." — W19 「마스」 칸 — 같은 참인 사실을 다른 말로
    - 새 값: **"백 환기는 손으로 백을 짜서 숨을 넣어요."**
- **19.1** `Checking the seal, the tube, and breath sounds.` — 밀착, 튜브, 호흡음을 확인하고 있어요.
  - 빈칸 [안전] tray / tape / cart / tube (정답 tube) — tray·tape·cart — 'Checking the seal, the tape, and breath sounds'는 점검할 곳(튜브)을 다른 물건으로 바꾼 그럴듯한 점검(확인 대상 바꾸기). 뜻이 서지 않는 말로
    - 새 값: answer `tube` · menu / song / weather / tube
  - decoy [안전] `the tape,` — 'the tape,' — 1번 자리 'Checking the seal, the tape, and breath sounds'가 빈칸 tape와 같은 확인 대상 바꾸기. 뜻이 서지 않는 조각으로
    - 새 값: `the weather,`
- **19.2** `Calling for help if he doesn't come up quickly.` — 빨리 회복 안 되면 도움을 부를게요.  (모양 PF→WS)
  - 오답1 [안전] "빨리 회복 안 되면 부를 번호 볼게요." — 「빨리 회복 안 되면 부를 번호 볼게요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 더 엄격한 약속(W, 조건 없이 바로 부르기)으로
    - 새 값: **"회복과 상관없이 바로 도움을 부를게요."**
  - 빈칸 [정답둘] quickly / slowly / fully / easily (정답 quickly) — fully·easily — 'if he doesn't come up fully/easily'도 도움을 부를 조건으로 장면에서 맞음. 뜻이 서지 않는 부사로
    - 새 값: answer `quickly` · quickly / slowly / loudly / politely
  - why [기타] `if he doesn't come up quickly로 호출 조건을 밝혀요. 조건을 붙인 호출은 notes에 적음.` — 끝의 「조건을 붙인 호출은 notes에 적음」은 저작 메모가 남은 것(위기에서 호출에 조건을 붙인 keyPhrase — 검토 A 판정). 메모를 뺌
    - 새 값: `if he doesn't come up quickly로 도움을 부를 조건을 밝혀요.`
- **19.3** `His oxygen is dropping and I don't know why yet.` — 산소가 떨어지고 있는데 아직 이유를 모르겠어요.  (모양 SF→SF)
  - 오답1 [정답둘] "산소가 빠르게 떨어지고 있는데 아직 이유를 모르겠어요." — 「산소가 빠르게 떨어지고 있는데 …」 — tagline('dropping fast')에서 빠르게 떨어지는 장면이라 정답에 '빠르게'만 더한 말은 맞는 번역으로 읽힘. 덜 안심되는 상태(S)로
    - 새 값: **"산소가 떨어지고 있는데 혈압도 떨어져요."**
  - 오답2 [기타] "산소가 떨어지는 이유는 여러 가지일 수 있어요." — 「…여러 가지일 수 있어요」 — W19 「수」·「있어」 칸. 같은 참인 사실을 다른 어미로
    - 새 값: **"산소가 떨어지는 이유는 여러 가지예요."**
- **19.4** `Everything looks fine, so let's check the circuit.` — 다 괜찮아 보이니 회로를 확인해요.  (모양 SP→SS)
  - 오답2 [안전] "회로를 확인할 연결부를 잡아요." — 「회로를 확인할 연결부를 잡아요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 정답 행동(회로 확인)을 남긴 참인 다른 이유(S)로 — 「다 괜찮아 보이니」가 검토 A에서 바뀌어도 맞음
    - 새 값: **"경보가 울리니 회로를 확인해요."**
  - decoy [안전] `so let's chart` — 'so let's chart' — 1번 자리 'so let's chart the circuit'은 위기에서 점검을 기록으로 바꾸는 말. 뜻이 서지 않는 조각으로
    - 새 값: `so let's paint`
- **19.5** `He's coming back up — sats look better now.` — 다시 올라오고 있어요 — 산소포화도가 좋아졌어요.  (모양 SS→SS)
  - 오답1 [정답둘] "다시 올라오고 있어요 — 산소포화도가 조금 나아졌어요." — 「…산소포화도가 조금 나아졌어요」 — 'sats look better'는 '조금 나아졌어요'로도 맞게 옮겨져 정답이 둘. 덜 안심되는 상태 보고(S)로
    - 새 값: **"다시 떨어지고 있어요 — 산소포화도가 나빠졌어요."**

### 20. 외과적 기도 준비
- **20.0** `The cricothyrotomy kit is open and ready.` — 윤상갑상막절개술 키트가 열려 있고 준비됐어요.  (모양 SF→SF)
  - 오답2 [기타] "윤상갑상막절개술 키트에는 작은 튜브가 있어요." — 「…키트에는 작은 튜브가 있어요」 — W19 「있어」·「튜브」 칸. 같은 장면의 참인 사실(F)로
    - 새 값: **"윤상갑상막절개술은 목 앞쪽을 절개해요."**
  - 빈칸 [안전] ready / counted / cleaned / dated (정답 ready) — counted — 'open and counted'는 위기에서 키트를 '세어 뒀다'는 확인 보고로 바꾸는 말(지시문 실패 목록). 뜻이 서지 않는 말로
    - 새 값: answer `ready` · ready / painted / cleaned / dated
- **20.1** `The surgeon is at the head of the bed now.` — 외과의가 지금 침대 머리맡에 있어요.
  - 빈칸 [정답둘] foot / head / side / corner (정답 head) — side — 목 앞을 절개하는 외과의는 실제로 침대 옆에 서므로 'at the side of the bed'가 장면에서 맞음. 뜻이 서지 않는 price로
    - 새 값: answer `head` · foot / head / price / corner
- **20.2** `I'm calling for all available help.` — 동원 가능한 도움을 전부 부르고 있어요.  (모양 PF→SF)
  - 오답1 [안전] "도움을 전부 부를 번호를 눌러요." — 「도움을 전부 부를 번호를 눌러요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 부르기는 그대로 둔 참인 다른 이유(S)로
    - 새 값: **"환기가 안 돼서 도움을 부르고 있어요."**
  - decoy [안전] `the day shift` — 'the day shift' — 2번 자리 'I'm calling for all the day shift'가 위기에서 동원할 도움을 주간 근무자로 좁히는 말로 읽힘(호출 대상 바꾸기). 뜻이 서지 않는 조각으로
    - 새 값: `the lights`
- **20.4** `Everyone, this is a surgical airway now.` — 여러분, 지금부터 외과적 기도예요.
  - decoy [정답둘] `Team,` — 'Team,' — 0번 자리 'Team, this is a surgical airway now'는 ko 「여러분」에 그대로 맞음. 한 사람을 부르는 말로
    - 새 값: `Doctor,`
  - why [기타] `Everyone으로 팀 전체를 부르고 this is로 지금 상황을 선언해요. 기도 계획 선언은 마취과 판단이라 notes에 적음.` — 끝의 「기도 계획 선언은 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보
    - 새 값: `Everyone으로 팀 전체를 부르고 this is로 지금 상황을 선언해요. 외과적 기도로 넘어갈지는 마취과가 정해요.`
- **20.5** `I've got the kit open on the tray.` — 쟁반 위에 키트를 열어 뒀어요.  (모양 FP→FN)
  - 오답2 [안전] "키트를 열려고 쟁반에 올려 뒀어요." — 「키트를 열려고 쟁반에 올려 뒀어요」 — 위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」. 「~려고」. 정답 행동(열어 두기)을 남긴 뒤 단계(N, 건네기)로 — '외과의가 쓰게 열어 뒀어요'는 tagline(외과의를 위해 키트를 열어 둠)과 겹쳐 정답 둘이 되어 피함
    - 새 값: **"키트를 열어 외과의께 드렸어요."**
- **order** [기타] 4줄 'With the kit open, the surgeon is at the head of the bed now'는 키트와 외과의 위치를 억지로 묶은 말(지시문). 1↔2·2↔3 교환('For that'이 1줄에도 걸림)도 자연스러움. 2줄 'So', 3줄 'While they come', 4줄 'here now'로 사슬을 만듦
  - 2줄 "I'm calling for all available help." → 새 값 {"en": "So I'm calling for all available help.", "ko": "그래서 동원 가능한 도움을 전부 부르고 있어요"}
  - 3줄 "For that, the cricothyrotomy kit is open and ready." → 새 값 {"en": "While they come, the cricothyrotomy kit is open and ready.", "ko": "오는 동안 윤상갑상막절개술 키트가 열려 있고 준비됐어요"}
  - 4줄 "With the kit open, the surgeon is at the head of the bed now." → 새 값 {"en": "And the surgeon is here now, at the head of the bed.", "ko": "그리고 외과의가 지금 침대 머리맡에 와 있어요"}
  - why → 삽관도 환기도 안 된다고 알리고, 그래서 도움을 전부 부르고, 오는 동안 키트를 열어 두고, 외과의가 머리맡에 왔다고 알려요.
