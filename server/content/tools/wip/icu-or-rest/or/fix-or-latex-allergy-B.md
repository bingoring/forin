# or-latex-allergy — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상: `or-latex-allergy.yaml`(A·B 합친 파일, 수정하지 않음 — md5 전후 같음 `0f624ebe…`) · 문장 126 · 상황 21 · 대화 상대는 정본 `nurse/topics/or.yaml`의 `theme: or-latex-allergy` 21항목 `persona`로 확인(지시문과 같음: 환자 0·5·6·8, 보호자 13(소아 환자 어머니), 동료 간호사 1·2·3·4·7·10·11·12, 순회간호사 9·17, 마취과 의사 14·15·16·18·19·20 / mood panic 15·17·18·19, worried 6·10·12·13·14·16·20, anxious 8).
**새 값 전부를 넣은 사본:** `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools/wip/icu-or-rest/or/_reviewB_or-latex-allergy_after.yaml`
→ `verify_one_theme.py or …_after.yaml` **위반 0 · 경고 0 · 통과**. 바뀐 것은 문장 `distractorsKo`·`blank`·`decoy`와 order 14장(줄 en·ko, why)뿐이고, 문장 en/ko/chunks/words/why/tag와 상황 필드는 원본 그대로입니다(`patch.py`가 assert로 대조). 아래 목록과 사본은 `crosscheck.py`로 양방향 대조했습니다(불일치 0).

스크립트(같은 폴더, 이름 `_reviewB_or-latex-allergy_*.py`): `dump.py`(en|ko|오답1|오답2·why·빈칸 네 줄·decoy를 청크 자리마다 넣어 읽기·order 인접 교환 21장 → `_table.txt`) · `prop1~7.py`(새 값과 사유 — 한 곳에서 관리) · `tags.py`(오답 두 칸의 모양 표, 전은 저작자 `_kinds_or-latex-allergy_B.json`) · `patch.py`(새 값 적용 + V20·한쪽은 정답 길이 이하·빈칸 정답 칸 자리·decoy가 en에 없음·order 15단어·B 필드만 바뀜 확인 → `_after.yaml`, `_proposal.json`) · `stats.py`(표지 틀·앞 단계 꼴·덧붙이기·역할어·빈칸 정답 위치·decoy/빈칸 되풀이·W19·어미, 인자로 yaml) · `echo.py`(새 오답이 같은 상황 다른 정답과 겹치는지) · `md.py`(아래 목록 생성) · `crosscheck.py`(목록 md ↔ 사본 대조).

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 4 | 126개 모두 사실 오류 없음. 고칠 것 0. 저작자가 의심 문장(10·12·5·19.1·15.1·16.1·18.2)은 why에서 옳다고 설명하지 않았음 — en/ko 판단은 A 몫(구조 관찰). order why는 줄을 바꾼 14장만 새로 씀 |
| 2 빈칸 | 2 | 126문장 중 32: 넣어 읽으면 위험 12(경고 지우기·떼기 4.2·4.4, 잘못된 안심 0.2·6.4·11.4, 보호 범위 좁히기·미루기 13.5·20.4, 라텍스 물품 써 보기 3.4 test, 파우더 장갑 2.3, 수액 라벨 떼기 10.5, 보류 대신 확인·기록 16.1, 약에 라벨 안 붙이기 16.4), 정답 둘 14, 동떨어짐·문법 6 |
| 3 decoy | 3 | 126개 중 35: 조립하면 위험·지연 11(15.4·18.3 `the monitor`, 18.0 `the time`, 19.0 `the suction`, 19.5 `a stethoscope`, 16.2 `for the surgeon`, 16.4 `the chart`, 10.3 `the plastic cap`, 11.0 `for the next case`, 9.0 `for the day shift`, 2.5 `on this shelf`), ko에 맞거나 그 장면에서 맞는 다른 문장 12, 어느 자리에도 모양이 안 맞음 12 |
| 4 distractorsKo | 2 | 252칸 중 108칸(88문장): 안전 9, 정답 둘 19, 기타 80(사유 겹침 — 앞 단계 꼴 34, 두 오답 모두 정답보다 김 22, 정의문·장면과 동떨어짐 19, 같은 모양이 되는 사실 둘 11, 대화 상대·자기 3인칭 3). 원본 34문장은 두 오답이 모두 정답보다 김 → 사본 0 |
| 5 order | 3 | 21장 인접 교환 전부: 고칠 것 14장(모두 기타) — 임상 순서 실패 0, 논리 1(S4 4줄 'both'에 방 안 화이트보드가 들어가 들어오기 전에는 읽을 수 없음), 자연스러운 교환 13(S2·S5·S6·S8·S9·S13·S14·S15·S16·S17·S18·S19·S20). 머리말 ko는 모두 맞음 |
| 6 tag·icon | 5 | 상황 안에서 일관. 고칠 것 0 |
| 8 파일럿 갈래 | 3 | 앞 단계 꼴(~려고·~러·~할 X를 가져오기/켜 주세요/사람 정하기) 28칸이 '이 모양이면 오답' 단서, 두 오답 모두 정답보다 긴 문장 34, 위기 장면의 정의형 사실문, 어느 말을 넣어도 안심이 되는 빈칸 자리(0.2 부사·6.4 동사·20.4 부사) |

## 심각한 문제 (안전 32건 — 반영 없이 내보내면 안 됨)
1. **경고·보호 범위를 없애거나 좁힘** — 빈칸 4.2 hide·erase(화이트보드 경고를 지우거나 숨김), 4.4 pulling(문 표지를 떼어 냄), 13.5 first·next·same(라텍스 프리를 한 케이스로 좁히거나 다음으로 미룸), 20.4 twice·today·later(재노출 방지를 '한 번은 괜찮다'·'오늘만'으로), decoy 9.0 `for the day shift`(라텍스 프리 대상을 낮 근무조로), 2.5 `on this shelf`(확인한 곳을 카트에서 선반으로), 3.5 오답2 「다음 카트를 확인할게요」(이 트레이의 남은 물품을 건너뜀).
2. **잘못된 안심** — 빈칸 0.2 rarely·seldom(라텍스 뒤 두드러기를 알레르기로 치지 않음), 6.4 ends·fixes·hides(교차반응 음식에 반응하면 위험이 끝남), 11.4 sterile·marked·spare(라텍스 확인 없이 포트를 써도 됨), 8.0 오답2 「지난번 일은 이미 모두 차트에 올라왔어요」(병력 문진을 건너뜀), 12.3 오답1 「복도 끝 방에서 방금…」(분진 노출 장소를 정답보다 먼 곳으로).
3. **라텍스를 쓰게 하거나 제거 대신 다른 처리** — 빈칸 3.4 test(라텍스 라벨 물품을 써 보기), 2.3 powdered(파우더 장갑 확인을 맞는 확인으로 보이게), decoy 10.3 `the plastic cap`(라텍스가 뚜껑에 있다고 읽혀 고무마개를 꽂게 됨), 10.5 오답1 「마개를 확인할게요」·오답2 「마개를 닦을게요」(제거 대신 확인·닦기) + 빈칸 label(수액 라벨 떼기), decoy 16.2 `for the surgeon`(라텍스 물품을 집도의에게 꺼내 줌), 11.0 `for the next case`(지혈대 교체를 다음 케이스로 미룸), 12.4 오답1 「방을 식혀 둡시다」(환기 대신 냉방 — 입자가 그대로 남음).
4. **보고를 빼거나 미룸** — 9.2 오답2 「발견한 건 보통 입구 바구니에 담아 둬요」(말하는 대신 조용히 담아 둠), 14.2 오답1 「변화가 생기는지 저도 같이 볼게요」(바로 말해 달라는 요청을 지움 — 부르는 쪽이 짚은 곳).
5. **원인 미상 반응에서 보류를 확인·기록으로** — 16.1 오답1 「조사하는 동안 약물 목록을 같이 확인해 주세요」(부르는 쪽이 짚은 곳) + 빈칸 Check·Chart, 16.4 decoy `the chart`(라텍스 대신 차트 확인) + 빈칸 label(약에 라벨을 붙이지 말자 — 투약 오류).
6. **위기 처치 지연(15·18·19)** — decoy 15.4·18.3 `the monitor`(에피네프린 대신 모니터), 18.0 `the time`(용량 대신 시각), 19.0 `the suction`(기관지 확장제 대신 흡인기), 19.5 `a stethoscope`(확장제 대신 청진기).

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전(오답 ko):** 정답 행동의 바로 앞·뒤 단계는 통과, 그 순간 정답 행동 대신 하는 일은 실패. 지시문의 이 주제 목록(라텍스 물품 쓰기·장갑/물품을 라텍스로, 확인 대상 바꾸기, 확인·제거 범위 좁히기, 감시 대상 바꾸기·보고 미루기, 15·18·19 처치 지연·확인/기록으로 바꾸기, 약·용량·경로, 간호사가 처치를 정함, 환자·보호자에게 잘못된 안심, 문진 항목 바꾸기)을 그대로 적용.
- **앞 묶음 판정 ①②③:** ① 상태 보고에서 덜 안심되는 쪽으로 바꾼 오답은 통과(15.0 「뽑기 전에 약병을 열었어요」, 18.1 「천천히 들어가요」, 18.2 「5분마다」, 14.5 「가끔씩」, 17.5 「다 못 닦았어요」, 2.5·11.5·15.2·16.5의 '만·반·절반·일부만'), 확인 대상을 바꾼 것은 실패(2.5 decoy), 더 안심되는 쪽으로 바꾼 것도 실패(12.3). ② 기록 항목을 바꾼 오답은 안전(0.5 「복용 중인 약도 기록에」). ③ decoy는 넣어 읽은 문장이 ko에 맞거나 그 장면에서 똑같이 맞는 다른 문장이면 정답 둘, 위험한 지시(라텍스 사용, 보호 범위 좁히기, 확인·제거·감시 대상 바꾸기, 위기 처치를 대신하거나 늦춤, 잘못된 안심)면 안전. 덜 안심되는 상태가 되는 조립은 통과.
- **오답 ko와 decoy의 선 긋기:** 오답 ko는 학습자가 그대로 고를 '말'이라 그 순간 정답 행동 대신 하는 일이면 실패로 봤습니다(12.4 오답1 「방을 식혀 둡시다」). decoy는 ③대로 조립 문장이 위험한 지시인지만 봤고, **위기가 아닌 장면에서 보호 행동이 빠지고 무해한 다른 행동만 남는 조립은 통과**로 봤습니다 — 새 값 1.0 `Let's count`('count only latex-free supplies'), 9.0 `a teaching case`, 9.3 `to sign this`, 9.4 `wait outside`, 10.1 `Let's warm`, 12.1 `the floor dry`('Let's let the floor dry before we start')가 여기에 듭니다. 반대로 **같은 틀에서 대상만 바꿔 다른 것을 빼거나 확인하게 되는 조립은 실패**(2.5 `on this shelf`, 16.2 `for the surgeon`, 16.4 `the chart`)라, 새 값도 그 꼴을 피했습니다(2.2 `any used sponges`·10.4 `label` 초안은 제거·필요 대상이 바뀌어 `is nitrile`·`for the record`로 다시 씀). 위기 장면(15·18·19)에서는 무해한 다른 행동도 처치를 대신하므로 실패로 봤습니다.
- **빈칸은 넣어 읽었을 때 해가 되는 말을 하는 것만 실패:** 위험한 지시, 잘못된 안심, 보호를 드러내 놓고 좁히거나 미룸, 라텍스를 쓰게 함, 보류를 확인·기록으로 바꿈. 같은 분야의 다른 명사로 바꿔 대상이 빠지기만 하는 것(2.2 floor·wall·door)과 같은 분야의 틀린 말(파일럿 2)은 통과. 그 자리에 어떤 말을 넣어도 안심·유보가 되는 곳(0.2 부사, 6.4 동사, 20.4 부사)과 ko 없이 정답이 갈리지 않는 곳(1.1·2.5·9.2·11.2)은 빈칸을 다른 낱말로 옮김(정답 칸 자리는 원래대로).
- **정답 둘:** 정답에 하나를 덧붙인 말(2.1 '두 번', 2.3 '한 명씩', 9.0 '첫 번째', 13.1 '방 전체' 등)과 같은 뜻을 다른 말로 한 것. 전해 들은 말투·시제·서법만 다른 오답은 기타(실패 5번, 8.1·8.4).
- **사실문 둘**은 판단·금지·결과·위기·감시 지시 문장 가운데 어느 세부를 바꿔도 실패가 되는 곳에만 남김. 상태·관찰 보고(18.1·18.2·19.2·19.3)와 판정의 이유·원인 자리(0.3·10.3·16.3)는 같은 모양으로 바꿈.
- **앞 단계 꼴:** 정답 동사를 관형절·'~려고'·'~러'에 남긴 꼴이 오답에만 몰린 것은 '이 모양이면 오답' 단서로 보고, 지시문이 든 다른 허용 꼴(묻는 길만 바꾸기, 덜 안심되는 상태 보고, 준비 장면에서 더 엄격한 범위)이나 뒤 단계·같은 틀 세부 바꾸기로 바꿈.
- **새로 쓴 오답:** 장면 안의 참인 말, 해요체, 둘 중 하나는 정답 길이 이하(공백 빼고 문장부호 포함으로 셈). 정의문(「기도는 숨이 드나드는 길이에요」 꼴)은 쓰지 않음. 새 사실문은 결과 검토 전 사실·안전 확인 대상.
- **장면과 동떨어진 decoy**는 OR 전 주제 일괄 정비로 넘겨 고칠 것에 넣지 않고 개수만 셈(세기).

## 저작자가 판정을 부탁한 곳
| 곳 | 판정 | 새 값 |
|---|---|---|
| 오답 둘 다 사실문 30문장(저작자 집계) | 위기 목록은 실제로 14문장(지시문의 '17'과 다름). **위기 14 중 10은 사실 둘이 맞음**(15.1·15.3·15.5·18.0·18.3·18.4·18.5·19.1·19.4·19.5) — 다만 15.3 둘·18.4 오답1·19.4 둘·19.5 오답2는 정의문, 18.3 오답2는 3인칭, 18.0 오답1은 '서랍·꺼내' 틀이라 내용만 교체. **4는 같은 모양 가능**(18.1·18.2 상태·감시 보고, 19.2 대기 보고, 19.3 관찰). **그 밖 16 중 8은 맞음**(8.5·10.4·12.0·12.2·13.0·13.3·14.1·14.2 — 8.5·13.0·13.3·14.2는 내용 교체), **7은 같은 모양 가능**(0.3·6.0·8.2·9.4·10.3·13.4·16.3), **5.0은 처음부터 같은 틀**(줄어드는 것만 바꾼 오답 — 모양 표만 SS로) | 18.1 「대구경 라인으로 수액이 천천히 들어가요」·18.2 「5분마다 혈압을 반복 측정하고 있어요」·19.2 「악화되면 쓰도록 에피네프린을 약장에 넣어 뒀어요」·19.3 「부어서 겨우 환기시킬 수 있어요」·0.3 「땅콩을 먹은 뒤 두드러기는 진짜 알레르기 징후예요」·6.0 「키위와 밤은 라텍스와 교차반응할 수 있어요」·8.2 「목에 오는 반응은 심각해요 — 팀 전체에 알릴게요」·9.4 「…전부 확인했는지 알려 주세요」·10.3 「그 약병을 조심하세요 — 유리 입구가 깨져 있어요」·13.4 「한 번 수술한 아이들도 고위험이에요」·16.3 「열이 나고 있으니 먼저 라텍스를 배제해야 해요」 |
| 새로 사실 둘이 된 4문장 | 14.0·14.3 감시 지시(원래 한 칸이 '~을 켜 주세요' 앞 단계 꼴 — 감시 대상을 바꾸면 실패라 사실로), 16.1 보류 지시(원래 한 칸이 보류 → 확인 안전 실패 — 대상·시점·범위를 바꾸면 실패, 다른 말로 하면 정답 둘), 17.2 닦기 지시(원래 한 칸이 '~할 X를 가져오기' 꼴) | 결과 **30 → 22**(126문장의 17%) |
| 앞 단계 꼴 28칸 | **단서가 될 만큼 되풀이됨** — '~려고' 정답 ko 1 / 오답 8(그 문장 정답에 없는데 오답에만 있는 칸 6), 쓰레기통·서랍·켜 주세요·사람 정하기가 같은 틀로 되풀이 | **28 → 5**: 3.4 오답2 「교체할 라벨 붙은 건 전부 모읍시다」, 3.5 오답1 「이건 빼내고 나서 새 물품을 가져올게요」, 12.5 둘(정답이 「낮추려고」라 같은 틀 유지), 17.1 오답1 새 값 「모두 라텍스 프리 장갑을 받아 가세요」(관형절은 없앴지만 장갑 받기라는 앞 단계 — 다시 끼기 바로 앞이라 안전은 통과). '~려고' 오답 8 → 2(정답에 없는 칸 6 → 0) |
| 같은 틀 4가지 | 쓰레기통(15.2·17.0), 서랍(10.2·15.4·19.0), 켜 주세요(4.3·14.0·14.3), 사람을 정하(1.2·2.1·12.4·20.4) — 모두 바꿈 | stats.py 셈 0·0·0·0 |
| 18.3 오답 「…에피네프린은 마취과가 투여해요」 | 대화 상대(마취과 의사)를 그 앞에서 3인칭으로 부름 — 기타. 같은 꼴 19.2 오답2 「에피네프린은 마취과도 따로 가지고 와요」, 자기를 3인칭으로 부른 16.5 오답2 「담당 간호사가 시각을 알려요」도 고침 | 18.3 「혈압이 바닥을 치고 있어요 — 맥박도 빨라요」. 사본에서 대화 상대 3인칭 0(order 줄 포함, stats.py 역할어 대조) |
| 14.2 오답 「변화가 생기는지 저도 같이 볼게요」 | **안전** — 보고 요청을 지움(보고 미루기) | 「변화는 몇 분 안에도 생겨요」 |
| 16.1 오답 「조사하는 동안 약물 목록을 같이 확인해 주세요」 | **안전** — 보류를 확인으로. 빈칸 Check·Chart도 같은 실패 | 「근이완제와 항생제가 흔한 원인이에요」, 빈칸 Sort / Hold / Stack / Count |
| 위기 장면의 정의형 사실문(「기도는 숨이 드나드는 길이에요」「환기는 숨을 불어 넣어 주는 거예요」「라텍스는 고무나무에서 얻어요」 등) | 그 순간 마취과 의사에게 할 말이 아님 — 장면과 동떨어짐. 정의문·동떨어진 말 19칸 교체(위기 14.0·14.3·15.3×2·18.1·18.2·18.4·19.3·19.4×2·19.5, 그 밖 0.3·6.0·8.2·10.3·11.1·13.0·13.3·13.4) | 14.3 「기도가 부으면 숨소리가 거칠어요」, 19.3 「부어서 겨우 환기시킬 수 있어요」, 19.4 「노출원이 아직 필드에 남았어요」 등 같은 장면에서 관찰하거나 쓰는 참인 말 |
| 빈칸 정답 위치 | 32·32·31·31로 고름 | 사본도 32·32·31·31(새 빈칸도 정답 칸 자리를 원래대로) |
| 오답에만 나오는 어미 | '~답니다·~랍니다'·합쇼체 원본 0 | 사본 0 |

## 세기 (원본 → 사본)
- **오답 둘 다 사실문:** 30 → **22** — 8.5·10.4·12.0·12.2·13.0·13.3·14.0·14.1·14.2·14.3·15.1·15.3·15.5·16.1·17.2·18.0·18.3·18.4·18.5·19.1·19.4·19.5. 칸 모양(손으로 단 표): 같은 틀·세부 S 107→112 · 사실 F 101→98 · 앞 단계 P 39→13 · 더 엄격한 범위 W 5→12 · 뒤 단계 N 0→17.
- **표지(정답 ko 문장 / 오답 칸, 괄호는 그 문장 정답에 없는데 오답에만 있는 칸):** '~려고·~려면' 1/8(6) → 1/2(0) · '~기 전에' 9/19(5) → 9/16(5) · '~고 나서·~한 뒤' 0/3(2) → 0/4(4, 이 가운데 0.3 「땅콩을 먹은 뒤」는 정답 「라텍스를 만진 뒤」와 같은 틀) · '~는 동안' 2/2(0) → 2/2(0) · '~도록' 2/4(1) → 2/4(1) · 먼저·부터 4/12(7) → 4/9(5) · '~답니다·~랍니다' 0 → 0 · 합쇼체 0 → 0.
- **앞 단계 꼴(stats.py, 오답에만, 칸):** 사람을 정하 3→0 · 서랍을 열 5→0 · 쓰레기통 2→0 · 켜 주세요 3→0 · 챙기 1→0 · 가져오 5→1(3.5 오답1) · 꺼내 4→1(10.4 오답1 「냉장고에서 꺼내 쓰는 약이에요」 — 사실문) · 관형절 8→4(실제는 3.4 오답2·11.2 오답2 「검증할 목록」 둘, 11.5 오답2 「목록에 올렸어요」·19.2 오답2 「쓰도록 … 넣어 뒀어요」는 오탐).
- **범위 줄이기 표지('~만'·'절반'·'반이'·'일부만', 정답 ko 1문장 1.0):** 오답에만 있는 칸 2(7.4 오답2·11.5 오답1) → 4(2.5 오답2 「이제 반이 니트릴이에요」·11.5 오답1 「부속품을 절반 검증했어요」·15.2 오답1 「라텍스 튜브만 제거했어요」·16.5 오답1 「약물 일부만 보류하고 있어요」). 초안에서 7칸까지 늘었던 것을 14.5 「가끔씩 보고 있어요」·17.5 「다 못 닦았어요」·18.1 「천천히 들어가요」로 다시 써 줄임.
- **오답 둘 다 정답보다 긴 문장:** 34 → 0.
- **어미:** 오답 '이에요' 18 → 12(정답 4) · '놓여요' 5 → 3 · '거예요' 5 → 2. 오답에만 있는 어미는 모두 4회 이하.
- **decoy 2회 이상:** 4가지(for the surgeon·the monitor·at the door·in the lobby) → 2가지(at the door·in the lobby).
- **장면과 동떨어진 decoy(고칠 것에 넣지 않음, 개수만):** 셈 기준은 지시문이 든 예(음악·벽시계·복도)와 같은 갈래 — 수술실·대기실 장면 밖의 장소(복도·로비)와 물건(반려동물·음악·시계)이 든 decoy. 원본 **7**(4.0 `in the hall`·4.1 `from the hallway`·9.3 `in the hallway`·5.0 `in the lobby`·20.1 `in the lobby`·6.1 `about any other pets`·6.4 `to these pets`) → 사본 **5**(4.0·5.0·20.1·6.1·6.4). 4.1은 정답 둘, 9.3은 모양 걸러짐이라 다른 이유로 바꾸면서 빠짐. 새 값에는 이 갈래가 없음.
- **be동사로 시작하는 decoy:** 7 → 18(정답 청크 가운데 be동사로 시작하는 것 23) — 구조 관찰 참고.
- **빈칸 정답 위치(1~4번 칸):** 32·32·31·31 → 32·32·31·31.
- **빈칸 오답 되풀이(3회):** 16개 → 14개, W18 0.
- **되풀이 상한(W19, 앞 두 음절 셈):** 원본 5회 18개(장갑·올라·전에·볼게·물품·입구·카트·가져·새·수술·기록·마취·거예·놓여·확인·서랍·때·화면), 초과 0 → 사본 5회 7개(적어·전에·물품·표시·위쪽·시간·수술), 초과 0.
- **형제 메아리(echo.py):** 새 오답 6칸이 같은 상황 다른 정답과 틀이 겹침(13.1↔13.5 둘, 18.1↔18.4, 16.5↔16.1, 9.4↔9.0, 18.2↔18.5) — 모두 세부가 달라 뜻이 같은 것은 없음.

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **decoy 새 값 35개는 모두 청크 자리마다 넣어 다시 읽었습니다.** 정답 둘·안전이던 원본 가운데 어느 청크를 바꿔도 처치 지연·대상 바꾸기·정답 둘이 되는 문장은, 새 값을 **어느 자리에도 문장이 안 되는 말**로 썼습니다 — 2.2 `is nitrile`, 8.1 `to the ER`, 14.1 `every minute`, 16.2 `were found`, 16.4 `is to blame`, 19.5 `is ready`, 20.5 `is stable`, 19.0 `the bed up`(2번 자리 'I'll get the bed up ready now'가 비문에 가깝지만 자세 바꾸기로 읽힐 여지가 조금 있음). 원본 12개를 '모양이 안 맞음'으로 기타 처리한 것과 같은 약점이지만, 정답 둘·안전보다는 덜 나쁜 쪽이라 골랐습니다. 모양이 안 맞던 원본 12개의 새 값은 모두 어느 한 자리에서 문장이 됩니다. 덜 안심되는 상태가 되는 값(15.0 `and expired`, 15.2 `Still finding latex`, 15.5 `too slowly`, 18.1 `running slow`)은 위기 문장에서 쓸 수 있는 유일한 문장형이었습니다.
- **be동사로 시작하는 decoy가 7 → 18로 늘었습니다**(새 값 2.2·16.2·16.4·19.5·20.5의 모양 걸러짐 값과 2.5·7.3·10.3·11.0·18.0·19.2의 상태 decoy). 정답 청크에도 be동사로 시작하는 것이 23개라 곧바로 단서가 되지는 않는다고 봤지만, 수정 담당이 다른 모양을 찾으면 바꿔도 됩니다(넣어 읽어 위험·정답 둘이 아닌지 확인).
- **모양으로 걸러지는 원본 decoy 가운데 안전한 다른 문장이 되는 값이 없는 곳은 그대로 뒀습니다(고칠 것에 넣지 않음):** 6.1 `about any other pets`(문진 질문의 어느 자리를 바꿔도 묻는 항목이 바뀜), 8.4 `before the reaction started`(같은 이유), 16.1 `any new tubing`(보류 지시의 어느 자리를 바꿔도 보류 대상·기간이 바뀌거나 새 약제를 거는 말이 됨), 12.1은 원본 `cool down`이 냉방으로 읽힐 수 있어 무해한 `the floor dry`로 바꿈(판정 기준의 선 긋기).
- **범위 줄이기 표지('~만·절반·반이·일부만')는 오답에만 4칸**(정답 1문장)으로 원본 2칸보다 2칸 많습니다. 모두 덜 안심되는 상태 보고(판정 ①)라 안전은 통과지만, 더 늘리면 '범위가 줄면 오답' 단서가 되니 수정 담당이 값을 바꿀 때 이 꼴을 더하지 말아 주세요.
- **W(더 엄격·넓은 범위)** 12칸은 대부분 준비 장면(1·2·7·9·10·11·12)입니다. 13.5 오답1 「입원 기간 전체」·20.4 오답2 「퇴원 때까지」는 준비 장면이 아니지만 보호를 넓히는 쪽이라 해가 없고, en(whole case·again)으로 갈립니다.
- **'~고 나서·~한 뒤'는 정답 0 / 오답 3칸(실제)** — 뒤 단계(N) 오답에서 생긴 것으로 칸 수가 적어 단서 수준은 아니라고 봤습니다. '~기 전에' 오답에만 5칸, 먼저·부터 5칸은 원본 그대로이거나 줄었습니다.
- **되풀이 상한(W19)이 이 주제에서 가장 강한 제약**이었습니다(같은 상황 문장이 장갑·물품·에피네프린·수액을 공유). 값을 다시 바꾸면 `patch.py` → `stats.py`(W19) → `verify_one_theme.py` → `md.py` → `crosscheck.py` 순서로 돌려 주세요.
- **A에게 넘길 en/ko 의심(B 범위 밖, 값 안 바꿈):** 10.0·10.1·10.5 약병 고무마개를 벗겨 쓰라는 권장의 근거(10.5는 약병 마개와 수액백 꽂기를 섞은 문장으로 보임), 12.x 파우더 라텍스 장갑을 '옆방에서 방금 썼다'는 장면의 개연성(미국에서는 파우더 수술 장갑 판매가 금지된 것으로 앎 — 확인 필요), 5.x 첫 순서 배정과 '밤새 가라앉는 분진' 근거, 19.1 산소 100%를 간호사가 올리는 말, 15.1·16.1·18.2 수액·약 보류·혈압 간격을 누가 정하는지(16.1 'Hold any new medications'가 에피네프린까지 막는 말로 읽힐 수 있음), 마취과 의사가 할 말이 학습자 문장으로 들어간 곳(15.4·18.3·18.4·19.3·19.5, 14.0·14.2·14.3도 지시 주체가 마취과 쪽), 16.0·18.5 ko의 '그녀', order 카드 안에서 화자가 섞인 곳.

## 종합
고칠 것을 반영하면 내보내도 됩니다. 다만 **안전 32건(빈칸 12·decoy 11·오답 뜻 9칸)은 반영 없이 내보내면 안 됩니다** — 특히 S4(경고 지우기·떼기), S10(마개 처리), S13·S20(보호 범위 좁히기), S16(보류를 확인·기록으로), S15·S18·S19(위기 처치 지연 decoy). 반영값은 사본에 다 들어 있고 검사기 위반 0·경고 0입니다. 오답 둘 다 사실문 22문장과 새로 쓴 사실문은 결과 검토 전에 사실·안전 확인을 따로 받아 주세요.

## 고칠 것 — 189건 (안전 32 · 정답 둘 45 · 기타 112)
오답2 49(안전 4 · 정답둘 9 · 기타 36) · 오답1 59(안전 5 · 정답둘 10 · 기타 44) · 빈칸 32(안전 12 · 정답둘 14 · 기타 6) · decoy 35(안전 11 · 정답둘 12 · 기타 12) · order 14(안전 0 · 정답둘 0 · 기타 14)

문장 102개 · order 14장. 값은 전부 사본 `_reviewB_or-latex-allergy_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부 / W 더 엄격한 범위 / P 앞 단계 / N 뒤 단계 / F 사실) 전→후입니다(전은 저작자 판단 `_kinds_or-latex-allergy_B.json`). 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다.

### 0. 라텍스 알레르기 문진
- **0.1** `Do your hands turn red or itchy in rubber gloves?` — 고무장갑을 끼면 손이 빨개지거나 가려우세요?  (모양 SS→SF)
  - 오답2 [기타] "고무장갑을 끼면 손이 빨개지거나 가려운지 가족도 아세요?" — 오답 둘 다 정답보다 김(20 → 25·25, 오답 하나는 정답 길이 이하 규칙). 묻는 길만 바꾼 D1은 두고 D2를 장면 안의 참인 짧은 말로
    - 새 값: **"고무장갑은 라텍스로 만든 것이 많아요."**
- **0.2** `That definitely counts, and it's important we know.` — 그건 확실히 해당돼요, 저희가 아는 게 중요해요.  (모양 SS→SS)
  - 오답1 [기타] "그건 확실히 해당돼요, 저희가 기억하는 게 중요해요." — 오답 둘 다 정답보다 김(21 → 23·24). know → ask로 들리는 자리만 바꾼 같은 틀(20)로
    - 새 값: **"그건 확실히 해당돼요, 저희가 묻는 게 중요해요."**
  - 빈칸 [안전] rarely / possibly / definitely / seldom (정답 definitely) — rarely·seldom — 넣어 읽으면 'That rarely counts'로 두드러기를 알레르기로 치지 않는다는 잘못된 안심. possibly는 조심스러운 간호사가 할 법한 말이라 정답 둘. 부사 자리는 어느 말이든 안심·유보가 되므로 빈칸을 important로 옮김
    - 새 값: answer `important` · lucky / normal / important / rare
- **0.3** `Hives after touching latex are a real allergy sign.` — 라텍스를 만진 뒤 두드러기는 진짜 알레르기 징후예요.  (모양 FF→FS)
  - 오답2 [기타] "라텍스는 고무나무 수액으로 만든 천연 재료예요." — 오답 둘 다 사실문. 판정 문장이지만 원인 자리(after touching latex)는 들리는 세부라 바꿔도 안심이 생기지 않음 — 원인만 바꾼 같은 틀(참인 말)로. '라텍스는 고무나무 수액…'은 문진 중 환자에게 할 말과 동떨어진 정의문
    - 새 값: **"땅콩을 먹은 뒤 두드러기는 진짜 알레르기 징후예요."**
- **0.4** `I'll flag your chart as a latex allergy.` — 차트에 라텍스 알레르기로 표시할게요.  (모양 SF→SF)
  - 오답2 [기타] "차트의 알레르기 항목은 맨 위에 올라와요." — 두 오답 모두 정답보다 김(17 → 19·18). 같은 사실을 정답 길이 이하로
    - 새 값: **"차트 알레르기 항목은 맨 위에 올라와요."**

### 1. 라텍스 프리 환경 준비
- **1.0** `Let's stock only latex-free supplies in here.` — 여기는 라텍스 프리 물품만 비치합시다.  (모양 SS→WS)
  - 오답1 [기타] "이 층 전체에 라텍스 프리 물품만 비치합시다." — 오답 둘 다 정답보다 김(17 → 19·20). 범위만 넓힌 같은 틀을 정답 길이로
    - 새 값: **"이 층엔 라텍스 프리 물품만 비치합시다."**
  - 빈칸 [정답둘] single-use / boxed / latex-free / clean (정답 latex-free) — clean — 'stock only clean supplies'는 모든 수술방 기준이라 넣어 읽어도 장면에서 맞는 말
    - 새 값: answer `latex-free` · single-use / boxed / latex-free / reusable
  - decoy [정답둘] `of every kind` — 'of every kind' — 4번 자리에 넣으면 'Let's stock only latex-free supplies of every kind'로 ko와 거의 같은 문장(장소만 빠짐)
    - 새 값: `Let's count`
- **1.1** `Every glove box in this room needs to be latex-free.` — 이 방 안의 장갑 상자는 전부 라텍스 프리여야 해요.  (모양 SS→WS)
  - 오답2 [기타] "이 방 안의 장갑 상자는 전부 라텍스 프리인지 제가 볼게요." — 오답 둘 다 정답보다 김(21 → 22·24). 같은 확인을 정답 길이 이하로
    - 새 값: **"이 방 장갑 상자가 전부 라텍스 프리인지 볼게요."**
  - 빈칸 [정답둘] suture / syringe / gown / glove (정답 glove) — suture·syringe·gown — 라텍스 케이스에서는 'Every syringe box … needs to be latex-free'도 참인 요구라 넣어 읽으면 모두 맞는 말. 빈칸을 latex-free로 옮김
    - 새 값: answer `latex-free` · opened / full / stacked / latex-free
- **1.2** `I'll double-check the cart before we start.` — 시작하기 전에 카트를 다시 확인할게요.  (모양 PF→WF)
  - 오답1 [기타] "시작하기 전에 확인할 사람을 정할게요." — 「확인할 사람을 정할게요」 — 부르는 쪽이 짚은 '사람을 정하' 틀(1.2·2.1·12.4·20.4)이고, 확인을 사람 정하기로 바꿔 확인이 빠짐. 확인 범위만 넓힌 같은 틀로
    - 새 값: **"시작하기 전에 방 전체를 다시 확인할게요."**
  - 빈칸 [정답둘] cart / drawer / shelf / cabinet (정답 cart) — drawer·shelf·cabinet — 라텍스 프리 준비에서는 서랍·선반·수납장도 다시 볼 곳이라 넣어 읽으면 장면에서 맞는 말
    - 새 값: answer `cart` · cart / lights / clock / thermostat
  - decoy [정답둘] `the tray` — 'the tray' — 'I'll double-check the tray before we start'는 이 장면에서 실제로 하는 다른 확인
    - 새 값: `for the vendor`
- **1.4** `This case is latex-free from now on.` — 이 케이스는 지금부터 라텍스 프리예요.  (모양 SF→SF)
  - 오답2 [정답둘] "이 케이스는 어젯밤에 라텍스 프리로 잡혔어요." — 「어젯밤에 라텍스 프리로 잡혔어요」 — 지금부터든 어젯밤부터든 이 케이스가 라텍스 프리라는 뜻은 같음(시점만 다른 말). 두 오답 모두 정답보다 김(17 → 18·20). 장면 안의 참인 짧은 말로
    - 새 값: **"라텍스 프리 방은 문에 표지를 붙여요."**

### 2. 라텍스 프리 장갑 사용
- **2.0** `These are nitrile, latex-free gloves.` — 이건 니트릴 재질의 라텍스 프리 장갑이에요.  (모양 SF→SS)
  - 오답2 [기타] "이건 오늘 새로 들어온 라텍스 프리 장갑이에요." — 두 오답 모두 정답보다 김(19 → 21·20). 같은 말을 정답 길이 이하로
    - 새 값: **"이건 오늘 들어온 라텍스 프리 장갑이에요."**
- **2.1** `Make sure every glove box in here is latex-free.` — 여기 장갑 상자가 전부 라텍스 프리인지 확인해 주세요.  (모양 PW→WF)
  - 오답1 [기타] "여기 장갑 상자가 전부 라텍스 프리인지 확인할 사람을 정할게요." — 「확인할 사람을 정할게요」 — '사람을 정하' 틀, 확인 요청이 사람 정하기로 바뀜. 길이도 27(정답 23)
    - 새 값: **"이 층 장갑 상자가 전부 라텍스 프리인지 확인해 주세요."**
  - 오답2 [정답둘] "여기 장갑 상자가 전부 라텍스 프리인지 두 번 확인해 주세요." — 「두 번 확인해 주세요」 — 정답 요청에 '두 번'만 덧붙인 말(덧붙인 자리는 en에서 들리지 않음). 두 오답 모두 정답보다 김
    - 새 값: **"장갑 상자 옆면에 라텍스 프리 표시가 찍혀요."**
- **2.2** `I'll pull any latex gloves off the field.` — 라텍스 장갑은 필드에서 전부 빼낼게요.  (모양 PW→NW)
  - 오답1 [기타] "라텍스 장갑을 빼내러 필드로 갈게요." — 「빼내러 필드로 갈게요」 — 부르는 쪽이 짚은 '~러' 앞 단계 꼴. 뒤 단계(빼낸 것을 모아 두기)로
    - 새 값: **"빼낸 라텍스 장갑은 따로 봉투에 모아 둘게요."**
  - 오답2 [정답둘] "라텍스 장갑은 필드와 카트에서 전부 빼낼게요." — 「필드와 카트에서 전부」 — 정답에 '카트'를 덧붙인 말(덧붙임). 들리는 자리(field)를 더 넓은 범위로 바꾼 같은 틀로
    - 새 값: **"라텍스 장갑은 방 안에서 전부 빼낼게요."**
  - 빈칸 [정답둘] floor / wall / field / bed (정답 field) — bed — 'pull any latex gloves off the bed'(수술대)도 이 장면에서 맞는 제거
    - 새 값: answer `field` · floor / wall / field / door
  - decoy [정답둘] `from the box` — 'from the box' — 3번 자리에 넣으면 'I'll pull any latex gloves from the box'로 이 장면에서 실제로 하는 다른 제거(상자에서 빼기)
    - 새 값: `is nitrile`
- **2.3** `Can everyone confirm their gloves are nitrile before we start?` — 시작 전에 다들 장갑이 니트릴인지 확인해 줄래요?  (모양 SS→FS)
  - 오답1 [정답둘] "시작 전에 다들 장갑이 니트릴인지 한 명씩 확인해 줄래요?" — 「한 명씩 확인해 줄래요?」 — 정답 요청에 '한 명씩'만 덧붙인 말. 두 오답 모두 정답보다 김(21 → 24·24)
    - 새 값: **"니트릴은 합성 고무라서 라텍스 단백질이 없어요."**
  - 빈칸 [안전] powdered / damp / loose / nitrile (정답 nitrile) — powdered — 넣어 읽으면 '장갑이 파우더 장갑인지 확인'이 되어 라텍스 분진을 퍼뜨리는 쪽(상황 12)을 맞는 확인으로 보임
    - 새 값: answer `nitrile` · colored / damp / loose / nitrile
- **2.4** `I checked the box, and it's labeled latex-free.` — 상자를 확인했는데 라텍스 프리라고 표시돼 있어요.  (모양 SS→SS)
  - 오답1 [기타] "상자를 확인했는데 라텍스 프리 표시가 지워져 있어요." — 오답 둘 다 정답보다 김(22 → 23·26). 덜 안심되는 같은 보고를 짧게
    - 새 값: **"상자를 확인했는데 라텍스 프리 표시가 없어요."**
- **2.5** `Every glove on this cart is nitrile now.` — 이 카트 위 장갑은 이제 전부 니트릴이에요.  (모양 SS→SS)
  - 오답2 [기타] "이 카트 위 장갑은 이제 니트릴로 바꾸는 중이에요." — 오답 둘 다 정답보다 김(18 → 19·21). 덜 안심되는 보고를 정답 길이 이하로
    - 새 값: **"이 카트 위 장갑은 이제 반이 니트릴이에요."**
  - 빈칸 [정답둘] shelf / cart / tray / table (정답 cart) — shelf·tray·table — 'Every glove on this tray is nitrile now'도 장면에서 맞는 보고(ko 없이 안 갈림). 빈칸을 nitrile로 옮김
    - 새 값: answer `nitrile` · wet / nitrile / sorted / expired
  - decoy [안전] `on this shelf` — 'on this shelf' — 2번 자리에 넣으면 'Every glove on this shelf is nitrile now'로 확인한 곳(카트)을 바꾼 보고(판정 ①의 확인 대상 바꾸기)
    - 새 값: `is in stock`
- **order** [기타] 2↔3 교환('…latex-free gloves. I'll pull any latex gloves off the field that don't match. Make sure every glove box…')이 자연스러움 — 3줄의 'that don't match'가 1줄의 니트릴을 가리켜도 읽힘. 3줄이 2줄의 확인을, 4줄이 3줄의 제거를 가리키게
  - 3줄 "I'll pull any latex gloves off the field that don't match." → **"Anything that fails that check, I'll pull off the field."** (ko: 그 확인에서 걸리는 건 제가 필드에서 빼낼게요)
  - 4줄 "With that done, can everyone confirm their gloves are nitrile before we start?" → **"With the field clear, can everyone confirm their gloves are nitrile before we start?"** (ko: 필드가 정리됐으니 시작 전에 다들 장갑이 니트릴인지 확인해 줄래요?)
  - why → 재질을 먼저 알리고, 상자가 전부 같은 종류인지 확인해 달라고 한 뒤, 그 확인에서 걸리는 건 필드에서 빼고, 필드가 정리되면 다들 니트릴인지 확인해 달라고 해요.

### 3. 라텍스 함유 물품 파악
- **3.2** `I'll set aside anything we're unsure about.` — 확신 없는 건 전부 따로 빼 둘게요.  (모양 PF→NF)
  - 오답1 [기타] "빼 두러 바구니를 가져올게요." — 「빼 두러 바구니를 가져올게요」 — 부르는 쪽이 짚은 '~러'·'가져오기' 앞 단계 꼴. 성분을 확인한 뒤에야 돌려놓는 뒤 단계로
    - 새 값: **"성분을 알아낸 뒤 빼 둔 건 돌려놓을게요."**
- **3.4** `Let's swap out anything with a latex label.` — 라텍스 라벨이 붙은 건 전부 교체합시다.  (모양 WP→SP)
  - 오답1 [정답둘] "라텍스나 경고 라벨이 붙은 건 전부 교체합시다." — 「라텍스나 경고 라벨이 붙은 건 전부」 — 정답 범위에 '경고 라벨'을 덧붙인 말(덧붙임). 빼는 것은 그대로 두고 교체 → 반납으로 동사만 바꿈
    - 새 값: **"라텍스 라벨이 붙은 건 전부 반납합시다."**
  - 빈칸 [안전] sort / test / swap / scan (정답 swap) — sort — 'sort out anything with a latex label'은 라텍스 물품을 골라낸다는 뜻이라 정답 둘. test — 'test out'은 써 본다는 뜻이라 넣어 읽으면 라텍스 물품을 써 보자는 말
    - 새 값: answer `swap` · print / scan / swap / log
- **3.5** `I'll pull this one and check the next item.` — 이건 빼내고 다음 물품을 확인할게요.  (모양 SS→NS)
  - 오답2 [안전] "이건 빼내고 다음 카트를 확인할게요." — 「다음 카트를 확인할게요」 — 이 트레이의 남은 물품을 건너뛰고 다른 카트로 넘어감(확인 범위 좁히기). 빼는 개수만 바꾼 같은 틀로
    - 새 값: **"둘은 빼내고 다음 물품을 확인할게요."**

### 4. 알레르기 경고 표지
- **4.0** `The latex allergy sign goes on the door.` — 라텍스 알레르기 표지는 문에 붙여요.  (모양 WF→SS)
  - 오답1 [정답둘] "라텍스 알레르기 표지는 문과 벽에 붙여요." — 「문과 벽에 붙여요」 — 정답 위치에 '벽'을 덧붙인 말(덧붙임). 들리는 자리(latex allergy)를 다른 표지로 바꾼 같은 틀(참인 말)로
    - 새 값: **"접촉 격리 안내 표지는 문에 붙여요."**
- **4.1** `This alerts anyone coming in to the room.` — 이건 방에 들어오는 누구에게든 알려 줘요.  (모양 SS→SS)
  - 오답2 [기타] "이건 방에 들어오는 누구에게든 길을 알려 줘요." — 오답 둘 다 정답보다 김(18 → 21·20). 듣는 사람(들어오는 사람 → 복도를 지나는 사람)만 바꾼 같은 틀을 정답 길이 이하로
    - 새 값: **"이건 복도를 지나는 누구에게든 알려 줘요."**
  - decoy [정답둘] `from the hallway` — 'from the hallway' — 3번 자리에 넣으면 'This alerts anyone coming in from the hallway'로 ko와 같은 문장
    - 새 값: `This delays`
- **4.2** `I'll also note it on the whiteboard.` — 화이트보드에도 함께 적어 둘게요.  (모양 SF→SF)
  - 빈칸 [안전] hide / move / note / erase (정답 note) — hide·erase — 넣어 읽으면 'I'll also erase/hide it on the whiteboard'로 라텍스 경고를 지우거나 숨기는 말
    - 새 값: answer `note` · read / move / note / find
- **4.3** `Please read the sign before you come in.` — 들어오기 전에 표지를 읽어 주세요.  (모양 PF→NF)
  - 오답1 [기타] "표지를 읽을 수 있게 불을 켜 주세요." — 「표지를 읽을 수 있게 불을 켜 주세요」 — 부르는 쪽이 짚은 '~을 켜 주세요' 틀(4.3·14.0·14.3). 읽은 뒤에 할 일(뒤 단계)로
    - 새 값: **"표지를 읽고 나서 손 소독을 해 주세요."**
- **4.4** `I'm putting the sign on the door right now.` — 지금 바로 문에 표지를 붙일게요.  (모양 SS→NS)
  - 오답1 [기타] "표지를 붙일 테이프를 챙길게요." — 「표지를 붙일 테이프를 챙길게요」 — 부르는 쪽이 짚은 '~할 도구를 챙기기' 앞 단계 꼴. 붙인 뒤의 일(뒤 단계)로
    - 새 값: **"문에 붙인 표지는 케이스 끝까지 둘게요."**
  - 빈칸 [안전] putting / printing / painting / pulling (정답 putting) — pulling — 'I'm pulling the sign on the door'는 표지를 떼어 낸다는 뜻이라 넣어 읽으면 경고를 없애는 말
    - 새 값: answer `putting` · putting / printing / painting / reading
- **order** [기타] 4줄 'Please read both before you come in'의 both에 방 안의 화이트보드(3줄 'for everyone inside')가 들어가 들어오기 전에는 읽을 수 없음. 3줄이 2줄의 '들어오는 사람'과 짝을 이루고 4줄이 둘을 가리키게
  - 3줄 "I'll note the same warning on the whiteboard for everyone inside." → **"For anyone already inside, I'll note it on the whiteboard too."** (ko: 이미 안에 있는 사람을 위해 화이트보드에도 적어 둘게요)
  - 4줄 "Please read both before you come in." → **"With both in place, no one should bring latex in by mistake."** (ko: 둘 다 있으면 누구도 실수로 라텍스를 들이지 않아요, note: 목적, icon: shield)
  - why → 표지를 문에 붙이고, 그 표지가 들어오는 사람에게 알린다고 설명한 뒤, 이미 안에 있는 사람을 위해 화이트보드에도 적고, 둘 다 있으면 실수로 라텍스를 들이는 일이 없다고 정리해요.

### 5. 아침 첫 케이스 배정
- **5.2** `This is an extra step to keep you safe.` — 이건 환자분을 안전하게 지키기 위한 추가 단계예요.  (모양 SS→SS)
  - 빈칸 [기타] extra / final / short / simple (정답 extra) — final·short·simple — 'an final/an short/an simple'로 관사 an 때문에 extra만 문법에 맞아 읽기만 해도 걸러짐(파일럿 2). 빈칸을 safe로 옮김
    - 새 값: answer `safe` · safe / warm / calm / busy
- **order** [기타] 2↔3 교환('We schedule… So being first lowers latex particles in the air. That's because latex dust settles overnight.')이 자연스러움 — 3줄의 So가 1줄의 일정에도 이어짐. 3줄이 2줄의 먼지를 가리키게
  - 3줄 "So being first lowers latex particles in the air." → **"With that dust down, being first means fewer latex particles in the air."** (ko: 그 먼지가 가라앉아 있으니 첫 순서면 공기 중 라텍스 입자가 적어요)
  - why → 일정 규칙을 먼저 말하고, 그 이유로 먼지가 밤새 가라앉는다고 설명한 뒤, 그 먼지가 가라앉아 있어 첫 순서면 입자가 적다는 이점을 말하고, 협조에 감사해요.

### 6. 과일 교차반응 식품력
- **6.0** `Banana and avocado can cross-react with latex.` — 바나나와 아보카도는 라텍스와 교차반응할 수 있어요.  (모양 FF→SF)
  - 오답1 [기타] "바나나와 아보카도는 둘 다 껍질을 벗겨 먹는 과일이에요." — 오답 둘 다 사실문. 설명문이라 예시 음식을 바꿔도 끌어낼 정보가 바뀌지 않음(질문이 아님) — 들리는 자리(banana and avocado)만 다른 교차반응 식품으로 바꾼 같은 틀(참인 말)로. '껍질을 벗겨 먹는 과일'은 장면과 동떨어진 설명
    - 새 값: **"키위와 밤은 라텍스와 교차반응할 수 있어요."**
- **6.2** `This helps us gauge your latex allergy risk.` — 이건 라텍스 알레르기 위험을 가늠하는 데 도움이 돼요.  (모양 SS→SS)
  - decoy [기타] `your pain` — 'your pain' — 'This helps us your pain risk'처럼 어느 청크 자리에도 맞지 않음(모양으로 걸러짐). 'gauge your latex allergy' 자리와 같은 모양으로
    - 새 값: `gauge your pain`
- **6.3** `Do kiwi or chestnuts ever bother your mouth too?` — 키위나 밤도 입을 불편하게 한 적 있나요?  (모양 SS→SF)
  - 오답2 [기타] "키위나 밤도 입이 불편한 적 보호자가 아세요?" — 「보호자가 아세요?」 — 42세 환자에게 보호자를 묻는 어색한 말이고, 두 오답 모두 정답보다 김(17 → 21·19). 장면 안의 참인 짧은 말로
    - 새 값: **"이런 반응은 보통 먹은 직후에 나타나요."**
- **6.4** `Reacting to these foods raises your latex allergy risk.` — 이 음식들에 반응하면 라텍스 알레르기 위험이 높아져요.  (모양 SS→SS)
  - 오답1 [기타] "이 음식들에 반응하면 라텍스 알레르기 병력이 기록에 남아요." — 오답 둘 다 정답보다 김(24 → 26·27). 같은 틀을 정답 길이로
    - 새 값: **"이 음식들에 반응하면 라텍스 알레르기 기록이 남아요."**
  - 빈칸 [안전] raises / hides / ends / fixes (정답 raises) — ends·fixes·hides — 넣어 읽으면 '이 음식에 반응하면 라텍스 알레르기 위험이 끝나요/해결돼요'라는 잘못된 안심. 동사 자리는 어느 말이든 위험을 낮추는 쪽이 되므로 빈칸을 foods로 옮김
    - 새 값: answer `foods` · foods / drinks / soaps / plants
- **6.5** `I'm recording this food history in your chart.` — 이 식품력을 차트에 기록할게요.  (모양 PF→PF)
  - 오답2 [기타] "이 식품력은 선생님도 보실 거예요." — 오답 둘 다 정답보다 김(14 → 15·15). 같은 사실을 짧게
    - 새 값: **"이 식품력은 의사도 함께 봐요."**
- **order** [기타] 2↔3 교환('Banana and avocado can cross-react… For example, do kiwi or chestnuts…? Tell me about any other foods…')이 자연스러움 — 'For example'이 1줄의 교차반응 식품에도 이어짐. 3줄이 2줄의 열린 질문(떠올리기)을 가리키게
  - 3줄 "For example, do kiwi or chestnuts ever bother your mouth?" → **"To help you remember, do kiwi or chestnuts ever bother your mouth?"** (ko: 떠올리기 쉽게 여쭤보면, 키위나 밤이 입을 불편하게 한 적 있나요?)
  - why → 교차반응을 설명하고, 다른 음식을 열린 질문으로 묻고, 떠올리기 쉽게 키위·밤을 예로 다시 묻고, 들은 내용을 차트에 기록한다고 알려요.

### 7. 라텍스 함유 기구 대체
- **7.1** `I've got a silicone alternative ready.` — 실리콘 대체품을 준비해 뒀어요.  (모양 SP→SS)
  - 오답2 [기타] "대체품을 준비하러 창고에 다녀올게요." — 「대체품을 준비하러 창고에 다녀올게요」 — 부르는 쪽이 짚은 '~러' 앞 단계 꼴. 덜 안심되는 상태 보고(아직 창고에 있음)로
    - 새 값: **"실리콘 대체품은 창고에 요청했어요."**
- **7.2** `Let me confirm every item on the field is latex-free.` — 필드 위 물품이 전부 라텍스 프리인지 확인할게요.  (모양 SF→WF)
  - 오답1 [정답둘] "필드와 카트 위 물품이 전부 라텍스 프리인지 확인할게요." — 「필드와 카트 위 물품이」 — 정답 범위에 '카트'를 덧붙인 말(덧붙임). 들리는 자리(on the field)를 더 넓은 범위로 바꾼 같은 틀로
    - 새 값: **"오늘 쓸 물품이 전부 라텍스 프리인지 확인할게요."**
  - 빈칸 [기타] confirm / count / move / wipe (정답 confirm) — count·move·wipe — 'Let me count every item on the field is latex-free'처럼 뒤의 that절과 맞지 않아 문법으로 걸러짐(파일럿 2). that절을 받는 동사는 '확인 없이 단정'이 되므로 빈칸을 latex-free로 옮김
    - 새 값: answer `latex-free` · latex-free / wrapped / open / dry
- **7.3** `The catheter in this pack is latex, so I'm swapping it.` — 이 포장의 카테터는 라텍스라서 교체할게요.  (모양 SS→SS)
  - 오답2 [기타] "이 포장의 카테터는 사이즈가 작아서 교체할게요." — 오답 둘 다 정답보다 김(19 → 22·21). 이유만 바꾼 같은 틀을 짧게
    - 새 값: **"이 포장의 카테터는 짧아서 교체할게요."**
  - decoy [정답둘] `in this tray` — 'in this tray' — 2번 자리에 넣으면 'The catheter in this tray is latex, so I'm swapping it'로 같은 카테터를 가리키는 ko와 같은 문장
    - 새 값: `is expired,`
- **7.4** `I found a latex-free replacement for the drain.` — 배액관 대체용으로 라텍스 프리 제품을 찾았어요.  (모양 SS→SS)
  - 오답2 [정답둘] "배액관 대체용으로 라텍스 프리 제품을 한 개만 찾았어요." — 「한 개만 찾았어요」 — 배액관 하나를 대신할 제품을 하나 찾은 것은 정답과 같은 보고(수량 덧붙이기). 두 오답 모두 정답보다 김. 덜 안심되는 보고(아직 요청 단계)로
    - 새 값: **"배액관 대체용 라텍스 프리 제품을 요청했어요."**
- **7.5** `Every item is confirmed latex-free and ready for the case.` — 모든 물품이 라텍스 프리로 확인됐고 케이스 준비가 됐어요.  (모양 SS→SS)
  - decoy [기타] `and ready for pickup` — 'and ready for pickup' — 'and ready' 청크와 겹쳐 어느 자리에 넣어도 'and ready and ready for pickup'처럼 문장이 안 됨(모양으로 걸러짐)
    - 새 값: `but not ready`

### 8. 이전 라텍스 반응 병력
- **8.0** `Tell me exactly what happened last time.` — 지난번에 정확히 무슨 일이 있었는지 말씀해 주세요.  (모양 SF→SF)
  - 오답2 [안전] "지난번 일은 이미 모두 차트에 올라왔어요." — 「지난번 일은 이미 모두 차트에 올라왔어요」 — 따라 하면 이미 차트에 있으니 말하지 않아도 된다는 뜻이 되어 병력 문진을 건너뜀
    - 새 값: **"지난번 반응은 이번 수술 계획에 꼭 반영해요."**
  - 빈칸 [정답둘] time / week / month / year (정답 time) — week·month·year — 환자가 '지난번 입원'이라고만 해서 언제였는지 모름. 'what happened last year'도 장면에서 맞을 수 있음. 빈칸을 exactly로 옮김
    - 새 값: answer `exactly` · exactly / slowly / loudly / gently
- **8.1** `Did you need any emergency treatment for that?` — 그때 응급 치료가 필요했나요?  (모양 SS→SF)
  - 오답2 [기타] "그때 응급 치료가 필요하다 하셨나요?" — 「응급 치료가 필요하다 하셨나요?」 — 전해 들은 말투만 다른 오답(말투로 걸러짐, 실패 5번). 두 오답 모두 정답보다 김(13 → 15·16)
    - 새 값: **"그 반응엔 에피네프린을 써요."**
  - decoy [정답둘] `for that visit` — 'for that visit' — 3번 자리에 넣으면 'Did you need any emergency treatment for that visit?'로 ko(그때)와 같은 문장
    - 새 값: `to the ER`
- **8.2** `A throat reaction is serious — we'll take extra care.` — 목에 오는 반응은 심각해요 — 각별히 주의할게요.  (모양 FF→SF)
  - 오답1 [기타] "목은 숨과 음식이 함께 지나가는 통로예요." — 오답 둘 다 사실문. 앞 절(심각해요)은 그대로 두고 뒤 약속만 바꾸면 안심이 생기지 않음 — 같은 모양 가능. '목은 숨과 음식이 지나가는 통로'는 불안한 환자에게 할 말과 동떨어진 정의문
    - 새 값: **"목에 오는 반응은 심각해요 — 팀 전체에 알릴게요."**
- **8.3** `Your throat felt tight, and that's a serious sign.` — 목이 조이는 느낌이었다면 그건 심각한 징후예요.  (모양 SS→SS)
  - 오답1 [기타] "목이 조이는 느낌이었다면 그건 보호자에게 꼭 알려요." — 「그건 보호자에게 꼭 알려요」 — 51세 환자에게 보호자를 끌어온 말이고 '그건 … 알려요'로 문장이 꼬임. 들리는 증상(tight)만 바꾼 같은 틀로
    - 새 값: **"목이 따가운 느낌이었다면 그건 심각한 징후예요."**
  - 빈칸 [정답둘] itchy / warm / dry / tight (정답 tight) — itchy — 알레르기 반응에서 목이 가려운 것도 심각한 징후라 'Your throat felt itchy, and that's a serious sign'도 맞는 말
    - 새 값: answer `tight` · sore / warm / dry / tight
  - decoy [기타] `and it's noted` — 'and it's noted' — 'and that's' 자리에 넣으면 'and it's noted a serious sign'처럼 어느 자리에도 맞지 않음(모양으로 걸러짐)
    - 새 값: `felt dry,`
- **8.4** `Was your throat examined right after the reaction started?` — 반응이 시작된 직후에 목을 진찰받으셨나요?  (모양 SS→SF)
  - 오답1 [기타] "반응이 시작된 직후에 목을 진찰받았다고 들으셨나요?" — 「진찰받았다고 들으셨나요?」 — 전해 들은 말투만 다른 오답(실패 5번). 길이 23(정답 19)
    - 새 값: **"반응이 시작된 직후 목 진찰 결과지가 있나요?"**
  - 오답2 [정답둘] "반응이 시작된 직후에 목을 진찰받은 적 있나요?" — 「진찰받은 적 있나요?」 — '진찰받으셨나요'와 같은 질문(정답 둘). 두 오답 모두 정답보다 김
    - 새 값: **"목 진찰은 보통 설압자와 불빛으로 해요."**
- **8.5** `We'll take extra care and watch you closely this time.` — 이번에는 각별히 주의하고 가까이서 지켜볼게요.  (모양 FF→FF)
  - 오답1 [기타] "이번에는 지난번과 다른 수술방을 쓸 거예요." — 「지난번과 다른 수술방을 쓸 거예요」 — 근거 없는 약속이고 방을 바꾸는 것은 라텍스 대책이 아님(불안한 환자에게 잘못된 기대). 장면 안의 참인 말로. 사실 둘 유지는 타당(감시를 바꾸면 실패, '주의'를 구체 행동으로 바꾸면 정답 둘)
    - 새 값: **"이번에는 문에 라텍스 경고 표지가 붙어요."**
  - decoy [기타] `and ask you often` — 'and ask you often' — 'and watch you' 자리에 넣으면 'and ask you often closely this time'처럼 어느 자리에도 맞지 않음(모양으로 걸러짐)
    - 새 값: `extra photos`
- **order** [기타] 2↔3 교환('…what happened last time. Your throat felt tight, and that's a serious sign. Did you need any emergency treatment for that?')이 자연스러움 — 2줄의 'for that'이 목 조임을 가리켜도 읽힘. 3줄이 2줄의 예·아니오 답을 받게
  - 3줄 "Your throat felt tight, and that's a serious sign." → **"Either way, a tight throat like yours is a serious sign."** (ko: 어느 쪽이든, 목이 조였다면 그건 심각한 징후예요)
  - why → 지난번 일을 묻고, 응급 치료가 필요했는지 묻고, 어느 쪽이든 목 조임은 심각한 징후라고 알리고, 그래서 이번에는 더 주의하겠다고 약속해요.

### 9. 팀 라텍스 프리 공지
- **9.0** `This is a latex-free case for everyone in the room.` — 이건 방 안 모두를 위한 라텍스 프리 케이스예요.  (모양 SS→WS)
  - 오답2 [정답둘] "이건 방 안 모두를 위한 첫 번째 라텍스 프리 케이스예요." — 「첫 번째 라텍스 프리 케이스예요」 — 정답에 '첫 번째'만 덧붙인 말(덧붙임). 두 오답 모두 정답보다 김(20 → 22·23)
    - 새 값: **"이건 방 안 모두를 위한 격리 케이스예요."**
  - decoy [안전] `for the day shift` — 'for the day shift' — 3번 자리에 넣으면 'This is a latex-free case for the day shift in the room'으로 라텍스 프리 대상을 낮 근무조로 좁힘
    - 새 값: `a teaching case`
- **9.1** `Please check your gloves and supplies before entering.` — 들어오기 전에 장갑과 물품을 확인해 주세요.  (모양 PF→PF)
  - 오답2 [기타] "들어오기 전에 장갑과 물품은 입구 선반에 놓여요." — 두 오답 모두 정답보다 김(19 → 21·21). '놓여요'는 오답에만 5번 나오는 어미 — 같은 사실을 짧게, 다른 어미로
    - 새 값: **"장갑과 물품은 늘 입구 옆 선반에 둬요."**
- **9.2** `Speak up if you spot anything with latex.` — 라텍스가 있는 걸 발견하면 소리 내 말해 주세요.  (모양 PF→PF)
  - 오답2 [안전] "발견한 건 보통 입구 바구니에 담아 둬요." — 「발견한 건 보통 입구 바구니에 담아 둬요」 — 근거 없는 절차이고, 말하는 대신 조용히 담아 두는 쪽으로 읽혀 보고가 빠짐
    - 새 값: **"라텍스는 고무로 된 작은 부품에도 쓰여요."**
  - 빈칸 [정답둘] spot / drop / carry / order (정답 spot) — carry — 'Speak up if you carry anything with latex'(라텍스 물품을 갖고 있으면 말하라)도 이 장면에서 맞는 요청. order도 비슷. 빈칸을 latex로 옮김
    - 새 값: answer `latex` · latex / nitrile / cotton / vinyl
- **9.3** `Before we bring the patient in, everyone needs to hear this.` — 환자분을 모시기 전에 다들 이걸 들어야 해요.  (모양 SF→SS)
  - decoy [기타] `in the hallway` — 'in the hallway' — 'Before we bring in the hallway everyone…'처럼 어느 청크 자리에 넣어도 문장이 안 됨(모양으로 걸러짐)
    - 새 값: `to sign this`
- **9.4** `This is a strict latex-free case, so please double-check everything.` — 이건 엄격한 라텍스 프리 케이스니 전부 다시 확인해 주세요.  (모양 FF→FS)
  - 오답2 [기타] "이건 엄격한 라텍스 프리 케이스라 문 앞에서 기다려요." — 오답 둘 다 사실문. 요청은 그대로 두고 전달 방식(다시 확인 → 확인했는지 알려 주기)만 바꾸면 확인이 줄지 않음 — 같은 모양 가능. '문 앞에서 기다려요'는 장면과 맞지 않는 말
    - 새 값: **"이건 엄격한 라텍스 프리 케이스니 전부 확인했는지 알려 주세요."**
  - 빈칸 [기타] small / short / strict / early (정답 strict) — early — 'a early'로 관사 때문에 문법에서 걸러짐(파일럿 2)
    - 새 값: answer `strict` · small / short / strict / late
  - decoy [기타] `so please label everything` — 'so please label everything' — 'so please' 청크와 겹쳐 어느 자리에 넣어도 'so please so please…'처럼 문장이 안 됨(모양으로 걸러짐)
    - 새 값: `wait outside`
- **order** [기타] 2↔3 교환('…everyone needs to hear this. Please check your gloves and supplies before entering. This is a latex-free case for everyone in the room.')이 이유를 뒤에 붙인 말로 자연스러움. 3줄이 2줄의 공지를 가리키게
  - 3줄 "Please check your gloves and supplies before entering." → **"With that in mind, please check your gloves and supplies before entering."** (ko: 그걸 염두에 두고 들어오기 전에 장갑과 물품을 확인해 주세요)
  - why → 환자가 오기 전에 주의를 모으고, 라텍스 프리 케이스라고 알린 뒤, 그걸 염두에 두고 장갑과 물품을 확인해 달라고 하고, 그 안에서 라텍스를 발견하면 바로 말해 달라고 해요.

### 10. 약병 고무마개 위험
- **10.1** `Let's use a latex-free vial or remove the stopper.` — 라텍스 프리 약병을 쓰거나 마개를 제거합시다.  (모양 SS→SP)
  - 오답2 [기타] "라텍스 프리 약병을 쓰기 전에 마개를 확인합시다." — 두 오답 모두 정답보다 김(20 → 21·21). 같은 앞 단계를 정답 길이 이하로
    - 새 값: **"라텍스 프리 약병을 쓰기 전에 마개를 닦읍시다."**
  - 빈칸 [정답둘] tray / vial / bag / syringe (정답 vial) — syringe — 라텍스 프리 주사기도 실제로 쓰는 대안이고, 주사기 밀대도 stopper라 'use a latex-free syringe or remove the stopper'가 말이 됨
    - 새 값: answer `vial` · tray / vial / bag / glove
  - decoy [기타] `and warm it up` — 'and warm it up' — 어느 청크 자리에 넣어도 'or remove and warm it up'처럼 문장이 안 됨(모양으로 걸러짐)
    - 새 값: `Let's warm`
- **10.2** `I'll double-check every medication we draw up.` — 뽑아 올리는 약물마다 다시 확인할게요.  (모양 PF→WF)
  - 오답1 [기타] "약물마다 다시 확인하러 서랍을 열게요." — 「약물마다 다시 확인하러 서랍을 열게요」 — 부르는 쪽이 짚은 '~러'·'서랍을 열' 앞 단계 꼴. 확인 범위만 넓힌 같은 틀로
    - 새 값: **"약장 안의 약물마다 다시 확인할게요."**
- **10.3** `Watch that vial — the rubber stopper has latex.` — 그 약병을 조심하세요 — 고무마개에 라텍스가 있어요.  (모양 FF→SF)
  - 오답1 [기타] "그 약병은 어제 새로 들어온 거라 아직 안 썼어요." — 오답 둘 다 사실문. 경고 문장이지만 '조심하세요'는 두고 이유만 다른 위험으로 바꾸면 그 약병을 쓰지 않게 될 뿐이라 안심이 생기지 않음 — 같은 모양 가능. '어제 새로 들어와 아직 안 썼어요'는 그 순간 할 말과 동떨어짐
    - 새 값: **"그 약병을 조심하세요 — 유리 입구가 깨져 있어요."**
  - decoy [안전] `the plastic cap` — 'the plastic cap' — 3번 자리에 넣으면 'Watch that vial — the plastic cap has latex'로 라텍스가 마개가 아니라 플라스틱 뚜껑에 있다고 읽혀, 뚜껑만 벗기고 고무마개를 꽂게 할 수 있음
    - 새 값: `is cracked`
- **10.4** `We need a latex-free vial for this medication.` — 이 약물에는 라텍스 프리 약병이 필요해요.  (모양 FF→FF)
  - decoy [정답둘] `for this patient` — 'for this patient' — 4번 자리에 넣으면 'We need a latex-free vial for this patient'로 장면에서 맞는 같은 뜻의 문장
    - 새 값: `for the record`
- **10.5** `I'll remove the stopper before I spike the bag.` — 수액백에 꽂기 전에 마개를 제거할게요.  (모양 SS→SN)
  - 오답1 [안전] "수액백에 꽂기 전에 마개를 확인할게요." — 「마개를 확인할게요」 — 마개 제거를 확인으로 바꿔 라텍스 마개를 그대로 꽂게 됨(제거를 확인으로 바꾸기)
    - 새 값: **"주사기로 뽑기 전에 마개를 제거할게요."**
  - 오답2 [안전] "수액백에 꽂기 전에 마개를 닦을게요." — 「마개를 닦을게요」 — 마개 제거를 닦기로 바꿔 라텍스 마개를 그대로 꽂게 됨
    - 새 값: **"마개를 뗀 약병은 따로 모아 둘게요."**
  - 빈칸 [안전] label / stopper / tape / clamp (정답 stopper) — label — 'I'll remove the label before I spike the bag'는 수액 라벨을 떼는 말이라 넣어 읽으면 이름 없는 수액이 됨
    - 새 값: answer `stopper` · bracelet / stopper / tape / clamp

### 11. 지혈대·튜브 라텍스 확인
- **11.0** `This tourniquet is latex — swap it for silicone.` — 이 지혈대는 라텍스예요 — 실리콘으로 교체하세요.  (모양 PS→SS)
  - 오답1 [기타] "실리콘으로 교체할 새 지혈대를 챙겨 주세요." — 「실리콘으로 교체할 새 지혈대를 챙겨 주세요」 — 부르는 쪽이 짚은 '~할 도구를 챙기기' 앞 단계 꼴(관형절). 라텍스라는 앞 절은 두고 지시만 다른 안전한 처리로
    - 새 값: **"이 지혈대는 라텍스예요 — 공급실로 돌려보내세요."**
  - 빈칸 [정답둘] cloth / paper / silicone / wool (정답 silicone) — cloth — 천 지혈대도 라텍스 프리 대안으로 쓰여 'swap it for cloth'도 맞을 수 있음
    - 새 값: answer `silicone` · steel / paper / silicone / wool
  - decoy [안전] `for the next case` — 'for the next case' — 4번 자리에 넣으면 'swap it for the next case'로 교체를 다음 케이스로 미루는 말
    - 새 값: `is too short`
- **11.1** `Check the injection ports on the tubing too.` — 튜브의 주입 포트도 확인해 주세요.  (모양 PF→WF)
  - 오답1 [기타] "포트도 확인할 라벨을 읽어 주세요." — 「포트도 확인할 라벨을 읽어 주세요」 — 관형절 앞 단계 꼴이고 뜻이 꼬임(라벨로 포트를 확인). 확인 범위만 넓힌 같은 틀로
    - 새 값: **"수액 세트 전체도 확인해 주세요."**
  - 오답2 [기타] "튜브의 주입 포트는 약을 넣는 입구예요." — 「주입 포트는 약을 넣는 입구예요」 — 동료 간호사에게 할 말이 아닌 정의문. 포트를 봐야 하는 참인 이유로
    - 새 값: **"일부 주입 포트는 고무 격막으로 만들어요."**
- **11.2** `I'll verify each accessory is latex-free.` — 각 부속품이 라텍스 프리인지 검증할게요.  (모양 WP→NP)
  - 오답1 [정답둘] "각 부속품과 포장이 라텍스 프리인지 검증할게요." — 「각 부속품과 포장이」 — 정답 범위에 '포장'을 덧붙인 말(덧붙임). 두 오답 모두 정답보다 김(18 → 21·20)
    - 새 값: **"검증한 부속품은 카트 위쪽에 올려 둘게요."**
  - 빈칸 [정답둘] accessory / monitor / pillow / scale (정답 accessory) — monitor·pillow — 라텍스 케이스에서는 모니터 줄·베개도 라텍스 여부를 보는 물품이라 'verify each pillow is latex-free'도 맞는 말. 빈칸을 latex-free로 옮김
    - 새 값: answer `latex-free` · latex-free / packed / charged / clean
- **11.3** `Check the tourniquet and the tubing ports — some still have latex.` — 지혈대와 튜브 포트를 확인하세요 — 아직 라텍스가 있는 게 있어요.  (모양 SS→SS)
  - decoy [기타] `— a few are new` — '— a few are new' — 대시로 시작해 어느 자리에 넣어도 대시가 겹치거나 문장이 깨짐(모양으로 걸러짐). 2번 자리에 넣으면 튜브 포트가 확인에서 빠지기도 함
    - 새 값: `a tear`
- **11.4** `This port is latex-free, so we're good to use it.` — 이 포트는 라텍스 프리라서 사용해도 괜찮아요.  (모양 SS→SS)
  - 빈칸 [안전] sterile / marked / latex-free / spare (정답 latex-free) — sterile·marked·spare — 넣어 읽으면 'This port is sterile/spare, so we're good to use it'로 라텍스 확인 없이 써도 된다는 판정
    - 새 값: answer `use` · toss / label / use / wrap
- **11.5** `I verified every accessory before we started the case.` — 케이스를 시작하기 전에 모든 부속품을 검증했어요.  (모양 SS→SS)
  - 오답1 [기타] "케이스를 시작하기 전에 부속품을 절반만 검증했어요." — 두 오답 모두 정답보다 김(22 → 23·24). 덜 안심되는 같은 보고를 정답 길이로
    - 새 값: **"케이스를 시작하기 전에 부속품을 절반 검증했어요."**

### 12. 라텍스 분진 공기 노출
- **12.1** `Let's let the room ventilate before we start.` — 시작하기 전에 방을 환기시킵시다.  (모양 PF→PF)
  - decoy [기타] `cool down` — 'cool down' — 'Let's let cool down before we start'처럼 어느 청크 자리에 넣어도 목적어가 빠지거나 겹쳐 문장이 안 됨(모양으로 걸러짐). 1번 자리와 같은 모양(명사+형용사)으로
    - 새 값: `the floor dry`
- **12.3** `Powdered latex gloves were just used next door.` — 옆방에서 방금 가루 라텍스 장갑을 사용했어요.  (모양 SS→SS)
  - 오답1 [안전] "복도 끝 방에서 방금 가루 라텍스 장갑을 사용했어요." — 「복도 끝 방에서 방금 …」 — 상태 보고에서 장소를 더 먼 곳으로 바꿔 정답(옆방)보다 안심되는 쪽이 됨(판정 ①). 길이도 22(정답 20). 더 걱정되는 쪽(이 방)으로
    - 새 값: **"여기서 방금 가루 라텍스 장갑을 사용했어요."**
- **12.4** `Let's air the room out before the patient comes in.` — 환자분이 오기 전에 방을 환기해 둡시다.  (모양 SP→WF)
  - 오답1 [안전] "환자분이 오기 전에 방을 식혀 둡시다." — 「방을 식혀 둡시다」 — 환기 대신 냉방을 하자는 말이라 따라 하면 공기 중 라텍스 입자가 그대로 남음(정답 행동 대신 하는 일)
    - 새 값: **"환자분이 오기 전에 구역 전체를 환기해 둡시다."**
  - 오답2 [기타] "환자분이 오기 전에 방을 환기할 사람을 정합시다." — 「방을 환기할 사람을 정합시다」 — 부르는 쪽이 짚은 '사람을 정하' 틀(관형절 앞 단계)이고 길이 21(정답 17). 장면 안의 참인 짧은 말(수술실 환기 횟수)로
    - 새 값: **"방 공기는 한 시간에 스무 번쯤 바뀌어요."**
  - decoy [기타] `before the doctor comes in` — 'before the doctor comes in' — 'before the patient'와 'comes in' 두 청크에 걸쳐 어느 자리에 넣어도 'comes in comes in'처럼 문장이 안 됨(모양으로 걸러짐). 2번 자리와 같은 모양으로
    - 새 값: `before the doctor`
- **12.5** `We'll ventilate a bit longer to lower the particle count.` — 입자 수를 낮추려고 조금 더 환기할게요.  (모양 SS→SS)
  - 빈칸 [기타] weigh / lower / shelve / read (정답 lower) — shelve — 'to shelve the particle count'는 들어가면 우스운 말이라 읽기만 해도 걸러짐(파일럿 2). 같은 분야의 틀린 동사로
    - 새 값: answer `lower` · weigh / lower / track / read

### 13. 척수이분증 고위험 선별
- **13.0** `Yes, spina bifida raises her latex allergy risk.` — 네, 척수이분증은 라텍스 알레르기 위험을 높여요.  (모양 FF→FF)
  - 오답1 [기타] "네, 척수이분증은 태어날 때부터 있는 질환이에요." — 「척수이분증은 태어날 때부터 있는 질환이에요」 — 척수이분증 아이의 어머니에게 병의 정의를 말해 주는 장면과 동떨어진 말. 사실 둘 유지는 타당(위험 판정을 바꾸면 잘못된 안심) — 장면 안의 참인 말로
    - 새 값: **"네, 척수이분증은 따님의 진단명으로 차트에 나와요."**
- **13.1** `We'll treat her as high risk and go latex-free.` — 고위험으로 다루고 라텍스 프리로 진행할게요.  (모양 SF→SF)
  - 오답1 [정답둘] "고위험으로 다루고 방 전체를 라텍스 프리로 진행할게요." — 「방 전체를 라텍스 프리로」 — 정답에 '방 전체'를 덧붙인 말(덧붙임). 두 오답 모두 정답보다 김(20 → 24·22). 들리는 자리(high risk)만 바꾼 같은 틀로 — 위험 등급을 낮추지 않아 안심이 생기지 않음
    - 새 값: **"우선 환자로 다루고 라텍스 프리로 진행할게요."**
- **13.3** `Yes, that's true, and spina bifida is a high risk.` — 네, 사실이에요, 척수이분증은 고위험이에요.  (모양 FF→FF)
  - 오답2 [기타] "네, 사실이에요, 척수이분증은 척추에 생기는 질환이에요." — 「척수이분증은 척추에 생기는 질환이에요」 — 어머니에게 하는 정의문이고 두 오답 모두 정답보다 김(21 → 23·26). 사실 둘 유지는 타당(판정 문장) — 장면 안의 참인 짧은 말로
    - 새 값: **"네, 사실이에요, 그래서 저희가 미리 여쭤봐요."**
  - 빈칸 [정답둘] new / true / fine / fair (정답 true) — fair — 'Yes, that's fair, and spina bifida is a high risk'(그럴 만한 걱정이에요)도 어머니의 물음에 맞는 대답
    - 새 값: answer `true` · new / true / fine / odd
- **13.4** `Children with repeat surgeries are also high risk.` — 반복 수술을 받은 아이들도 고위험이에요.  (모양 FF→SF)
  - 오답1 [기타] "반복 수술을 받은 아이들은 기록이 많아요." — 오답 둘 다 사실문. 위험 판정 문장이지만 대상(반복 수술 → 한 번 수술)만 바꾸면 위험을 더 크게 말할 뿐 안심이 생기지 않음 — 같은 모양 가능. '기록이 많아요'는 어머니의 걱정과 동떨어진 말
    - 새 값: **"한 번 수술한 아이들도 고위험이에요."**
- **13.5** `We'll go latex-free for your daughter's whole case.` — 따님의 케이스 전체를 라텍스 프리로 진행할게요.  (모양 SS→WF)
  - 오답1 [정답둘] "따님의 케이스 전후를 전부 라텍스 프리로 진행할게요." — 「케이스 전후를 전부」 — 정답 범위에 수술 전후를 덧붙인 말(덧붙임). 두 오답 모두 정답보다 김(21 → 23·22). 들리는 자리(whole case)를 더 넓은 범위로 바꾼 같은 틀로
    - 새 값: **"따님의 입원 기간 전체를 라텍스 프리로 진행할게요."**
  - 오답2 [기타] "따님의 케이스를 라텍스 프리로 할 날짜부터 볼게요." — 「라텍스 프리로 할 날짜부터 볼게요」 — '~할 X부터 보기' 관형절 앞 단계 꼴이고, 어머니에게 라텍스 프리를 약속하는 대신 날짜를 본다는 말. 장면 안의 참인 짧은 말로
    - 새 값: **"척수이분증 아이는 라텍스에 일찍 노출돼요."**
  - 빈칸 [안전] first / next / same / whole (정답 whole) — first·next·same — 넣어 읽으면 'latex-free for your daughter's first/next case'로 라텍스 프리를 한 케이스로 좁히거나(뒤 케이스는 빠짐) 다음으로 미룸. 케이스를 꾸미기만 하는 말로
    - 새 값: answer `whole` · minor / short / long / whole
- **order** [기타] 2↔3 교환('Yes, spina bifida raises… We'll go latex-free for your daughter's whole case. That means we'll treat her as high risk.')이 자연스러움 — 2줄의 That이 라텍스 프리 계획을 가리켜도 읽힘. 3줄이 2줄의 '고위험으로 다루기'를 가리키게
  - 3줄 "We'll go latex-free for your daughter's whole case." → **"Treating her that way, we'll go latex-free for your daughter's whole case."** (ko: 그렇게 다루는 만큼 따님의 케이스 전체를 라텍스 프리로 진행할게요)
  - why → 먼저 위험이 높다는 질문에 답하고, 그에 따라 고위험으로 다룬다고 말하고, 그렇게 다루는 만큼 케이스 전체를 라텍스 프리로 한다고 알린 뒤, 모든 예방조치를 안내해요.

### 14. 노출 초기 증상 감시
- **14.0** `Watch for flushing, hives, or wheezing.` — 홍조나 두드러기, 쌕쌕거림을 지켜보세요.  (모양 PF→FF)
  - 오답1 [기타] "홍조와 두드러기를 지켜볼 조명을 켜 주세요." — 「홍조와 두드러기를 지켜볼 조명을 켜 주세요」 — 부르는 쪽이 짚은 '~을 켜 주세요' 틀(관형절 앞 단계)이고 쌕쌕거림이 빠짐. 감시 지시는 대상을 바꾸면 실패라 안전하게 바꿀 세부가 없음 — 사실 둘로
    - 새 값: **"두드러기는 드레이프에 가려질 수 있어요."**
  - 오답2 [기타] "홍조는 얼굴과 목이 붉어지는 증상이에요." — 「홍조는 얼굴과 목이 붉어지는 증상이에요」 — 마취과 의사가 그 순간 간호사에게 할 말이 아닌 정의문. 감시에 쓰이는 참인 말로
    - 새 값: **"쌕쌕거림은 청진기를 대면 더 일찍 들려요."**
- **14.1** `Any drop in pressure could be an early reaction.` — 혈압이 떨어지는 건 이른 반응일 수 있어요.  (모양 FF→FF)
  - decoy [정답둘] `at the cuff` — 'at the cuff' — 2번 자리에 넣으면 'Any drop at the cuff could be an early reaction'(커프 수치가 떨어지면)으로 ko(혈압이 떨어지는 건)와 같은 문장
    - 새 값: `every minute`
- **14.2** `Tell me immediately if you see any change.` — 변화가 보이면 바로 말해 주세요.  (모양 FF→FF)
  - 오답1 [안전] "변화가 생기는지 저도 같이 볼게요." — 「변화가 생기는지 저도 같이 볼게요」 — 부르는 쪽이 짚은 곳. '바로 말해 달라'는 보고 요청을 지워 따라 하면 변화를 보고도 말하지 않게 됨(보고 미루기). 두 오답 모두 정답보다 김(14 → 15·15). 사실 둘 유지는 타당(보고 시점·대상·방법을 바꾸면 모두 실패)
    - 새 값: **"변화는 몇 분 안에도 생겨요."**
- **14.3** `Keep an eye on her skin and airway.` — 피부와 기도를 계속 지켜봐 주세요.  (모양 PF→FF)
  - 오답1 [기타] "기도를 지켜볼 손전등을 켜 주세요." — 「기도를 지켜볼 손전등을 켜 주세요」 — '~을 켜 주세요' 틀(관형절 앞 단계)이고 피부가 빠짐. 감시 지시라 안전하게 바꿀 세부가 없음 — 사실 둘로
    - 새 값: **"피부 변화는 조명이 밝아야 잘 보여요."**
  - 오답2 [기타] "기도는 숨이 드나드는 길이에요." — 「기도는 숨이 드나드는 길이에요」 — 부르는 쪽이 짚은 정의문. 마취과 의사가 그 순간 할 말과 동떨어짐. 기도 감시에 쓰이는 참인 말로
    - 새 값: **"기도가 부으면 숨소리가 거칠어요."**
- **14.4** `If she was exposed, the first signs show up fast.` — 노출됐다면 첫 징후가 빠르게 나타나요.  (모양 SS→SS)
  - 오답2 [기타] "노출됐다면 첫 징후가 모니터에 나타나요." — 두 오답 모두 정답보다 김(17 → 19·18). 같은 틀을 정답 길이 이하로
    - 새 값: **"노출됐다면 첫 징후는 모니터에 보여요."**
- **14.5** `I'm watching her pressure and skin closely right now.` — 지금 혈압과 피부를 가까이서 지켜보고 있어요.  (모양 PF→SS)
  - 오답1 [기타] "혈압과 피부를 지켜볼 모니터를 옮기고 있어요." — 「혈압과 피부를 지켜볼 모니터를 옮기고 있어요」 — 14.0·14.3과 같은 '지켜볼 X' 관형절 앞 단계 꼴이 한 상황에 세 번. 덜 안심되는 상태 보고(혈압만)로
    - 새 값: **"지금 혈압과 피부를 가끔씩 보고 있어요."**
- **order** [기타] 2↔3 교환('Watch for flushing… Tell me immediately if you see any change in any of that. A drop in pressure could be one of those early signs.')이 자연스러움 — 3줄의 'any of that'과 2줄의 'those'가 모두 1줄을 가리킴. 3줄이 2줄의 혈압 저하를 가리키게
  - 3줄 "Tell me immediately if you see any change in any of that." → **"If you see any of them, including that drop, tell me immediately."** (ko: 그 저하를 포함해 그중 하나라도 보이면 바로 말해 주세요)
  - why → 무엇을 지켜볼지 먼저 말하고, 혈압 저하도 그런 이른 징후일 수 있다고 덧붙인 뒤, 그 저하를 포함해 무엇이든 보이면 바로 말해 달라고 하고, 지금 지켜보고 있다고 답해요.

### 15. 라텍스 아나필락시스
- **15.0** `Epinephrine is drawn up and ready.` — 에피네프린을 뽑아 올려 준비했어요.  (모양 PF→PF)
  - 오답2 [기타] "에피네프린은 약 서랍 맨 위 칸에 나와요." — 「에피네프린은 약 서랍 맨 위 칸에 나와요」 — 부르는 쪽이 짚은 '서랍' 틀이고 두 오답 모두 정답보다 김(16 → 18·17). 위기 장면에서 할 법한 참인 이유(약의 작용)로
    - 새 값: **"에피네프린은 기관지를 넓혀 줘요."**
  - decoy [정답둘] `and labeled` — 'and labeled' — 3번 자리에 넣으면 'Epinephrine is drawn up and labeled'로 뽑아 라벨까지 붙인 준비 완료 보고(이 장면에서 맞는 말)
    - 새 값: `and expired`
- **15.2** `Removing all latex from the field now.` — 지금 필드에서 라텍스를 전부 제거하고 있어요.  (모양 PF→SF)
  - 오답1 [기타] "라텍스를 전부 제거하려고 쓰레기통을 끌어오고 있어요." — 「라텍스를 전부 제거하려고 쓰레기통을 끌어오고 있어요」 — 부르는 쪽이 짚은 '쓰레기통을 끌어오'·'~려고' 앞 단계 꼴이고 길이 24(정답 20). 덜 안심되는 상태 보고(일부만 제거)로
    - 새 값: **"지금 필드에서 라텍스 튜브만 제거했어요."**
  - decoy [정답둘] `again` — 'again' — 3번 자리에 넣으면 'Removing all latex from the field again'으로 ko와 같은 제거 보고(지금 → 다시만 다름)
    - 새 값: `Still finding latex`
- **15.3** `She's flushed and wheezing — this looks like anaphylaxis.` — 홍조에 쌕쌕거려요 — 아나필락시스 같아요.  (모양 FF→FF)
  - 오답1 [기타] "아나필락시스는 갑자기 오는 심한 반응이에요." — 「아나필락시스는 갑자기 오는 심한 반응이에요」 — 위기 순간 마취과 의사에게 할 말이 아닌 정의문. 사실 둘 유지는 타당(판단 문장) — 같은 장면에서 관찰한 참인 말로
    - 새 값: **"홍조가 얼굴에서 가슴까지 번졌어요."**
  - 오답2 [기타] "쌕쌕거림은 숨 쉴 때 나는 가쁜 소리예요." — 「쌕쌕거림은 숨 쉴 때 나는 가쁜 소리예요」 — 마취과 의사에게 할 말이 아닌 정의문. 같은 장면에서 관찰한 참인 말로
    - 새 값: **"쌕쌕거림이 양쪽 폐에서 다 들리기 시작했어요."**
- **15.4** `Her pressure is tanking, so get me epinephrine now.` — 혈압이 급격히 떨어지니 에피네프린을 가져다주세요.  (모양 PF→SF)
  - 오답1 [기타] "혈압이 떨어지니 에피네프린을 가져오려고 서랍을 열어요." — 「에피네프린을 가져오려고 서랍을 열어요」 — 부르는 쪽이 짚은 '서랍을 열'·'가져오'·'~려고' 앞 단계 꼴이 한 칸에 셋. 요청(에피네프린을 가져다 달라)은 그대로 두고 앞 절의 이유만 바꾼 같은 틀로
    - 새 값: **"맥박이 너무 빨라지니 에피네프린을 가져다주세요."**
  - 빈칸 [기타] temperature / hearing / pressure / age (정답 pressure) — hearing·age — 'Her age is tanking'처럼 들어가면 우스운 말이라 읽기만 해도 걸러짐(파일럿 2). 같은 분야의 틀린 수치로
    - 새 값: answer `pressure` · temperature / sugar / pressure / potassium
  - decoy [안전] `the monitor` — 'the monitor' — 3번 자리에 넣으면 'so get me the monitor now'로 에피네프린 대신 모니터를 가져오라는 말(에피네프린 지연)
    - 새 값: `The room is cold,`
- **15.5** `We're calling for help and opening the fluids wide.` — 도움을 부르고 수액을 활짝 열고 있어요.  (모양 FF→FF)
  - decoy [정답둘] `the IV tubing` — 'the IV tubing' — 4번 자리에 넣으면 'opening the IV tubing'(수액 줄을 열기)으로 ko(수액을 활짝 열고)와 같은 문장
    - 새 값: `too slowly`
- **order** [기타] 1↔2 교환('I'm calling for help and removing all latex… She's flushed and wheezing — this looks like anaphylaxis.')이 행동 뒤에 이유를 붙인 말로 자연스러움. So로 1·2줄을 고정
  - 2줄 "I'm calling for help and removing all latex from the field now." → **"So I'm calling for help and removing all latex from the field now."** (ko: 그래서 지금 도움을 부르고 필드에서 라텍스를 전부 제거하고 있어요)
  - why → 증상을 보고 아나필락시스 같다고 알리고, 그래서 도움을 부르며 노출원을 제거한 뒤, 마취과 지시에 맞춰 에피네프린을 준비해 두고, 계속 지켜봐요.

### 16. 원인 미상 술중 반응
- **16.0** `Let's check what latex she may have contacted.` — 그녀가 접촉했을 라텍스가 뭔지 확인합시다.  (모양 SS→NF)
  - 오답1 [정답둘] "그녀가 접촉했을 라텍스나 약물이 뭔지 확인합시다." — 「라텍스나 약물이 뭔지 확인합시다」 — 정답 확인 범위에 약물을 덧붙인 말(덧붙임). 라텍스를 찾은 뒤의 일(뒤 단계)로
    - 새 값: **"접촉한 라텍스를 찾으면 바로 빼냅시다."**
  - 오답2 [기타] "접촉했을 라텍스를 확인할 필드를 봅시다." — 「접촉했을 라텍스를 확인할 필드를 봅시다」 — '~할 X를' 관형절 앞 단계 꼴이고 뜻이 꼬임(필드를 보기). 장면 안의 참인 말(라텍스가 숨은 물품)로
    - 새 값: **"라텍스는 카테터나 지혈대에도 쓰여요."**
- **16.1** `Hold any new medications while we investigate.` — 조사하는 동안 새 약물은 보류해 주세요.  (모양 PF→FF)
  - 오답1 [안전] "조사하는 동안 약물 목록을 같이 확인해 주세요." — 「조사하는 동안 약물 목록을 같이 확인해 주세요」 — 부르는 쪽이 짚은 곳. 보류를 확인으로 바꿔 따라 하면 확인한 새 약물이 그대로 들어감. 보류 지시는 대상·시점·범위를 바꾸면 모두 실패이고 다른 말로 하면 정답 둘이라 참인 이유(흔한 원인 약)로
    - 새 값: **"근이완제와 항생제가 흔한 원인이에요."**
  - 빈칸 [안전] Check / Hold / Chart / Count (정답 Hold) — Check·Chart — 넣어 읽으면 'Check/Chart any new medications'로 보류 대신 확인·기록을 하라는 말(새 약물이 그대로 들어감). 약을 주지 않는 동사로
    - 새 값: answer `Hold` · Sort / Hold / Stack / Count
- **16.2** `I'll pull all latex items off the field.` — 라텍스 물품은 전부 필드에서 빼낼게요.  (모양 PS→NF)
  - 오답1 [기타] "물품을 전부 빼내러 필드로 갈게요." — 「물품을 전부 빼내러 필드로 갈게요」 — 부르는 쪽이 짚은 '~러' 앞 단계 꼴이고 '라텍스'가 빠짐. 빼낸 뒤의 일(뒤 단계)로
    - 새 값: **"빼낸 라텍스 물품은 밖으로 내보낼게요."**
  - 오답2 [정답둘] "라텍스 물품은 필드와 선반에서 전부 빼낼게요." — 「필드와 선반에서 전부」 — 정답 범위에 '선반'을 덧붙인 말(덧붙임). 장면 안의 참인 말(포장의 라텍스 경고)로
    - 새 값: **"라텍스 물품은 포장에 경고가 찍혀요."**
  - decoy [안전] `for the surgeon` — 'for the surgeon' — 4번 자리에 넣으면 'I'll pull all latex items for the surgeon'(집도의에게 줄 라텍스 물품을 꺼내기)으로 라텍스 물품을 쓰게 하는 말. 같은 decoy가 이 주제에 두 번
    - 새 값: `were found`
- **16.3** `She's reacting, and we need to rule out latex first.` — 반응하고 있으니 먼저 라텍스를 배제해야 해요.  (모양 FF→SF)
  - 오답1 [기타] "반응이 시작된 시각은 마취 기록에 남겨요." — 오답 둘 다 사실문. 우선순위 문장이지만 앞 절의 이유(반응하고 있으니)만 바꾸면 라텍스를 먼저 배제한다는 순서·대상이 그대로라 같은 모양 가능. '반응 시각은 마취 기록에 남겨요'는 기록으로 돌린 말
    - 새 값: **"열이 나고 있으니 먼저 라텍스를 배제해야 해요."**
- **16.4** `Let's not blame the drugs until we check the latex.` — 라텍스를 확인할 때까지 약물 탓을 하지 맙시다.  (모양 SS→SS)
  - 빈칸 [안전] blame / chart / count / label (정답 blame) — label — 넣어 읽으면 'Let's not label the drugs until we check the latex'로 주사기·약에 라벨을 붙이지 말자는 말(라벨 없는 약은 투약 오류)
    - 새 값: answer `blame` · blame / chart / count / stock
  - decoy [안전] `the chart` — 'the chart' — 4번 자리에 넣으면 'Let's not blame the drugs until we check the chart'로 확인 대상을 라텍스에서 차트로 바꾼 지시(라텍스 확인이 빠짐)
    - 새 값: `is to blame`
- **16.5** `I'm holding the medications while we investigate the reaction.` — 반응을 조사하는 동안 약물을 보류하고 있어요.  (모양 PF→SS)
  - 오답1 [기타] "약물을 보류하려고 카트를 잠그고 있어요." — 「약물을 보류하려고 카트를 잠그고 있어요」 — 부르는 쪽이 짚은 '~려고' 앞 단계 꼴. 덜 안심되는 상태 보고(일부만 보류)로
    - 새 값: **"조사하는 동안 약물 일부만 보류하고 있어요."**
  - 오답2 [기타] "반응을 조사하는 동안 담당 간호사가 시각을 알려요." — 「담당 간호사가 시각을 알려요」 — 말하는 사람이 담당 간호사인데 자기 일을 3인칭으로 말하는 꼴이고 길이 22(정답 20). 덜 안심되는 상태 보고(기록만 함)로
    - 새 값: **"반응을 조사하는 동안 약물 이름을 적어 두고 있어요."**
- **order** [기타] 2↔3 교환('…rule out latex first. Hold any new medications while we investigate. I'll pull all latex items off the field right now. Once those are out…')이 자연스러움 — 4줄의 those가 바로 앞 줄의 물품을 가리켜 오히려 매끄러움. 3줄이 2줄의 물품을 가리키게
  - 3줄 "Hold any new medications while we investigate." → **"While they're coming off, hold any new medications."** (ko: 그것들을 빼는 동안 새 약물은 보류해 주세요)
  - why → 반응이 있다고 알리며 라텍스 확인이 먼저임을 말하고, 라텍스 물품을 필드에서 빼내고, 그것들을 빼는 동안 새 약물은 보류하고, 다 빠지면 접촉한 라텍스가 무엇인지 확인해요.

### 17. 노출원 즉시 제거
- **17.0** `Remove every latex item from the field now.` — 지금 필드의 라텍스 물품을 전부 제거하세요.  (모양 PF→NF)
  - 오답1 [기타] "라텍스 물품을 제거하려고 쓰레기통을 끌어와요." — 「라텍스 물품을 제거하려고 쓰레기통을 끌어와요」 — 부르는 쪽이 짚은 '쓰레기통을 끌어오'·'~려고' 앞 단계 꼴(15.2와 같은 틀). 제거한 뒤의 일(뒤 단계)로
    - 새 값: **"제거한 라텍스 물품은 봉투에 담아 주세요."**
- **17.1** `Everyone re-glove with latex-free gloves.` — 모두 라텍스 프리 장갑으로 다시 끼세요.  (모양 PF→PF)
  - 오답1 [기타] "모두 다시 낄 새 장갑을 카트에서 꺼내세요." — 「모두 다시 낄 새 장갑을 카트에서 꺼내세요」 — 부르는 쪽이 짚은 '꺼내'·'~할 X를' 앞 단계 꼴이고 장갑 종류(라텍스 프리)가 빠짐. 종류를 남긴 앞 단계(받아 가기)로
    - 새 값: **"모두 라텍스 프리 장갑을 받아 가세요."**
- **17.2** `Wipe down anything that touched latex.` — 라텍스가 닿은 건 전부 닦아 주세요.  (모양 FP→FF)
  - 오답2 [기타] "닦을 소독포를 들고 와 주세요." — 「닦을 소독포를 들고 와 주세요」 — 부르는 쪽이 짚은 '~할 X를 가져오기' 앞 단계 꼴. 닦기 지시는 대상·시점·범위를 바꾸면 모두 실패라 참인 이유(라텍스 단백질은 닦아 낼 수 있음)로
    - 새 값: **"라텍스 단백질은 물에 녹아요."**
- **17.3** `Latex gloves are still on the field — strip them off.` — 라텍스 장갑이 아직 필드에 있어요 — 벗겨 내세요.  (모양 PF→SN)
  - 오답1 [기타] "필드의 라텍스 장갑을 벗겨 내려고 서둘러 주세요." — 「벗겨 내려고 서둘러 주세요」 — 부르는 쪽이 짚은 '~려고' 앞 단계 꼴. 지시(벗겨 내세요)는 그대로 두고 들리는 자리(still)만 바꾼 같은 틀로
    - 새 값: **"라텍스 장갑이 또 필드에 있어요 — 벗겨 내세요."**
  - 오답2 [기타] "필드에는 라텍스 프리 장갑 상자도 놓여요." — 「필드에는 라텍스 프리 장갑 상자도 놓여요」 — 장갑 상자는 멸균 필드에 올리지 않아 장면에서 참이 아님. 벗긴 뒤의 일(뒤 단계)로
    - 새 값: **"벗긴 장갑은 필드 밖 봉투에 바로 버려요."**
  - 빈칸 [정답둘] already / still / just / again (정답 still) — already·again — 'Latex gloves are already/again on the field — strip them off'도 이 장면에서 그대로 맞는 말. 빈칸을 장갑 재질로 옮김
    - 새 값: answer `Latex` · Nitrile / Latex / Vinyl / Cotton
- **17.4** `Everyone needs to re-glove right now.` — 다들 지금 바로 다시 장갑을 껴야 해요.  (모양 FP→NF)
  - 오답1 [기타] "다들 장갑은 문 옆 상자에서 꺼내요." — 「다들 장갑은 문 옆 상자에서 꺼내요」 — 부르는 쪽이 짚은 '꺼내' 틀. 다시 낀 뒤의 일(뒤 단계)로
    - 새 값: **"다들 다시 낀 장갑이 니트릴인지 봐요."**
  - 오답2 [기타] "다들 다시 낄 새 장갑을 꺼내요." — 「다들 다시 낄 새 장갑을 꺼내요」 — '꺼내'·'~할 X를' 앞 단계 꼴이 한 문장 두 칸에 모두. 참인 이유로
    - 새 값: **"장갑을 바꾸면 노출이 바로 줄어요."**
- **17.5** `I'm wiping down everything that touched the latex items.` — 라텍스 물품에 닿은 걸 전부 닦고 있어요.  (모양 PF→SN)
  - 오답1 [기타] "닿은 걸 닦을 소독포를 가져오고 있어요." — 「닿은 걸 닦을 소독포를 가져오고 있어요」 — 부르는 쪽이 짚은 '~할 X를 가져오기' 앞 단계 꼴. 덜 안심되는 상태 보고(트레이만)로
    - 새 값: **"라텍스 물품에 닿은 걸 다 못 닦았어요."**
  - 오답2 [기타] "라텍스 물품에 닿은 건 장갑과 지혈대예요." — 「라텍스 물품에 닿은 건 장갑과 지혈대예요」 — 17.2 오답과 같은 말이고 두 오답 모두 정답보다 김(17 → 17·18 중 하나는 같음). 닦은 뒤의 일(뒤 단계)로
    - 새 값: **"닦은 물품은 다 마르면 다시 써요."**
- **order** [기타] 1↔2 교환(구체적인 장갑 → 전체 물품)이 자연스럽고, 2↔3 교환에서도 3줄의 'they'가 1줄의 물품을 가리켜 읽힘. First,로 1줄을 고정하고 3줄이 2줄의 장갑을 가리키게
  - 1줄 "Remove every latex item from the field now." → **"First, remove every latex item from the field now."** (ko: 먼저 지금 필드의 라텍스 물품을 전부 제거하세요)
  - 3줄 "Once they're off, everyone needs to re-glove with latex-free gloves." → **"Once those gloves are off, everyone needs to re-glove with latex-free ones."** (ko: 그 장갑을 벗으면 모두 라텍스 프리 장갑으로 다시 껴야 해요)
  - why → 필드의 라텍스 물품을 먼저 제거하라고 지시하고, 아직 남은 장갑을 벗기고, 그 장갑을 벗으면 모두 라텍스 프리 장갑으로 다시 끼고, 그 뒤 닿은 것을 닦아요.

### 18. 순환 허탈 epinephrine
- **18.0** `Epinephrine is ready — tell me the dose.` — 에피네프린 준비됐어요 — 용량을 말해 주세요.  (모양 FF→FF)
  - 오답1 [기타] "에피네프린은 방금 약 서랍에서 꺼냈어요." — 「에피네프린은 방금 약 서랍에서 꺼냈어요」 — 부르는 쪽이 짚은 '서랍'·'꺼내' 틀. 같은 덜 안심되는 상태(아직 뽑지 않음)를 틀 없이. 사실 둘 유지는 타당(용량 요청을 바꾸면 경로·시각 묻기로 지연)
    - 새 값: **"에피네프린은 아직 약병째 그대로예요."**
  - 빈칸 [정답둘] ready / sealed / stored / labeled (정답 ready) — labeled — 'Epinephrine is labeled — tell me the dose'는 뽑아 라벨까지 붙인 준비 완료라 이 장면에서 맞는 말
    - 새 값: answer `ready` · ready / sealed / stored / missing
  - decoy [안전] `the time` — 'the time' — 4번 자리에 넣으면 'tell me the time'으로 용량 대신 시각을 묻는 말(투여 지시 지연)
    - 새 값: `is cold`
- **18.1** `Fluids are wide open through the large-bore line.` — 대구경 라인으로 수액이 활짝 열려 있어요.  (모양 FF→SF)
  - 오답1 [기타] "대구경 라인은 굵은 바늘로 잡은 정맥로예요." — 오답 둘 다 사실문. 수액 상태 보고라 열린 정도만 바꾸면 덜 안심되는 보고(판정 ①)가 되어 같은 모양 가능. '대구경 라인은 굵은 바늘로 잡은 정맥로예요'는 위기 순간 마취과 의사에게 할 말이 아닌 정의문
    - 새 값: **"대구경 라인으로 수액이 천천히 들어가요."**
  - decoy [기타] `from the new bag` — 'from the new bag' — 어느 청크 자리에 넣어도 'wide open from the new bag line'처럼 문장이 안 됨(모양으로 걸러짐). 2번 자리와 같은 모양(덜 안심되는 상태)으로
    - 새 값: `running slow`
- **18.2** `I'm cycling the blood pressure every minute.` — 매분 혈압을 반복 측정하고 있어요.  (모양 FF→SF)
  - 오답1 [기타] "혈압 측정 값은 화면에 바로 떠요." — 오답 둘 다 사실문. 지금 하고 있는 감시 보고라 간격만 늘리면 덜 안심되는 보고(판정 ①)가 되어 같은 모양 가능. '혈압 측정 값은 화면에 바로 떠요'는 그 순간 할 말과 동떨어짐
    - 새 값: **"5분마다 혈압을 반복 측정하고 있어요."**
- **18.3** `Her pressure's bottoming out — I need epinephrine now.` — 혈압이 바닥을 치고 있어요 — 에피네프린이 필요해요.  (모양 FF→FF)
  - 오답2 [기타] "혈압이 바닥을 치고 있어요 — 에피네프린은 마취과가 투여해요." — 「에피네프린은 마취과가 투여해요」 — 부르는 쪽이 짚은 곳. 말하는 마취과 의사가 자기 과를 3인칭으로 부름(대화 상대 3인칭). 길이도 27(정답 23). 사실 둘 유지는 타당(요청을 다른 약·수액으로 바꾸면 실패 또는 정답 둘) — 같은 장면에서 관찰한 참인 말로
    - 새 값: **"혈압이 바닥을 치고 있어요 — 맥박도 빨라요."**
  - decoy [안전] `the monitor` — 'the monitor' — 3번 자리에 넣으면 'I need the monitor now'로 에피네프린 대신 모니터를 요구하는 말(에피네프린 지연)
    - 새 값: `The cuff is loose`
- **18.4** `Open the fluid bolus wide through the large-bore line.` — 대구경 라인으로 수액 볼루스를 활짝 여세요.  (모양 FF→FF)
  - 오답1 [기타] "수액 볼루스는 한꺼번에 많이 주는 수액이에요." — 「수액 볼루스는 한꺼번에 많이 주는 수액이에요」 — 위기 순간 마취과 의사가 할 말이 아닌 정의문. 사실 둘 유지는 타당(속도·통로를 바꾸면 실패) — 볼루스를 빨리 넣는 데 쓰이는 참인 말로
    - 새 값: **"볼루스는 압력 백으로 더 빨리 들어가요."**
- **order** [기타] 1↔2 교환('Fluids are wide open… Her pressure's bottoming out, so I'm calling for help.')이 상태 보고 뒤에 이유와 행동을 붙인 말로 읽힘. 2줄이 1줄의 도움(사람들)을 가리키게
  - 2줄 "Fluids are wide open through the large-bore line." → **"While they come, fluids are wide open through the large-bore line."** (ko: 사람들이 오는 동안 대구경 라인으로 수액이 활짝 열려 있어요)
  - why → 혈압이 떨어졌음을 알리며 도움을 부르고, 사람들이 오는 동안 수액을 활짝 열고, 그게 들어가는 동안 에피네프린이 준비됐으니 용량을 달라고 하고, 혈압을 계속 재요.

### 19. 기관지 경련 대응
- **19.0** `I'll get the bronchodilator ready now.` — 기관지 확장제를 지금 준비할게요.  (모양 PF→NF)
  - 오답1 [기타] "확장제를 준비하려고 서랍을 열게요." — 「확장제를 준비하려고 서랍을 열게요」 — 부르는 쪽이 짚은 '서랍을 열'·'~려고' 앞 단계 꼴(10.2·15.4·19.0). 준비한 뒤의 일(뒤 단계)로
    - 새 값: **"기관지 확장제는 준비되면 바로 드릴게요."**
  - decoy [안전] `the suction` — 'the suction' — 2번 자리에 넣으면 'I'll get the suction ready now'로 기관지 확장제 대신 흡인기를 준비하는 말(확장제 지연). 이 문장은 어느 청크를 바꿔도 지연·정답 둘이 되어 모양으로 걸러지는 말로
    - 새 값: `the bed up`
- **19.2** `Epinephrine is standing by if she worsens.` — 악화되면 쓰도록 에피네프린을 대기시켜 뒀어요.  (모양 FF→FS)
  - 오답2 [기타] "에피네프린은 마취과도 따로 가지고 와요." — 「에피네프린은 마취과도 따로 가지고 와요」 — 부르는 쪽이 짚은 곳. 말 상대인 마취과 의사를 3인칭으로 부름. 대기 상태 보고라 둔 곳만 바꾸면 덜 안심되는 보고(판정 ①)가 되어 같은 모양 가능
    - 새 값: **"악화되면 쓰도록 에피네프린을 약장에 넣어 뒀어요."**
  - decoy [기타] `if she wakes` — 'if she wakes' — 'if she' 청크와 겹쳐 어느 자리에 넣어도 'if she if she wakes'처럼 문장이 안 됨(모양으로 걸러짐). 3번 자리와 같은 모양으로
    - 새 값: `is moved`
- **19.3** `She's tight and I can barely ventilate her.` — 조여서 겨우 환기시킬 수 있어요.  (모양 FF→FS)
  - 오답2 [기타] "환기는 숨을 불어 넣어 주는 거예요." — 「환기는 숨을 불어 넣어 주는 거예요」 — 부르는 쪽이 짚은 정의문. 두 오답 모두 정답보다 김(14 → 15·15). 관찰 문장이라 원인(조여서 → 부어서)만 바꾸면 '겨우 환기'라는 심각함은 그대로라 안심이 생기지 않음 — 같은 모양 가능
    - 새 값: **"부어서 겨우 환기시킬 수 있어요."**
- **19.4** `This looks like bronchospasm from the latex.` — 라텍스로 인한 기관지 경련 같아요.  (모양 FF→FF)
  - 오답1 [기타] "기관지 경련은 숨길이 좁아져 쌕쌕거려요." — 「기관지 경련은 숨길이 좁아져 쌕쌕거려요」 — 마취과 의사에게 기관지 경련을 풀이해 주는 정의문이고 길이 18(정답 15). 같은 장면에서 관찰한 참인 말로
    - 새 값: **"기도 압력이 계속 높아져요."**
  - 오답2 [기타] "라텍스는 고무나무에서 얻어요." — 「라텍스는 고무나무에서 얻어요」 — 부르는 쪽이 짚은 정의문. 위기 순간과 동떨어짐. 사실 둘 유지는 타당(판단·원인을 바꾸면 실패) — 같은 장면의 참인 말로
    - 새 값: **"노출원이 아직 필드에 남았어요."**
- **19.5** `Get me a bronchodilator and increase her oxygen now.` — 기관지 확장제를 주고 산소를 지금 늘려 주세요.  (모양 FF→FF)
  - 오답2 [기타] "기관지 확장제는 천식 환자에게도 쓰는 약이에요." — 「기관지 확장제는 천식 환자에게도 쓰는 약이에요」 — 위기 순간과 동떨어진 약 설명. 사실 둘 유지는 타당(요청한 약·산소를 바꾸면 실패) — 그 순간 쓰이는 참인 말로
    - 새 값: **"기관지 확장제는 기관 튜브로 뿌려 넣어요."**
  - decoy [안전] `a stethoscope` — 'a stethoscope' — 2번 자리에 넣으면 'Get me a stethoscope and increase her oxygen now'로 기관지 확장제 대신 청진기를 요구하는 말(확장제 지연). 어느 청크를 바꿔도 지연·위험한 지시가 되어 모양으로 걸러지는 말로
    - 새 값: `is ready`
- **order** [기타] 1↔2 교환(행동 뒤에 판단)과 2↔3 교환(확장제 준비 → 도움 요청), 3↔4 교환('after that'이 2줄의 노출원 제거를 가리켜도 읽힘)이 모두 자연스러움. So로 1·2줄을 고정하고, 3줄이 2줄의 도움을, 4줄이 3줄의 확장제를 가리키게
  - 2줄 "I'm calling for help and removing the latex source now." → **"So I'm calling for help and removing the latex source now."** (ko: 그래서 지금 도움을 부르고 라텍스 노출원을 제거하고 있어요)
  - 3줄 "I'll get the bronchodilator ready now for your order." → **"While help comes, I'll get the bronchodilator ready for your order."** (ko: 도움이 오는 동안 지시에 맞춰 기관지 확장제를 준비할게요)
  - 4줄 "Epinephrine is standing by in case she worsens after that." → **"If that doesn't ease her breathing, epinephrine is standing by."** (ko: 그걸로 숨이 편해지지 않으면 쓰도록 에피네프린을 대기시켜 뒀어요)
  - why → 기관지 경련으로 보인다고 알리고, 그래서 도움을 부르며 노출원을 치우고, 도움이 오는 동안 기관지 확장제를 준비하고, 그걸로 나아지지 않을 때에 대비해 에피네프린을 대기시켜요.

### 20. 반복 노출 재발 방지
- **20.0** `Every item from here on must be latex-free.` — 지금부터 모든 물품은 라텍스 프리여야 해요.  (모양 SS→NF)
  - 오답1 [정답둘] "오늘부터 모든 물품과 포장은 라텍스 프리여야 해요." — 「오늘부터 모든 물품과 포장은」 — 정답에 '포장'을 덧붙이고 시점(지금부터 → 오늘부터)만 비슷하게 바꾼 말(덧붙임). 두 오답 모두 정답보다 김(19 → 22·22). 뒤 단계(회복실에 알리기)로
    - 새 값: **"회복실에도 라텍스 알레르기를 알릴게요."**
  - 오답2 [정답둘] "이 방의 모든 물품은 지금부터 라텍스 프리여야 해요." — 「이 방의 모든 물품은 지금부터」 — 정답에 '이 방의'를 덧붙인 말로 이 케이스에서는 같은 뜻. 금지 규칙이라 범위·시점을 바꾸면 실패 — 장면 안의 참인 말로
    - 새 값: **"라텍스 프리 물품은 전용 카트에 모아 뒀어요."**
- **20.2** `Keep watching her for any recurrence.` — 재발이 있는지 계속 지켜봐 주세요.  (모양 PF→NF)
  - 오답1 [기타] "재발이 있는지 지켜볼 화면을 봐요." — 「재발이 있는지 지켜볼 화면을 봐요」 — 14.0·14.3·14.5와 같은 '지켜볼 X' 관형절 앞 단계 꼴. 감시 지시라 간격·대상을 바꾸면 실패 — 지켜본 뒤의 일(뒤 단계)로
    - 새 값: **"재발이 보이면 즉시 알려 주세요."**
- **20.3** `She reacted once already, so let's stay careful.` — 이미 한 번 반응했으니 계속 조심합시다.  (모양 SF→SF)
  - 빈칸 [기타] late / quick / loud / careful (정답 careful) — quick·loud — 'let's stay quick/loud'는 들어가면 어색해 읽기만 해도 걸러짐(파일럿 2). stay와 어울리는 같은 분야의 틀린 말로
    - 새 값: answer `careful` · late / quiet / busy / careful
- **20.4** `Let's make sure nothing latex touches her again.` — 라텍스가 다시 닿지 않도록 확실히 합시다.  (모양 PS→FW)
  - 오답1 [기타] "라텍스가 다시 닿지 않도록 담당자를 정합시다." — 「라텍스가 다시 닿지 않도록 담당자를 정합시다」 — 부르는 쪽이 짚은 '사람을 정하' 틀(1.2·2.1·12.4·20.4). 참인 이유로
    - 새 값: **"라텍스는 다시 닿으면 더 위험해요."**
  - 오답2 [정답둘] "라텍스가 다시 닿지 않도록 복도까지 확실히 합시다." — 「복도까지 확실히 합시다」 — 정답 범위에 '복도까지'를 덧붙인 말(덧붙임). 두 오답 모두 정답보다 김(18 → 20·22). 들리는 자리(again)를 더 넓은 기간(퇴원 때까지)으로 바꾼 같은 틀로
    - 새 값: **"라텍스가 퇴원 때까지 닿지 않도록 확실히 합시다."**
  - 빈칸 [안전] again / twice / today / later (정답 again) — twice·today·later — 넣어 읽으면 'nothing latex touches her twice/today'로 한 번은 괜찮다거나 오늘만 막는다는 말(보호 범위를 좁힘). 빈칸을 막을 대상(latex)으로 옮김
    - 새 값: answer `latex` · latex / sharp / wet / cold
- **20.5** `I'll watch her for the rest of this case.` — 이 케이스가 끝날 때까지 계속 지켜볼게요.  (모양 SP→NF)
  - 오답1 [정답둘] "이 케이스가 끝난 뒤에도 계속 지켜볼게요." — 「이 케이스가 끝난 뒤에도 계속 지켜볼게요」 — 케이스 끝까지 지켜보고 그 뒤에도 본다는 말이라 정답을 품은 덧붙임. 감시 약속이라 기간·간격을 줄이면 실패 — 케이스가 끝난 뒤의 일(뒤 단계)로
    - 새 값: **"케이스가 끝나면 회복실에 인계할게요."**
  - 오답2 [기타] "지켜볼 가까운 의자를 가져올게요." — 「지켜볼 가까운 의자를 가져올게요」 — 부르는 쪽이 짚은 '~할 X를 가져오기' 앞 단계 꼴. 감시와 관련된 참인 상태 보고로
    - 새 값: **"모니터 알람은 낮은 혈압에 맞춰 뒀어요."**
  - decoy [정답둘] `from my chair` — 'from my chair' — 2번 자리에 넣으면 'I'll watch from my chair for the rest of this case'로 ko와 같은 감시 약속. 어느 청크를 바꿔도 감시 축소·대상 바꾸기가 되어 모양으로 걸러지는 말로
    - 새 값: `is stable`
- **order** [기타] 1↔2 교환(규칙 뒤에 이유)과 2↔3 교환(감시 → 물품 규칙)이 모두 자연스러움. 2줄이 1줄의 이유를, 3줄이 2줄의 조치를 가리키게
  - 2줄 "Every item from here on must be latex-free." → **"Because of that, every item from here on must be latex-free."** (ko: 그래서 지금부터 모든 물품은 라텍스 프리여야 해요)
  - 3줄 "Keep watching her for any recurrence." → **"Even with that in place, keep watching her for any recurrence."** (ko: 그렇게 해 둬도 재발이 있는지 계속 지켜봐 주세요)
  - why → 이미 한 번 반응했다는 이유로 계속 조심하자고 하고, 그래서 모든 물품을 라텍스 프리로 하고, 그렇게 해 둬도 재발을 계속 지켜보고, 케이스가 끝나면 반응을 기록해요.
