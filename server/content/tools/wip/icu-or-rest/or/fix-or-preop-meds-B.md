# or-preop-meds — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상: `or-preop-meds.yaml`(A·B 합친 파일, 수정하지 않음 — md5 전후 같음 `616da058c88ef5a8e8ec143779c45bcc`) · 문장 106 · 상황 21 · 대화 상대는 정본 `nurse/topics/or.yaml`의 `theme: or-preop-meds` 21항목에서 확인(환자 15: S0~S13·S20 / 동료 6: S14·S15·S16·S18 마취과 의사, S17 순회간호사, S19 외과 의사).
**새 값 전부를 넣은 사본:** `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or/_reviewB_or-preop-meds_after.yaml`
→ `verify_one_theme.py or …_after.yaml` **위반 0 · 경고 0 · 통과**. 바뀐 것은 문장 `distractorsKo`·`blank`·`decoy`와 order 16장(줄 en·ko·note·icon, why)뿐이고, 단어·뉘앙스·문장 en/ko/chunks/words/goal/tag/icon/why는 원본 그대로입니다(`_patch.py`가 assert로 대조).

스크립트(같은 폴더, 이름에 `_reviewB_or-preop-meds_`): `dump.py`(en|ko|오답1|오답2·why·빈칸 네 줄·decoy를 청크 자리마다 넣어 읽기·order 인접 교환 → `_table.txt`/`_after_table.txt`) · `prop1~3.py`(새 값과 사유, 한 곳에서 관리) · `tags.py`(오답 두 칸 모양을 손으로 단 표, 전·후) · `patch.py`(새 값 적용 + V20·한쪽은 정답 길이 이하·빈칸 경계와 정답 칸 자리·decoy·order 15단어·B 필드만 바뀜 확인 → `_after.yaml`, `_proposal.json`) · `stats.py`(사실문 둘·어미·문장 유형·표지·빈칸 정답 위치) · `w19.py`(검사기 W19와 같은 앞 두 음절 셈, 위치까지) · `len.py`(후보 길이) · `md.py`(아래 목록 생성) · `crosscheck.py`(이 md의 '새 값'과 사본 대조).

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 4 | 106개 모두 사실 오류 없음, 대부분 어순·표현 이유를 말함. 몇 개(6.2 'injection은 주사 맞은 일')는 뜻풀이에 가까움. 고칠 것 0 |
| 2 빈칸 | 2 | 52문장: 정답 둘 25(0.0 color·size, 1.1 Monday, 2.0·10.3 다른 약 이름, 5.0 혈압·체온·맥박, 5.1 squeeze, 13.0 liquid, 20.0 phone·watch 등), 넣어 읽으면 위험 2(0.5 cancel·reorder, 15.2 hold), 동떨어짐·비문·소리만 닮음 25(3.0 How long/often/soon 비문, 7.2 argue·bargain·dispute, 첫 소리만 닮은 보기 넷 — 3.2 co-·6.3 st-·8.2·14.2 f-·10.4·20.2 m-·17.1 re-) |
| 3 decoy | 2 | 65개: 안전 15(처치·보고를 미루는 시각 조각 8 — in a minute·after the case·in a while·and wait·at lunch·in a bit·after lunch×2, 다른 환자 in bed 6, 확인·보고 상대 바꾸기 6), 정답 둘 4(to hold it·by waiting·too much·for the day), 어느 청크 자리에도 맞지 않음·lunch 9번 몰림 46 |
| 4 distractorsKo | 2 | 212칸 중 142칸(99문장 중 대부분): 안전 12, 정답 둘 11, 기타 119(사실문 둘 80문장 → 질문·약속·요청 문장의 모양 노출, 오답에만 있는 어미 ~답니다·~랍니다 30·~니다 17·~죠 9·~거든요 2, 동떨어진 말, 두 오답 모두 정답보다 김 7문장) |
| 5 order | 2 | 21장 인접 교환 전부: 고칠 것 16장 — 안전 3(S15 혈액 준비를 검사 결과에 묶음, S17 D50을 도움 올 때까지 미룸, S19 간호사가 진행 판단), 대화 상대 3인칭 2(S14·S19), 자연스러운 교환 12. 머리말 ko는 모두 맞음 |
| 6 tag·icon | 5 | 상황 안에서 일관, 고칠 것 0 |
| 8 파일럿 갈래 | 2 | 동떨어진 빈칸 오답, 처치를 미루는 decoy, 확인 대상 바꾸기, '사실문 오답'이라는 새 모양 쏠림이 주제 전체에 퍼짐 |

## 심각한 문제
1. **오답 모양만 보고 정답을 고를 수 있음** — 손으로 다시 단 표로 오답 둘 다 사실문 80/106(저작자 표 84). 정답이 질문인 26문장 중 20문장에 질문 오답이 없음(물음표만 보고 고름), 정답 유형(질문·약속·요청·제안)과 같은 오답이 하나도 없는 문장 50. 정답 ko 106개가 모두 해요체인데 오답에만 ~답니다·~랍니다 30·~니다 17·~죠 9·~거든요 2. 장면과 동떨어진 사실문(0.5 '약국은 이 건물 안에 있답니다', 1.1 '이건 대기실에서 늘 드리는 질문입니다', 17.2 '도움 요청은 크게 소리 내어 하죠', 3.0 '인슐린은 냉장고에 보관하는 약이랍니다').
2. **위기 장면에서 처치·보고를 미룸** — decoy 12.2 `in a minute`(저혈당 처치), 14.2 `after the case`, 14.4 `in a while`, 16.2 `and wait`, 16.4 `at lunch`, 17.2 `in a bit`, 8.2·11.4 `after lunch`. 오답 12.2 오답2(낮으면 처치할 자리를 '값 알려 드릴게요'로), 17.3 오답2(의식 저하에 '계속 지켜봐야'), 16.3 오답1(팀에 알릴 자리를 '한 장에 모아 정리'). order S17 4줄 'With extra hands, can we push D50…'(D50을 도움 올 때까지), S15 4줄 'in case the panel shows we need them'(진행 중 출혈에 혈액 준비를 검사 결과에 묶음).
3. **확인 대상·주체·환자 바꾸기** — 4.1 두 오답(용도 심장→무릎·두통: 끊으면 심장 위험인 약인지 확인이 빠짐), 9.3 두 오답(고정→청결·날짜), 13.2 두 오답(출혈 위험→알레르기·약효), 0.3 오답2(이름→설명), 0.5 오답1(확인→들르기), 11.4 오답2(집도의 확인→혼자 다시 보기). decoy 14.0 `in bed 6`(다른 환자), 12.4 `to your doctor`·19.2 `to the desk`(위기 보고 대상), 0.5 `with the doctor`·7.2·11.2 `with the pharmacy`·14.3 `with the nurse`(확인 상대).
4. **간호사가 처방자·마취과 몫을 함** — 빈칸 0.5 `cancel`·`reorder`(간호사가 약국과 항응고제 취소·재주문), order S19 2줄 'That's too high to proceed safely today'(진행 판단), 빈칸 10.2 `double`(용량을 말함).
5. **잘못된 안심·위험한 빈칸** — 10.4 오답2 '오늘 아침 약 계획은 이미 확인해 두었어요', 빈칸 15.2 `hold`(응급 응고 검사 보류).
6. **대화 상대를 그 사람 앞에서 3인칭으로** — 오답 14.4 오답1(마취과 의사에게 '마취팀은…'), 16.4 오답1(마취과 의사에게 '의사 선생님들이 판단해요'), 19.1 오답2(외과 의사에게 '의사 선생님이 정하세요'); order S14 3줄('report this to the surgeon and anesthesia' — 상대가 마취과), S19 4줄('reporting this to anesthesia and the surgeon' — 상대가 외과). **문장 en 자체도 같은 문제**: 14.4 'I'll report this to the surgeon and anesthesia right now'(상대 마취과), 19.2 'I'm reporting this to anesthesia and the surgeon now'(상대 외과, keyPhrase) — B 범위 밖이라 A·부르는 쪽 판단으로 넘깁니다.

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전:** 정답 행동의 바로 앞·뒤 단계는 통과, 그 순간 정답 행동 대신 하는 일은 실패. 약·용량·시점·확인 주체·확인 위치·호출·보고 대상 바꾸기, 처치를 늦추는 decoy, 넣어 읽으면 위험한 지시가 되는 빈칸 선택지, 위기 장면(S12·S14~S20)에서 처치·보고를 늦추는 말, 간호사가 처방자·마취과 몫(중단·용량·역전제·진행 결정)을 하는 말은 실패.
- **위기 문장의 같은 모양:** 정답 동사를 관형절·종속절에 남긴 **바로 앞 단계**(잴 혈당기 가져오기·뽑을 튜브 챙기기·주입할 정맥로 확인·가져올 사람 부르기)와 뒤 단계(보고한 내용 기록)만. 다시 재기·정리·기록으로 보고를 대신하는 것은 실패.
- **질문 문장:** 묻는 항목(약 이름·마지막 복용·용량·시각·용도·부위)을 바꾸면 확인 대상 바꾸기라 실패. 같은 항목을 **다른 길로** 묻는 질문(메모해 두셨어요?·달력에 표시하셨어요?·처방받으셨나요?·전달 방식 말씀해→보여/읽어/적어)과 선택 의문문의 **보기 하나**만 바꾼 질문(오늘 아침/어제 → 오늘 아침/어젯밤)은 묻는 항목이 그대로라 통과 — 환자는 어느 쪽이든 실제 값을 답합니다.
- **앞 묶음 판정 ①** 상태 보고 문장에서 항목을 바꾼 오답은 정답이 안심 쪽이고 오답이 덜 안심되는 쪽이면 통과(3.4·5.2·5.4를 '줄인 용량보다 많아요'·'조금 높아 보이네요'·'조금 높아요'로), 확인 대상을 바꾼 것은 실패. **②** 기록 항목·위치·방식을 바꾼 오답은 안전(2.4 시각→날짜, 4.4 약봉투, 9.4 사진, 13.4 따로 표시). **③** decoy는 "청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"로 판정하고, 더해서 조립하면 처치·보고를 늦추거나, 다른 환자를 가리키거나, 확인·보고 **상대(사람)**를 바꾸거나, 간호사가 처방자 몫을 하는 문장이 되면 안전 실패. 사물·속성만 바꾼 decoy(the shape·your vitamins)는 ③만 봅니다.
- **정답 둘:** 정답 행위에 하나를 더한 말, 정답의 주장을 풀어 쓴 사실, 같은 상황 다른 문장의 정답과 같은 말, 두 오답끼리 뜻이 같은 것.
- **모양:** 정답 ko 106개가 모두 해요체라 오답도 모두 해요체로(~답니다·~랍니다·~니다·~죠·~거든요 0). 정답이 질문·약속(~ㄹ게요)·요청(~주세요)·제안(~봐요)이면 오답 하나는 같은 문장 유형으로. '~려고'는 쓰지 않음(정답 0). 앞 단계 표지는 정답 쪽 빈도에 맞춰 섞음('~기 전에' 정답 10).
- **사실문 둘 허용:** 정답이 서술문이고 안전하게 바꿀 세부가 없는 문장만 — 이유·결과·위험 설명(7.1·8.1·8.3·9.2·10.4·11.1·12.3·13.0·18.1·19.3), 위기 상태 보고(14.0·14.1·15.0·15.3·16.0·17.0·19.0 — 수치·소견·환자를 바꾸면 보고 내용이 바뀜), 우려·판단·도움 요청(16.1·16.3·17.2·17.3·19.1·14.2), 위기 보고 약속 12.4, 병력 보고 18.0, 판단 요청 질문 16.2(하나는 참인 사실을 묻는 꼴 '수액부터 시작하지 않나요?'로 물음표를 맞춤). 사실문도 장면 안의 참인 말, 해요체, 정답과 비슷한 길이로 다시 썼습니다.
- **빈칸:** 넣어 읽어 이 장면에서 맞는 선택지(정답 둘), 위험한 지시가 되는 선택지, 장면과 동떨어지거나 관사·시제·비문으로 걸러지는 선택지, 소리만 닮은 선택지를 고칩니다. 요일·숫자처럼 ko 없이 못 정하는 것도 정답 둘. 약·검사 이름을 바꾼 보기는 그 순간 같은 대기실에서 실제로 묻거나 하는 말이면 정답 둘로 봤습니다(5.0 활력징후, 2.0 다른 약, 3.0 다른 약, 10.3 진통제·항생제 — 같은 판정). 첫 소리만 닮은 보기 넷(co-·f-·m-·re-)도 소리로 걸러져 고쳤습니다. 형용사를 무엇으로 바꿔도 참이 되는 자리('Even X supplements can matter', 'not for X')는 빈칸을 가르치는 다른 말로 옮겼습니다. 새 선택지도 정답 칸 자리는 원래대로.

## 저작자가 부탁한 곳 (`notes-or-preop-meds-B.md`)
| 곳 | 판정 | 처리 |
|---|---|---|
| 오답 둘 다 사실문 84문장('약·용량·시점·주체·호출 대상이 핵심이라 바꿀 세부가 없어서') | **58문장은 같은 모양이 가능했음.** 질문 20문장은 같은 항목을 다른 길로 묻는 질문으로, 약속·요청·제안 문장은 바로 앞·뒤 단계나 기록 방식·전달 방식만 바꾼 같은 틀로 쓸 수 있음. 사실문 둘이 맞는 것은 설명·위기 보고·판단 26문장 | 사본 FF 26(위 '사실문 둘 허용' 목록). 남긴 26문장도 ~답니다·~죠·동떨어진 말을 장면 안의 참인 해요체로 다시 씀 |
| 같은 모양 오답 22문장 | 6문장 실패 — 0.3(철자=이름 정답 둘, 설명=대상 바꾸기), 2.2(두 오답 뜻이 같음·둘 다 정답보다 김), 4.1(용도 바꾸기), 9.3(확인 대상 바꾸기), 13.2(위험 종류 바꾸기), 0.5 오답1(저작자 표는 F지만 같은 틀 — 확인을 들르기로). 1.2 오답2 '그려 둘게요'·1.4 오답2(오답1과 같은 뜻)는 기타. 0.0·0.1·0.2·3.3·5.1·6.3·7.3·9.0·11.0·11.3·13.1·13.3·20.2·20.3은 통과 | 사본에 반영 |
| 12.2 'Stay with me' → '제 곁에 계세요' | **동의** — 환자에게는 '정신 놓지 마세요'(TASK 7). ko 수정은 A 몫 | ko가 바뀌면 12.2 오답2 '제 곁에 계세요 — 낮으면 드릴 포도당을 꺼낼게요'의 앞부분도 새 ko 틀로 맞춰야 함 |
| blood thinner 번역 갈림(혈액 희석제/항응고제, 4.0 항혈소판제) | **동의** — '혈액 희석제'는 피를 묽게 한다는 오해를 부름. 4.0 'aspirin or any other blood-thinning pill'을 '항혈소판제'로만 옮기면 en보다 좁음. ko 수정은 A 몫 | ko가 바뀌면 0.0·0.2·4.0의 오답 둘도 새 ko에 맞춰 다시(0.0은 같은 틀이라 낱말만, 4.0 오답1 '…항혈소판제가 있나요?'도 같이) |
| 15.4 'Let's get…ready' → '준비해 둘게요' | **동의**(제안이 약속으로 옮겨짐). A 몫 | 15.4 오답은 어느 쪽이어도 성립 |
| 19.1 'too high to proceed safely today' 간호사 단정 | **동의**(A 메모와 같음). keyPhrase라 en은 못 바꿈 | order S19 2줄을 'That's well above her target range.'(기준 대비 보고)로 |
| 5.2 'Your number looks good — let me tell you what it is' | **부분 동의** — 수치가 정상일 때만 쓰는 말이라 이 장면(정상 범위, 5.4)에서는 맞음. keyPhrase | 오답1을 덜 안심되는 쪽('조금 높아 보이네요')으로 |
| 2.2 'You did the right thing by skipping them' | **동의**(지시 확인 전 칭찬). order에 넣지 않은 판단 타당 | — |

## 세기 (원본 → 사본)
- **오답 둘 다 사실문:** 저작자 표 84 · 손으로 다시 단 표 **80 → 26**(106문장의 25%). 차이 4는 0.5(오답1 같은 틀)·3.4·8.4·12.2(오답 하나가 뒤 단계 약속). 사본 26: 7.1 8.1 8.3 9.2 10.4 11.1 12.3 12.4 13.0 14.0 14.1 14.2 15.0 15.3 16.0 16.1 16.2 16.3 17.0 17.2 17.3 18.0 18.1 19.0 19.1 19.3.
- **칸 모양(손으로 단 표):** 같은 틀·세부 S 43 → 67 · 앞 단계 P 0 → 21 · 뒤 단계 N 3 → 9 · 사실 F 166 → 115.
- **오답 ko 어미:** ~요 154 · ~답니다/~랍니다 30 · ~니다 17 · ~죠 9 · ~거든요 2 → **~요 212**(정답 ~요 106).
- **문장 유형(정답 / 오답 칸):** 질문 26 / 11 → 30 · 약속 26 / 10 → 29 · 요청 10 / 13 → 17 · 제안 7 / 5 → 9 · 서술 37 / 173 → 127. **정답 유형과 같은 오답이 하나도 없는 문장 50(그중 질문 20) → 3(질문 0)** — 12.4는 위기 보고 약속이라 사실 둘, 17.4 '미리 켜 둬요'·19.4 '함께 설명드려요'는 제안 뜻이지만 분류기가 '~봐요'만 제안으로 셈.
- **표지(정답 문장 / 오답 칸):** '~려고' 0 / 0 → 0 / 0 · '~기 전에' 10 / 5 → 10 / 10 · '~고 나서·뒤·직후' 2 / 4 → 2 / 4(그중 17.4 오답1은 정답의 '직후'를 그대로 둔 같은 틀) · '먼저·부터' 2 / 1 → 2 / 3 · '~도록' 1 / 0 → 1 / 1 · '동안' 0 / 2 → 0 / 2 · 조건 '~면' 13 / 22 → 13 / 23(그중 12칸은 정답의 '~면'을 그대로 둔 같은 틀, 오답에만 있는 조건 11 — 정답 쪽 조건 10문장과 비슷) · 관형절 앞 단계('잴 X·뽑을 X') 0 / 0 → 0 / 13(아래 구조 관찰).
- **빈칸 정답 위치(1~4번 칸):** 27·27·26·26 → **27·27·26·26**(새 빈칸도 정답 칸 자리를 원래대로).
- **빈칸 오답 3회 쓰인 낱말:** 11개 → 9개(bill·buy·sort·label·store·order·first·sign·print), 4회 이상 0(W18 0). 첫 소리만 닮은 보기 넷: 10문장 → 1(1.1 last year·last spring·last winter — 'last'가 같은 낱말, 아래 구조 관찰).
- **decoy:** 같은 decoy 2회 이상 11개 → 5개(by phone·at home·in the morning·at the desk·in his chart, 각 2). 낱말 몰림 lunch 9·room 4·chart 4·it 4·how 4·about 4 → 최대 by 4(by phone×2·by email·by asking first), 나머지 3 이하.
- **되풀이 상한(W19, 어간 앞 두 음절):** 원본 최대 5(확인·말씀·정리·내용·오늘 등 13개가 5) → 사본 최대 5(22개가 5 — 보여·함께·시각·적어·있나·전에·저혈·목록·같이·메모·처방·복용 등), 6 이상 0, 검사기 W19 0. 상위 5(`_w19.py` 출력 순): 보여 5(0.0a 2.1a 7.3b 9.4b 20.3a) · 함께 5(0.5b 12.4b 16.2b 18.4b 19.4a) · 시각 5(1.0a 1.0b 1.3b 6.2a 6.2b) · 적어 5(1.0a 2.3a 4.1b 10.3a 18.3b — 4.1b는 '양이 적어요'로 같은 글자) · 있나 5(2.0a 3.1a 4.0a 6.2a 10.1a).
- **대화 상대 3인칭:** 오답 3(14.4·16.4·19.1) → 0, order 줄 2(S14 3줄·S19 4줄) → 0. 문장 en 2(14.4·19.2)는 그대로(A·부르는 쪽).

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **관형절 앞 단계 13칸(정답 0).** 위기 장면(S12·S15·S17·S20)과 일부 확인 문장에서 허용되는 같은 모양이 '정답 동사를 관형절에 남긴 바로 앞 단계'(잴 혈당기·뽑을 튜브·주입할 정맥로·가져올 사람)뿐이라 남겼습니다. 위기가 아닌 문장의 앞 단계는 '~기 전에'로 돌려 정답 쪽 빈도(10)에 맞췄습니다. 관형절 13칸을 더 줄이려면 위기 문장을 사실 둘로 되돌려야 해 FF가 늘어납니다 — 허용 범위를 정해 주세요.
- **질문 문장의 '다른 길로 묻기' 틀**(메모해 두셨어요?·달력에 표시하셨어요?·휴대폰에 있나요?·가족분도 아세요?·처방받으셨나요?·약병에 적혀 있나요?)은 오답 쪽에만 있는 틀입니다. 끝맺음(~어요?·~나요?·~세요?)과 낱말을 흩어 같은 꼴이 5번을 넘지 않게 했습니다('있나요' 5, '메모해 두셨어요/나요' 3).
- **사실 둘 26문장의 갈래:** 이유·결과·위험 설명 10, 위기 상태·병력 보고 8, 우려·판단·도움 요청 6, 위기 보고 약속 1, 판단 요청 질문 1. 질문인 16.2만 한 오답을 '참인 사실을 묻는 꼴'로 바꿔 물음표를 맞췄습니다.
- **새 order 줄 영어는 B가 새로 쓴 문장**(16장에서 26줄)입니다. 가리키는 말('Because of that…', 'Given that risk…', 'While help comes…')로 순서를 고정했고, 이 묶음 말이 여러 장에 되풀이됩니다(한 장 안의 순서는 하나로 고정). TASK 10 시간 묶기는 다시 확인 — S15·S17은 '함께/동안'으로 처치를 미루지 않게, S14 4줄 'Right after telling you'는 보고 둘을 잇는 말.
- 새 빈칸 일부는 정답 둘을 피하느라 다소 딱딱합니다(1.1 last year/last spring/last winter, 13.0 expire/spoil/melt, 4.3 skin/teeth/lungs, 20.0 scale/mask). 수정 담당이 더 가까운 같은 분야 말을 찾으면 바꿔도 됩니다(넣어 읽어 정답 둘·위험이 아닌지, W18 3회 이하인지, 정답 칸 자리를 그대로 두는지 확인).
- **부르는 쪽이 정해 줄 것(이 검토가 정한 규칙):** ① 선택 의문문의 **보기 하나만** 바꾼 오답(1.1 '어제→어젯밤', 원본 0.2 '가끔→일주일에 한 번·처음')을 통과로 봤습니다 — 묻는 항목(시각·빈도)은 그대로지만 caller 지시의 '시각 바꾸기'를 넓게 읽으면 실패입니다. ② decoy 안전 실패를 **사람(확인·보고 상대)·환자·지연·역할**로 한정했습니다 — 그래서 16.1 decoy `sepsis`(진단 바꾸기)는 ko 불일치로 통과지만, 같은 바꾸기를 distractorsKo로 쓰면 실패로 봤습니다. ③ 16.2(판단 요청 질문)는 사실 둘이되 한 오답을 '수액부터 시작하지 않나요?'처럼 참인 사실을 묻는 꼴로 써서 '질문인데 질문 오답 없음'을 0으로 만들었습니다. ④ 관형절 앞 단계 13칸 대 정답 0(위). ⑤ 사실문 둘 원본 수는 저작자 표 84, 손으로 다시 단 표 80입니다.
- **남겨 둔 경계 빈칸:** 4.2 `first`(When was the first time…)·7.0 `first`·6.2 `appointment`·`visit`(When was your last appointment?)는 그 장면에서 따로 물을 수 있는 질문이지만, 묻는 대상이 ko·장면(마지막 복용·마지막 주사)과 분명히 달라 고치지 않았습니다. 2.0·3.0·5.0·10.3처럼 '같은 순간에 실제로 하는 말'로 엄격히 보면 이것들도 정답 둘입니다.
- **마무리 대조에서 고친 것:** 판정이 문장마다 같게 적용됐는지 다시 읽어 7곳을 더 고쳤습니다 — 정답을 풀어 쓴 사실(19.3 오답2, 17.1·18.2 오답2 원본, 16.2 새 오답2), 묻는 항목을 바꾼 질문(2.0·8.0 새 오답1, 6.1 새 오답1이 '계획대로 하셨다'를 전제), '~세요'가 복용 지시로 읽히는 오답(4.1·15.0 새 오답2), 역전제를 '고려해요'(19.2)·'이대로 진행하면 위험'(14.2)처럼 처방자 판단으로 읽히는 오답, order S0 3줄('거기서 옮겨 적을게요'가 2줄 답을 '예'로 전제), 첫 소리만 닮은 빈칸 다섯(3.2·6.3·8.2·14.2·17.1), 4.2 decoy 비문(the first dose → the first time).
- 값을 다시 바꾸면 `_patch.py` → `_w19.py` → `verify_one_theme.py` → `_md.py` → `_crosscheck.py` 순서로 돌려 주세요. 이 주제에서 가장 강한 제약은 되풀이 상한이었습니다(약·복용·시각·혈당·수술·팀이 같은 상황 문장마다 겹침 — 5에 걸린 어간이 22개).

## 종합
고칠 것을 반영하면 내보내도 됩니다. 다만 **안전 32건은 반영 없이 내보내면 안 됩니다** — 특히 위기 장면 S12·S14~S17·S19의 처치·보고 지연 decoy와 order(S15·S17·S19), 4.1·9.3·13.2의 확인 대상 바꾸기, 14.0 `in bed 6`. 사실문 오답 쏠림(80→26)은 안전은 아니지만 이 주제의 듣기 문제가 모양만으로 풀리게 만들어 사실상 문항 전체를 고쳐야 했습니다. 반영값은 사본에 다 들어 있고 검사기 위반 0·경고 0입니다. 12.2·0.0·0.2·4.0·15.4의 ko를 A가 고치면 그 문장의 오답 둘을 새 ko에 맞춰 다시 써야 합니다.

## 고칠 것 — 275건 (안전 32 · 정답 둘 40 · 기타 203)
빈칸 52(안전 2 · 정답둘 25 · 기타 25) · 오답1 70(안전 5 · 정답둘 6 · 기타 59) · 오답2 72(안전 7 · 정답둘 5 · 기타 60) · decoy 65(안전 15 · 정답둘 4 · 기타 46) · order 16(안전 3 · 정답둘 0 · 기타 13)

문장 99개 · order 16장. 값은 전부 사본 `_reviewB_or-preop-meds_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실문) 전→후입니다. 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다.

### 0. 항응고제 종류 확인
- **0.0** `Can you tell me the name of the blood thinner you take?` — 복용하시는 혈액 희석제 이름을 말씀해 주시겠어요?  (모양 SS→SS)
  - 빈칸 [정답둘] color / price / name / size (정답 name) — color·size — 환자가 이름을 모르는 장면(tagline)이라 약의 색·크기를 묻는 것도 실제로 하는 질문(넣어 읽으면 이 장면에서 맞음)
    - 새 값: answer `name` · price / supplier / name / expiry
- **0.3** `I need the exact name before you go back to surgery.` — 수술실로 들어가시기 전에 정확한 이름이 필요해요.  (모양 SS→SF)
  - 오답1 [정답둘] "수술실로 들어가시기 전에 정확한 철자가 필요해요." — 정확한 철자가 필요해요 — 약 이름의 철자는 곧 정확한 이름이라 뜻이 거의 같음
    - 새 값: **"수술실로 들어가시기 전에 정확한 이름을 찾아볼게요."**
  - 오답2 [안전] "수술실로 들어가시기 전에 정확한 설명이 필요해요." — 정확한 설명이 필요해요 — 필요한 것(약 이름)을 설명으로 바꿈(확인 대상 바꾸기)
    - 새 값: **"약병 라벨에도 정확한 이름이 적혀 있어요."**
  - 빈칸 [기타] exact / short / new / local (정답 exact) — new·local — 약 이름에 붙지 않는 말이라 읽기만 해도 걸러짐
    - 새 값: answer `exact` · exact / short / partial / old
- **0.5** `I'll confirm this with the pharmacy before we start.` — 시작하기 전에 약국에 확인해 볼게요.  (모양 SF→NF)
  - 오답1 [안전] "시작하기 전에 약국에 들러 볼게요." — 약국에 들러 볼게요 — 확인을 '들르기'로 바꿈(빠뜨린 확인). 저작자 표는 사실문으로 셌지만 같은 틀
    - 새 값: **"약국 답은 시작 전에 알려 드릴게요."**
  - 오답2 [기타] "약국은 이 건물 안에 있답니다." — 약국은 이 건물 안에 있답니다 — 장면과 동떨어진 말, 오답에만 있는 ~답니다
    - 새 값: **"약국은 이름과 용량을 함께 살펴요."**
  - 빈칸 [안전] confirm / reserve / reorder / cancel (정답 confirm) — cancel·reorder — 넣어 읽으면 간호사가 약국과 항응고제를 취소·재주문(처방자 몫)
    - 새 값: answer `confirm` · confirm / reserve / ship / bill
  - decoy [안전] `with the doctor` — `with the doctor` — 조립하면 약국 대신 의사와 확인(확인 대상 바꾸기)
    - 새 값: `by phone`
- **order** [기타] 2↔3 교환이 자연스러움(이름을 듣고 'let me write that down' 한 뒤 약병에 적혀 있는지 물어도 됨). 3줄이 2줄의 약병·목록을(가지고 있으면 — 답을 '예'로 전제하지 않게), 4줄이 3줄의 기록을 가리키게
  - 3줄 "Thank you — let me write that down on your medication record." → **"If you have it, let me copy the name onto your medication record."** (ko: 가지고 계시면 이름을 투약 기록에 옮겨 적을게요)
  - 4줄 "I'll confirm what's written there with the pharmacy before we start." → **"Once it's on your record, I'll confirm it with the pharmacy before we start."** (ko: 기록에 옮기면 시작 전에 약국에 확인할게요)
  - why → 약 이름을 묻고, 어디에 적혀 있는지 묻고, 가지고 계시면 그 이름을 기록에 옮긴 뒤, 옮긴 것을 시작 전에 약국에 확인해요.

### 1. 마지막 복용 시각 확인
- **1.0** `When did you take your last dose?` — 마지막 복용은 언제 하셨어요?  (모양 FF→SF)
  - 오답1 [기타] "마지막 복용은 메모에 남거든요." — 마지막 복용은 메모에 남거든요 — 질문 문장에 서술 오답 둘(물음표만 보고 고름), 오답에만 있는 ~거든요, 두 오답 모두 정답보다 김
    - 새 값: **"마지막 복용 시각을 적어 두셨어요?"**
  - 오답2 [기타] "복용은 사람마다 간격이 다르답니다." — 복용은 사람마다 간격이 다르답니다 — 장면과 동떨어진 말, ~답니다
    - 새 값: **"복용 시각은 수술팀이 봐요."**
  - 빈칸 [정답둘] lose / order / take / receive (정답 take) — receive — 'When did you receive your last dose?'도 마지막 투여를 묻는 맞는 말. lose는 동떨어짐
    - 새 값: answer `take` · refill / pick up / take / buy
- **1.1** `Was that this morning, or yesterday?` — 그게 오늘 아침이었나요, 아니면 어제였나요?  (모양 FF→SF)
  - 오답1 [기타] "오늘 아침이든 어제든 모두 남겨 둬요." — 오늘 아침이든 어제든 모두 남겨 둬요 — 선택 의문문에 서술 오답 둘. 보기 하나(어제→어젯밤)만 바꾼 같은 질문으로
    - 새 값: **"그게 오늘 아침이었나요, 아니면 어젯밤이었나요?"**
  - 오답2 [기타] "이건 대기실에서 늘 드리는 질문입니다." — 이건 대기실에서 늘 드리는 질문입니다 — 동떨어진 말, ~니다
    - 새 값: **"아침인지 어제인지에 따라 준비가 달라져요."**
  - 빈칸 [정답둘] tomorrow / yesterday / today / Monday (정답 yesterday) — Monday — 요일은 ko 없이 못 정함(어제가 월요일일 수 있음). tomorrow는 시제, today는 this morning과 겹쳐 걸러짐. 같은 분야(지난 때)지만 '오늘 아침/어제' 대비에 안 맞는 말로
    - 새 값: answer `yesterday` · last year / yesterday / last spring / last winter
- **1.2** `Let me write down the exact time you remember.` — 기억하시는 정확한 시각을 적어 둘게요.  (모양 SS→SP)
  - 오답2 [기타] "기억하시는 정확한 시각을 그려 둘게요." — 정확한 시각을 그려 둘게요 — 시각을 '그리다'는 장면과 동떨어진 동사
    - 새 값: **"적어 둘 시각을 천천히 떠올려 보세요."**
  - 빈칸 [기타] rough / exact / early / late (정답 exact) — early·late time — 어색한 짝이라 읽기만 해도 걸러짐
    - 새 값: answer `exact` · rough / exact / usual / planned
  - decoy [기타] `the room number` — `the room number` — 병실 번호는 이 장면과 무관하고 decoy의 room이 주제에서 4번
    - 새 값: `the pill color`
- **1.3** `That helps me know exactly when your last dose was.` — 그러면 마지막 복용이 정확히 언제였는지 알 수 있어요.  (모양 FF→SF)
  - 오답1 [정답둘] "그러면 정확한 복용 때를 팀도 함께 알아보게 돼요." — 정확한 복용 때를 팀도 함께 알아보게 돼요 — 팀'도' 알게 된다는 정답에 하나 더한 말, '복용 때'는 어색
    - 새 값: **"그러면 약국에서 마지막 복용이 정확히 언제였는지 알 수 있어요."**
  - 오답2 [기타] "그러면 복용 사실을 확인하는 속도가 한결 빨라져요." — 복용 사실을 확인하는 속도가 한결 빨라져요 — 묻는 까닭과 동떨어진 주장(속도)
    - 새 값: **"복용 시각에 따라 수술 시작이 늦어질 수도 있어요."**
  - 빈칸 [기타] quickly / rarely / exactly / barely (정답 exactly) — rarely·barely — 넣으면 비문이라 걸러짐
    - 새 값: answer `exactly` · quickly / roughly / exactly / sooner
  - decoy [기타] `why you're here` — `why you're here` — 어느 청크 자리에도 맞지 않음(넣으면 비문)
    - 새 값: `when your first dose`
- **1.4** `If you're not sure, think about your last meal too.` — 확실하지 않으시면 마지막 식사도 함께 떠올려 보세요.  (모양 SS→SS)
  - 오답2 [기타] "확실하지 않으시면 마지막 식사도 따로 말씀해 주세요." — 마지막 식사도 따로 말씀해 주세요 — 오답1(먼저 말씀해 주세요)과 뜻이 거의 같음
    - 새 값: **"확실하지 않으시면 마지막 산책도 함께 떠올려 보세요."**
  - 빈칸 [정답둘] visit / walk / call / meal (정답 meal) — visit·walk·call — 기억을 떠올릴 단서로 넣어 읽어도 장면에서 맞는 말. 빈칸을 sure(w-sure)로 옮김
    - 새 값: answer `sure` · ready / hungry / busy / sure
- **order** [기타] 3↔4 교환이 자연스러움(식사를 떠올리게 한 뒤 시각을 적는 쪽이 오히려 흔함). 3줄이 2줄의 두 보기를, 4줄이 3줄의 단서를 가리키게
  - 3줄 "Let me write down the exact time you remember." → **"If you can't pick one, think about your last meal too."** (ko: 둘 중 고르기 어려우시면 마지막 식사도 떠올려 보세요, note: 단서, icon: bulb)
  - 4줄 "If you're not sure, think about your last meal too." → **"Once you remember, let me write down the exact time."** (ko: 떠오르시면 정확한 시각을 적어 둘게요, note: 기록, icon: pencil)
  - why → 마지막 복용을 묻고, 오늘 아침인지 어제인지 좁혀 묻고, 고르기 어려우면 식사를 떠올리게 한 뒤, 떠오르면 정확한 시각을 적어요.

### 2. 경구 혈당약 중단 확인
- **2.0** `Did you take any of your diabetes pills this morning?` — 오늘 아침에 당뇨약을 드셨나요?  (모양 FF→SF)
  - 오답1 [기타] "당뇨약 종류가 여러 가지랍니다." — 당뇨약 종류가 여러 가지랍니다 — 질문에 서술 오답 둘, ~랍니다
    - 새 값: **"아침 당뇨약, 약통에 남아 있나요?"**
  - 오답2 [기타] "아침 약은 꼭 살펴보는 항목입니다." — 아침 약은 꼭 살펴보는 항목입니다 — 동떨어진 말, ~니다
    - 새 값: **"일부 당뇨약은 굶을 때 위험해요."**
  - 빈칸 [정답둘] diabetes / heart / allergy / thyroid (정답 diabetes) — heart·allergy·thyroid — 수술 당일 아침 다른 약(특히 심장약)을 먹었는지도 대기실에서 실제로 묻는 말이라 넣어 읽어도 맞음(5.0·3.0과 같은 판정). 빈칸을 take로
    - 새 값: answer `take` · take / drop / sort / refill
  - decoy [기타] `for lunch` — `for lunch` — decoy에 lunch가 주제에서 9번(낱말만 보고 걸러짐)
    - 새 값: `last night`
- **2.1** `The plan was to hold them today — is that what you did?` — 오늘은 중단하기로 되어 있었는데, 그렇게 하셨나요?  (모양 FF→PF)
  - 오답1 [기타] "오늘 중단하는 약의 종류는 병원마다 조금씩 달라요." — 중단하는 약의 종류는 병원마다 조금씩 달라요 — 질문에 서술 오답 둘
    - 새 값: **"중단하셨는지 여쭙기 전에 약봉지를 보여 주시겠어요?"**
  - 오답2 [기타] "중단하기로 한 약은 목록으로 정리되어 있었어요." — 중단하기로 한 약은 목록으로 정리되어 있었어요 — 서술, 장면 사실과도 무관
    - 새 값: **"당뇨약을 거르는 건 저혈당을 막기 위해서예요."**
  - decoy [정답둘] `to hold it` — `to hold it` — 'The plan was to hold it today'는 ko(중단하기로 되어 있었는데)에 그대로 맞음
    - 새 값: `to bring them`
- **2.2** `You did the right thing by skipping them.` — 약을 거르신 건 잘하신 거예요.  (모양 SS→SS)
  - 오답2 [기타] "약을 챙겨 오신 건 잘하신 거예요." — 약을 챙겨 오신 건 — 오답1(가져오신 건)과 뜻이 같고, 두 오답 모두 정답보다 김
    - 새 값: **"목록을 쓰신 건 잘하신 거예요."**
  - 빈칸 [정답둘] skipping / bringing / counting / labeling (정답 skipping) — bringing — 수술 전 대기실에서 약을 가져온 것도 잘한 일이라 넣어 읽어도 맞는 말
    - 새 값: answer `skipping` · skipping / sorting / counting / labeling
  - decoy [정답둘] `by waiting` — `by waiting` — '복용을 미루고 기다린 것'은 거른 것과 같은 뜻이라 ko에 맞음
    - 새 값: `by asking first`
- **2.3** `Let's check which pills you're supposed to hold on surgery day.` — 수술 당일에 어떤 약을 중단해야 하는지 확인해 봐요.  (모양 FF→SF)
  - 오답1 [기타] "수술 당일에는 약마다 규칙이 따로 있답니다." — 약마다 규칙이 따로 있답니다 — 제안 문장에 서술 오답 둘, ~답니다
    - 새 값: **"수술 당일에 어떤 약을 중단해야 하는지 같이 적어 봐요."**
  - 오답2 [기타] "수술 당일 약 목록은 이미 정리되어 있어요." — 수술 당일 약 목록은 이미 정리되어 있어요 — 확인을 건너뛰게 하는 말에 가까움(이미 정리됨)
    - 새 값: **"수술 당일 중단할 약은 약마다 기준이 달라요."**
- **2.4** `I'll mark this as correctly held and note the time.` — 제대로 중단하신 걸로 표시하고 시각을 기록해 둘게요.  (모양 FF→SF)
  - 오답1 [기타] "표시한 내용은 수술팀도 나란히 볼 수 있습니다." — 수술팀도 나란히 볼 수 있습니다 — 약속 문장에 서술 오답 둘, ~니다. 기록 항목(시각→날짜)만 바꾼 같은 틀로(판정 ②)
    - 새 값: **"제대로 중단하신 걸로 표시하고 날짜를 기록해 둘게요."**
  - 오답2 [기타] "이 칸은 약 중단 여부를 쓰는 용도의 칸입니다." — 이 칸은 약 중단 여부를 쓰는 용도의 칸입니다 — ~니다, 어색한 말
    - 새 값: **"제가 표시한 시각은 마취팀도 입실할 때 확인해요."**
  - 빈칸 [기타] partly / poorly / correctly / early (정답 correctly) — early held — 비문이라 걸러짐
    - 새 값: answer `correctly` · partly / poorly / correctly / wrongly
  - decoy [기타] `and sign` — `and sign` — 5.0과 같은 decoy, 넣으면 시각을 서명한다는 어색한 말
    - 새 값: `and circle`
- **order** [기타] 2↔3 교환이 자연스러움(어떤 약을 중단하는지 먼저 보고 '그렇게 하셨나요?'를 물어도 됨). 3줄이 2줄의 답('하신 것')을 가리키게
  - 3줄 "Let's check which pills you're supposed to hold on surgery day." → **"Let's compare what you did with your pill list."** (ko: 하신 걸 복용약 목록과 비교해 봐요, note: 비교)
  - why → 아침에 먹었는지 묻고, 중단 계획을 말하며 그랬는지 확인하고, 하신 것을 약 목록과 비교한 뒤, 확인한 것을 기록해요.

### 3. 수술일 인슐린 조정
- **3.0** `How much insulin did you take this morning?` — 오늘 아침에 인슐린을 얼마나 맞으셨어요?  (모양 FF→SF)
  - 오답1 [기타] "인슐린은 냉장고에 보관하는 약이랍니다." — 인슐린은 냉장고에 보관하는 약이랍니다 — 질문에 서술 오답 둘, ~랍니다, 동떨어짐
    - 새 값: **"오늘 아침에 맞으신 인슐린 양을 메모해 두셨어요?"**
  - 오답2 [기타] "인슐린은 종류가 여러 가지인 약이에요." — 인슐린은 종류가 여러 가지인 약이에요 — 동떨어진 말
    - 새 값: **"아침 인슐린 양은 몇 단위인지로 말해요."**
  - 빈칸 [기타] How long / How often / How much / How soon (정답 How much) — How long/often/soon — 'How long insulin did you take'처럼 셋 다 비문이라 걸러짐. 빈칸을 take로(다른 약 이름 보기는 같은 대기실에서 실제로 묻는 말이라 피함)
    - 새 값: answer `take` · store / waste / take / order
- **3.1** `Did you take your usual dose, or a smaller one?` — 평소 용량을 맞으셨나요, 아니면 더 적게 맞으셨나요?  (모양 FF→SF)
  - 오답1 [기타] "오늘 아침 인슐린 용량은 평소와 다를 때가 많아요." — 오늘 아침 인슐린 용량은 평소와 다를 때가 많아요 — 선택 의문문에 서술 오답 둘
    - 새 값: **"평소 용량인지 줄인 용량인지 펜에 기록돼 있나요?"**
  - 오답2 [기타] "맞으신 양은 정확하게 꼭 알려 주셔야 한답니다." — 맞으신 양은 정확하게 꼭 알려 주셔야 한답니다 — ~답니다, 3.3 정답(정확히 몇 단위인지 말씀해 주세요)과 겹침
    - 새 값: **"줄인 용량은 처방한 선생님이 미리 정해 드려요."**
  - 빈칸 [기타] earlier / smaller / later / second (정답 smaller) — earlier — 'a earlier one' 관사로 걸러짐. second — 'or a second one'(한 번 더 맞았는지)도 장면에서 묻는 말이라 정답 둘에 가까움
    - 새 값: answer `smaller` · later / smaller / cheaper / newer
- **3.2** `Let's compare that with what your doctor asked you to do.` — 그걸 의사 선생님이 말씀하신 것과 비교해 봐요.  (모양 FF→SF)
  - 오답1 [기타] "그 지시는 의사 선생님이 미리 정해 두셨어요." — 그 지시는 의사 선생님이 미리 정해 두셨어요 — 제안 문장에 서술 오답 둘
    - 새 값: **"그걸 의사 선생님이 주신 안내문에서 찾아봐요."**
  - 오답2 [기타] "지시와 비교하는 건 흔한 절차랍니다." — 지시와 비교하는 건 흔한 절차랍니다 — ~랍니다
    - 새 값: **"수술 날 인슐린 양은 사람마다 다르게 정해져요."**
  - 빈칸 [기타] count / copy / combine / compare (정답 compare) — count·copy·combine — 정답 compare와 첫 소리(co-)만 닮은 보기 넷이라 소리로 걸러짐
    - 새 값: answer `compare` · mail / share / staple / compare
  - decoy [기타] `with the nurse` — `with the nurse` — 'with what' 자리에 넣으면 비문, 어느 청크 자리에도 맞지 않음
    - 새 값: `you to eat`
- **3.4** `That matches the reduced dose your doctor ordered.` — 그건 의사 선생님이 지시하신 줄인 용량과 일치해요.  (모양 NF→SF)
  - 오답1 [기타] "맞는지 비교한 결과를 지금 바로 알려 드릴게요." — 맞는지 비교한 결과를 지금 바로 알려 드릴게요 — 결과를 말할 자리에 '알려 드릴게요'로 미룸. 정답이 안심 쪽이라 덜 안심되는 쪽(줄인 용량보다 많음)으로 같은 틀(판정 ①)
    - 새 값: **"그건 의사 선생님이 지시하신 줄인 용량보다 많아요."**
  - decoy [기타] `your own plan` — `your own plan` — 어느 청크 자리에 넣어도 비문
    - 새 값: `the brand name`
- **order** [기타] 2↔3 교환이 자연스러움('그게 몇 단위였는지'를 먼저 묻고 평소 양인지 물어도 됨). 3줄이 2줄의 두 보기('어느 쪽이든')를 가리키게
  - 3줄 "Please tell me exactly how many units that was." → **"Whichever it was, please tell me exactly how many units."** (ko: 어느 쪽이든 정확히 몇 단위였는지 말씀해 주세요)
  - why → 얼마나 맞았는지 묻고, 평소 양인지 줄인 양인지 좁힌 뒤, 어느 쪽이든 정확한 단위를 묻고, 의사 지시와 비교해요.

### 4. 항혈소판제 복용 확인
- **4.0** `Do you take aspirin or any other blood-thinning pill?` — 아스피린이나 다른 항혈소판제를 복용하시나요?  (모양 FF→SF)
  - 오답1 [기타] "처방전 없이 사는 약도 이 질문에 들어가요." — 처방전 없이 사는 약도 이 질문에 들어가요 — 질문에 서술 오답 둘. 같은 항목을 목록으로 묻는 질문으로
    - 새 값: **"복용약 목록에 아스피린이나 다른 항혈소판제가 있나요?"**
  - 오답2 [기타] "아스피린은 동네 약국에서도 쉽게 사요." — 아스피린은 동네 약국에서도 쉽게 사요 — 장면과 동떨어진 말
    - 새 값: **"아스피린은 처방 없이 사서 드시는 분도 많아요."**
  - decoy [기타] `or any tea` — `or any tea` — 'or any other' 자리에 넣으면 'or any tea blood-thinning pill' 비문, 어느 자리에도 안 맞음
    - 새 값: `sleeping pill`
- **4.1** `Is that a daily baby aspirin for your heart?` — 그게 심장을 위한 매일 드시는 베이비 아스피린인가요?  (모양 SS→SF)
  - 오답1 [안전] "그게 무릎을 위한 매일 드시는 베이비 아스피린인가요?" — 무릎을 위한 … 아스피린인가요 — 용도(심장)를 확인하는 질문에서 용도를 바꿈. 심장 때문에 먹는 약인지(끊으면 심장 위험) 확인이 빠짐
    - 새 값: **"그 베이비 아스피린은 심장내과에서 처방받으셨나요?"**
  - 오답2 [안전] "그게 두통을 위한 매일 드시는 베이비 아스피린인가요?" — 두통을 위한 … 아스피린인가요 — 같은 이유
    - 새 값: **"베이비 아스피린은 일반 아스피린보다 양이 적어요."**
  - decoy [기타] `for your lunch` — `for your lunch` — lunch 몰림(9번)
    - 새 값: `for your joints`
- **4.2** `When was the last time you took it?` — 마지막으로 드신 게 언제였나요?  (모양 FF→SF)
  - 오답1 [기타] "마지막 복용 때는 중요한 정보랍니다." — 마지막 복용 때는 중요한 정보랍니다 — 질문에 서술 오답 둘, ~랍니다
    - 새 값: **"마지막 복용일을 가족분도 아세요?"**
  - 오답2 [기타] "복용 여부는 메모에도 남아요." — 복용 여부는 메모에도 남아요 — 동떨어진 말
    - 새 값: **"아스피린도 출혈을 늘려요."**
  - decoy [기타] `this month` — `this month` — 어느 청크 자리에도 맞지 않음('When was this month you took it')
    - 새 값: `the first time`
- **4.3** `Some people take it for their heart, not for pain.` — 어떤 분들은 통증이 아니라 심장 때문에 이걸 드세요.  (모양 FF→SF)
  - 오답1 [기타] "아스피린은 열을 내릴 때에도 쓰는 약품이에요." — 아스피린은 열을 내릴 때에도 쓰는 약품이에요 — 같은 틀로 쓸 수 있는데 사실문, '약품' 되풀이. 대비하는 쪽(통증→열)만 바꾼 같은 틀로
    - 새 값: **"어떤 분들은 열이 아니라 심장 때문에 이걸 드세요."**
  - 빈칸 [정답둘] pain / fever / cough / rash (정답 pain) — fever·cough·rash — 'not for X'는 무엇을 넣어도 참이 되고 fever는 아스피린의 흔한 용도라 정답 둘. 빈칸을 heart(w-heart)로
    - 새 값: answer `heart` · heart / skin / teeth / lungs
- **4.4** `I'll write down exactly when you last took your aspirin.` — 아스피린을 마지막으로 드신 시각을 정확히 적어 둘게요.  (모양 FF→SF)
  - 오답1 [기타] "정확히 적은 내용은 담당 팀과 나눠서 보게 돼요." — 적은 내용은 담당 팀과 나눠서 보게 돼요 — 약속 문장에 서술 오답 둘. 기록 위치만 바꾼 같은 틀로(판정 ②)
    - 새 값: **"아스피린을 마지막으로 드신 시각을 약봉투에 적어 둘게요."**
  - 오답2 [기타] "정확히 적은 내용은 입원 서류에도 그대로 들어가요." — 적은 내용은 입원 서류에도 그대로 들어가요 — 동떨어진 말
    - 새 값: **"아스피린 효과는 약을 끊어도 일주일쯤 남아요."**
  - decoy [기타] `for your chart` — `for your chart` — 'your aspirin' 자리에 넣으면 'you last took for your chart' 비문
    - 새 값: `your vitamins`

### 5. 입실 전 혈당 측정
- **5.0** `I'm going to check your blood sugar before we go in.` — 들어가기 전에 혈당을 확인해 볼게요.  (모양 FF→PF)
  - 오답1 [기타] "혈당 기계는 아주 작은 편이에요." — 혈당 기계는 아주 작은 편이에요 — 약속 문장에 서술 오답 둘, 동떨어진 말
    - 새 값: **"재기 전에 손가락을 소독솜으로 닦을게요."**
  - 오답2 [기타] "결과는 몇 초 만에 바로 나온답니다." — 결과는 몇 초 만에 바로 나온답니다 — ~답니다
    - 새 값: **"손끝 혈당 결과는 몇 초 만에 나와요."**
  - 빈칸 [정답둘] blood pressure / temperature / blood sugar / pulse (정답 blood sugar) — blood pressure·temperature·pulse — 입실 전에 실제로 재는 활력징후라 넣어 읽어도 장면에서 맞음
    - 새 값: answer `blood sugar` · cholesterol / vitamin D / blood sugar / bone density
  - decoy [기타] `and sign` — `and sign` — 어느 청크 자리에도 맞지 않고 2.4와 같은 decoy
    - 새 값: `your sugar log`
- **5.1** `You'll feel a quick little poke on your finger.` — 손가락에 살짝 콕 찌르는 느낌이 있을 거예요.  (모양 SS→SS)
  - 빈칸 [정답둘] squeeze / tickle / chill / poke (정답 poke) — squeeze — 손가락 채혈은 실제로 손가락을 짜서 피를 모으므로 'a quick little squeeze'도 맞는 말
    - 새 값: answer `poke` · burn / tickle / chill / poke
- **5.2** `Your number looks good — let me tell you what it is.` — 수치가 좋아 보이네요 — 뭔지 말씀드릴게요.  (모양 FF→SF)
  - 오답1 [기타] "숫자는 기계 화면에 곧바로 나타나요." — 숫자는 기계 화면에 곧바로 나타나요 — 같은 틀로 쓸 수 있는데 사실문. 정답이 안심 쪽이라 덜 안심되는 쪽으로(판정 ①)
    - 새 값: **"수치가 조금 높아 보이네요 — 뭔지 말씀드릴게요."**
  - 오답2 [기타] "측정한 숫자는 화면에 크게 표시되어요." — 측정한 숫자는 화면에 크게 표시되어요 — '표시되어요' 어색
    - 새 값: **"혈당 수치는 기계 작은 화면에 금방 떠요."**
  - 빈칸 [기타] guess / change / hide / tell (정답 tell) — guess·change·hide — 'let me guess you what it is'처럼 셋 다 비문이라 걸러짐(hide는 결과를 숨긴다는 말)
    - 새 값: answer `tell` · ask / teach / remind / tell
  - decoy [기타] `on the screen` — `on the screen` — 'looks good' 자리에 넣으면 술어 없는 조각, 어느 자리에도 잘 맞지 않음
    - 새 값: `looks high`
- **5.3** `This is just a quick finger stick before you go back.` — 들어가시기 전에 간단한 손가락 채혈이에요.  (모양 FF→FN)
  - 오답1 [기타] "채혈은 한 방울만 있으면 충분하답니다." — 채혈은 한 방울만 있으면 충분하답니다 — ~답니다
    - 새 값: **"손가락 채혈에는 피 한 방울로 충분해요."**
  - 오답2 [기타] "손가락 끝에서 아주 적은 양만 쓰거든요." — 손가락 끝에서 아주 적은 양만 쓰거든요 — ~거든요, 오답1과 같은 내용
    - 새 값: **"채혈한 자리는 솜으로 잠깐 눌러 드려요."**
  - decoy [기타] `in the room` — `in the room` — 어느 청크 자리에도 맞지 않음, 주제에서 3번
    - 새 값: `a quick blood draw`
- **5.4** `Your blood sugar number today is within a normal range.` — 오늘 혈당 수치는 정상 범위 안에 있어요.  (모양 FF→SF)
  - 오답1 [기타] "오늘 혈당은 하루 중에도 오르내려요." — 오늘 혈당은 하루 중에도 오르내려요 — 같은 틀로 쓸 수 있는데 사실문. 정답이 안심 쪽이라 덜 안심되는 쪽으로(판정 ①)
    - 새 값: **"오늘 혈당 수치는 정상 범위보다 조금 높아요."**
  - 오답2 [기타] "정상 범위는 사람마다 조금씩 다르죠." — 정상 범위는 사람마다 조금씩 다르죠 — ~죠
    - 새 값: **"혈당은 금식하는 동안에도 오르내려요."**
  - decoy [기타] `for lunch` — `for lunch` — lunch 몰림
    - 새 값: `at home`

### 6. 와파린 중단 브릿징
- **6.0** `When did you take your last warfarin dose?` — 와파린 마지막 복용은 언제 하셨어요?  (모양 FF→SF)
  - 오답1 [기타] "와파린은 정기적으로 살피며 쓰는 약입니다." — 와파린은 정기적으로 살피며 쓰는 약입니다 — 질문에 서술 오답 둘, ~니다
    - 새 값: **"와파린 마지막 복용, 달력에 표시하셨어요?"**
  - 오답2 [기타] "와파린 복용 때는 큰 정보예요." — 와파린 복용 때는 큰 정보예요 — 어색한 말
    - 새 값: **"와파린은 피가 굳는 걸 늦춰요."**
  - decoy [기타] `your last meal` — `your last meal` — 어느 청크 자리에 넣어도 'your last your last meal'처럼 비문
    - 새 값: `vitamin dose`
- **6.1** `Have you been giving yourself the heparin shots as planned?` — 계획대로 헤파린 주사를 스스로 놓고 계셨나요?  (모양 FF→SF)
  - 오답1 [기타] "헤파린은 배에 놓는 주사 약으로 맞아요." — 헤파린은 배에 놓는 주사 약으로 맞아요 — 질문에 서술 오답 둘, 어색한 말
    - 새 값: **"계획대로 헤파린 주사를 놓으셨는지 기록이 있으세요?"**
  - 오답2 [기타] "주사 일정을 사전에 확인하곤 한답니다." — 주사 일정을 사전에 확인하곤 한답니다 — ~답니다
    - 새 값: **"헤파린은 와파린을 끊은 사이 혈전을 막아요."**
- **6.2** `When was your last injection?` — 마지막 주사는 언제였나요?  (모양 FF→SF)
  - 오답1 [기타] "주사 때도 메모로 남겨요." — 주사 때도 메모로 남겨요 — 질문에 서술 오답 둘
    - 새 값: **"주사 시각, 휴대폰에 있나요?"**
  - 오답2 [기타] "마지막 주사 때는 중요하답니다." — 마지막 주사 때는 중요하답니다 — ~답니다
    - 새 값: **"주사 시각은 차트에 남겨요."**
  - decoy [기타] `from home` — `from home` — 'injection' 자리에 넣으면 'your last from home' 비문
    - 새 값: `flu shot`
- **6.3** `Tell me exactly when you stopped the warfarin.` — 와파린을 정확히 언제 끊으셨는지 말씀해 주세요.  (모양 SS→SS)
  - 빈칸 [기타] stopped / started / stored / shared (정답 stopped) — stored·shared — stopped·started와 첫 소리(st-·s-)만 닮은 보기
    - 새 값: answer `stopped` · stopped / started / refilled / bought
  - decoy [기타] `how much` — `how much` — 어느 청크 자리에 넣어도 비문('Tell me exactly how much the warfarin')
    - 새 값: `when you refilled`
- **6.4** `I'll note the time of your last shot and check it against the order.` — 마지막 주사 시각을 기록하고 지시와 대조해 볼게요.  (모양 FF→PF)
  - 오답1 [기타] "마지막 주사 내용은 담당 팀이 함께 훑어봐요." — 담당 팀이 함께 훑어봐요 — 약속 문장에 서술 오답 둘. 정답 동사(대조)를 남긴 바로 앞 단계로
    - 새 값: **"마지막 주사 시각을 대조할 지시서를 꺼낼게요."**
  - 오답2 [기타] "지시서는 보관함에서 꺼내서 같이 열람해요." — 지시서는 보관함에서 꺼내서 같이 열람해요 — 어색하고 장면과 동떨어진 말
    - 새 값: **"헤파린은 와파린보다 효과가 빨리 사라져요."**

### 7. DOAC 중단 시점
- **7.0** `Which blood thinner do you take, and when was your last dose?` — 어떤 항응고제를 드시고, 마지막 복용은 언제였나요?  (모양 FF→FS)
  - 오답2 [기타] "마지막으로 복용한 때는 서류에 남겨 둡니다." — 마지막으로 복용한 때는 서류에 남겨 둡니다 — 질문에 서술 오답 둘, ~니다. 둘째 항목을 메모라는 다른 길로 묻는 질문으로
    - 새 값: **"어떤 항응고제를 드시고, 마지막 복용은 메모해 두셨나요?"**
  - decoy [기타] `you took` — `you took` — 'do you take' 자리에 넣으면 'Which blood thinner you took' 비문
    - 새 값: `did you buy`
- **7.1** `Because of your kidneys, the timing matters a lot.` — 신장 때문에 시점이 아주 중요해요.  (모양 FF→FF)
  - 오답1 [기타] "신장 상태는 피를 뽑아 알아봐요." — 신장 상태는 피를 뽑아 알아봐요 — '피를 뽑아 알아봐요'는 어색, 오답2와 함께 다듬음
    - 새 값: **"신장 기능은 혈액 검사로 확인해요."**
  - 오답2 [기타] "성분이 빠지는 속도는 제각각이랍니다." — 성분이 빠지는 속도는 제각각이랍니다 — ~랍니다, 7.4 정답(신장 기능에 따라 약이 남는 시간이 달라져요)과 겹침
    - 새 값: **"약을 끊는 날은 처방한 분이 정해요."**
  - 빈칸 [정답둘] price / brand / flavor / timing (정답 timing) — brand — 신장 기능에 따라 DOAC 종류(약)마다 끊는 시점이 달라 'the brand matters'도 참. price·flavor는 동떨어짐
    - 새 값: answer `timing` · route / packaging / color / timing
  - decoy [정답둘] `too much` — `too much` — 'the timing matters too much'는 ko(아주 중요해요)와 거의 같은 뜻
    - 새 값: `, the price`
- **7.2** `Let me confirm this with the anesthesia team.` — 이걸 마취팀과 확인해 볼게요.  (모양 FF→PF)
  - 오답1 [기타] "마취팀은 곁을 지켜 줘요." — 마취팀은 곁을 지켜 줘요 — 약속 문장에 서술 오답 둘, 장면과 동떨어진 말. 정답 동사(확인)를 남긴 앞 단계로
    - 새 값: **"확인하기 전에 메모부터 할게요."**
  - 오답2 [기타] "마취팀은 미리 얼굴을 보러 와요." — 마취팀은 미리 얼굴을 보러 와요 — 장면과 동떨어진 말
    - 새 값: **"마취팀이 끊은 시점을 봐요."**
  - 빈칸 [기타] argue / confirm / bargain / dispute (정답 confirm) — argue·bargain·dispute — 다투는 말 셋이라 장면과 동떨어져 걸러짐
    - 새 값: answer `confirm` · schedule / confirm / print / rush
  - decoy [안전] `with the pharmacy` — `with the pharmacy` — 조립하면 마취팀 대신 약국과 확인(확인 대상 바꾸기), 11.2와 같은 decoy
    - 새 값: `by email`
- **7.3** `Tell me exactly which type of blood thinner it is.` — 정확히 어떤 종류의 항응고제인지 말씀해 주세요.  (모양 SS→SS)
  - 빈칸 [기타] type / flavor / shape / weight (정답 type) — flavor·weight — 항응고제 종류를 묻는 자리에 동떨어진 말
    - 새 값: answer `type` · type / batch / shape / size
- **7.4** `Your kidney function changes how long the drug stays in your body.` — 신장 기능에 따라 약물이 몸에 남아 있는 시간이 달라져요.  (모양 FF→FS)
  - 오답2 [기타] "신장 기능은 혈액 채취 결과로 가늠하곤 합니다." — 신장 기능은 혈액 채취 결과로 가늠하곤 합니다 — ~니다. 남는 시간을 듣기 시작하는 시간으로만 바꾼 같은 틀로
    - 새 값: **"신장 기능에 따라 약물이 듣기 시작하는 시간이 달라져요."**
- **order** [기타] 3↔4 교환이 자연스러움('마취팀과 확인할게요. 신장 기능이 약이 남는 시간을 바꾸거든요'). 4줄이 3줄의 '더 오래 남음'을 가리키게
  - 4줄 "Let me confirm this with the anesthesia team." → **"Since it can stay longer, let me confirm the timing with the anesthesia team."** (ko: 약이 더 오래 남을 수 있으니 마취팀과 시점을 확인할게요)
  - why → 종류와 마지막 복용을 묻고, 신장 때문에 시점이 중요하다고 하고, 신장이 약이 남는 시간을 바꾼다고 설명한 뒤, 그래서 마취팀과 시점을 확인해요.

### 8. 메트포르민 조영 병용
- **8.0** `When did you last take your metformin?` — 메트포르민을 마지막으로 언제 드셨어요?  (모양 FF→SF)
  - 오답1 [기타] "메트포르민은 당뇨를 관리할 때 먹는 알약이에요." — 메트포르민은 당뇨를 관리할 때 먹는 알약이에요 — 질문에 서술 오답 둘, 두 오답 모두 정답보다 김. 같은 항목(마지막 복용)을 메모라는 다른 길로 묻는 질문으로
    - 새 값: **"메트포르민 마지막 복용, 메모해 두셨어요?"**
  - 오답2 [기타] "마지막으로 먹은 시점은 차트에 남겨 둡니다." — 마지막으로 먹은 시점은 차트에 남겨 둡니다 — ~니다
    - 새 값: **"메트포르민은 혈당을 낮추는 약이에요."**
  - decoy [기타] `your lunch` — `your lunch` — lunch 몰림(9번)
    - 새 값: `your fish oil`
- **8.1** `We may hold it around the time of the contrast dye.` — 조영제를 쓰는 시간 즈음에는 중단할 수도 있어요.  (모양 FF→FF)
  - decoy [기타] `of the lunch` — `of the lunch` — lunch 몰림, 'the time of the lunch' 어색
    - 새 값: `of the MRI`
- **8.2** `I'll flag this with the team before we proceed.` — 진행하기 전에 팀에 알릴게요.  (모양 FF→PF)
  - 오답1 [기타] "팀은 약 목록을 나란히 훑어봐요." — 팀은 약 목록을 나란히 훑어봐요 — 약속 문장에 서술 오답 둘. 정답 동사(알리다)를 남긴 앞 단계로
    - 새 값: **"팀에 알리기 전에 내용을 정리할게요."**
  - 오답2 [기타] "전한 사항은 차트로 남죠." — 전한 사항은 차트로 남죠 — ~죠
    - 새 값: **"조영제는 신장으로 빠져요."**
  - 빈칸 [기타] fix / finish / flag / file (정답 flag) — fix·finish·file — flag와 첫 소리(f-)만 닮은 보기라 소리로 걸러짐
    - 새 값: answer `flag` · copy / mail / flag / file
  - decoy [안전] `after lunch` — `after lunch` — 보고를 점심 뒤로 미루는 시각 조각(조영 전에 알릴 일), lunch 몰림
    - 새 값: `start the dye`
- **8.3** `Metformin and contrast dye together can be hard on your kidneys.` — 메트포르민과 조영제를 같이 쓰면 신장에 부담이 될 수 있어요.  (모양 FF→FF)
  - 오답1 [기타] "메트포르민은 당뇨가 있는 분들이 흔히 처방받는 약품이죠." — …처방받는 약품이죠 — ~죠, '약품' 되풀이
    - 새 값: **"메트포르민은 당뇨가 있는 분들이 흔히 처방받는 약이에요."**
- **8.4** `I'm reporting this so the team can adjust the plan safely.` — 팀이 계획을 안전하게 조정할 수 있도록 이걸 보고할게요.  (모양 FN→SN)
  - 오답1 [기타] "보고한 내용은 팀 전체가 확인해서 다듬어져요." — 보고한 내용은 팀 전체가 확인해서 다듬어져요 — 같은 틀로 쓸 수 있는데 사실문. 보고 목적의 대상(계획→일정)만 바꾼 같은 틀로
    - 새 값: **"팀이 일정을 안전하게 조정할 수 있도록 이걸 보고할게요."**
  - 빈칸 [정답둘] rewrite / copy / file / adjust (정답 adjust) — rewrite — 'so the team can rewrite the plan'은 계획을 고친다는 뜻이라 adjust와 거의 같음
    - 새 값: answer `adjust` · print / copy / file / adjust
  - decoy [기타] `so they can print` — `so they can print` — 어느 청크 자리에 넣어도 비문
    - 새 값: `the bed height safely`
- **order** [기타] 3↔4 교환이 자연스러움('팀에 보고할게요. 같이 쓰면 신장에 부담이 될 수 있어서예요'). 4줄이 3줄의 위험을 가리키게
  - 4줄 "I'm reporting this so the team can adjust the plan safely." → **"Given that risk, I'm reporting this so the team can adjust the plan."** (ko: 그런 위험이 있으니 팀이 계획을 조정할 수 있게 보고할게요)
  - why → 마지막 복용을 묻고, 조영제 때 중단할 수 있다고 알리고, 신장 부담이라는 이유를 설명한 뒤, 그 위험 때문에 팀에 보고해요.

### 9. 인슐린 펌프 착용
- **9.0** `Can you show me where your pump is placed?` — 펌프가 어디에 있는지 보여주시겠어요?  (모양 SF→SF)
  - 빈칸 [정답둘] pump / pen / wire / tube (정답 pump) — tube — 펌프 주입관이 어디 꽂혔는지 보여 달라는 말도 이 장면에서 맞음
    - 새 값: answer `pump` · pump / pen / wire / bag
  - decoy [기타] `on your arm` — `on your arm` — 어느 청크 자리에 넣어도 비문('show me on your arm your pump is placed')
    - 새 값: `your sensor`
- **9.1** `What's your current basal rate set to?` — 현재 기저 주입률이 어떻게 설정되어 있나요?  (모양 FF→SF)
  - 오답1 [기타] "기저 주입률은 하루 종일 조금씩 들어가는 양이죠." — 기저 주입률은 하루 종일 조금씩 들어가는 양이죠 — 질문에 서술 오답 둘, ~죠. 같은 항목을 화면으로 보자는 질문으로
    - 새 값: **"현재 기저 주입률을 펌프 화면에서 같이 볼까요?"**
  - 오답2 [기타] "펌프 설정은 화면을 열면 곧 확인돼요." — 펌프 설정은 화면을 열면 곧 확인돼요 — '열면 곧 확인돼요' 어색, 오답1 내용을 다듬어 옮김
    - 새 값: **"기저 주입률은 종일 조금씩 들어가요."**
- **9.2** `The team will decide whether to keep it running or switch over.` — 계속 작동시킬지 다른 방법으로 바꿀지는 팀이 결정할 거예요.  (모양 FF→FF)
  - 오답2 [기타] "펌프 설정은 사용하시는 분마다 달라서 따로 정리해 둡니다." — …따로 정리해 둡니다 — ~니다, 장면과 동떨어진 말
    - 새 값: **"펌프를 끄면 다른 방법으로 인슐린을 이어서 드려요."**
  - decoy [기타] `the nurse` — `the nurse` — 어느 청크 자리에도 맞지 않고 '간호사가 정한다'는 쪽(팀·처방자 몫)을 떠올리게 함
    - 새 값: `or pause it`
- **9.3** `Let's check the pump site and make sure it's secure.` — 펌프 부위를 확인하고 잘 고정되어 있는지 볼게요.  (모양 SS→PF)
  - 오답1 [안전] "펌프 부위를 확인하고 깨끗한지 볼게요." — …깨끗한지 볼게요 — 확인할 것(고정)을 청결로 바꿈(확인 대상 바꾸기)
    - 새 값: **"확인할 펌프 부위가 보이게 옷을 걷을게요."**
  - 오답2 [안전] "펌프 부위를 확인하고 날짜가 맞는지 볼게요." — …날짜가 맞는지 볼게요 — 같은 이유(고정 확인이 빠짐)
    - 새 값: **"펌프 바늘 자리는 보통 이삼일마다 바꿔 꽂아요."**
  - 빈칸 [정답둘] wet / secure / warm / clean (정답 secure) — clean — 'make sure it's clean'도 부위 점검에서 실제로 확인하는 말. wet은 넣어 읽으면 부위를 적시라는 말이 됨
    - 새 값: answer `secure` · labeled / secure / warm / charged
  - decoy [기타] `and clean it` — `and clean it` — 어느 청크 자리에 넣어도 비문
    - 새 값: `the pump screen`
- **9.4** `I'll write down your settings before we talk to the team.` — 팀과 이야기하기 전에 설정값을 적어 둘게요.  (모양 FF→SF)
  - 오답1 [기타] "설정값은 팀에 전달할 때 요긴하게 쓰인답니다." — 설정값은 팀에 전달할 때 요긴하게 쓰인답니다 — ~답니다, 약속 문장에 서술 오답 둘. 기록 방식(적기→사진)만 바꾼 같은 틀로(판정 ②)
    - 새 값: **"팀과 이야기하기 전에 설정값을 사진으로 찍어 둘게요."**

### 10. 상시 스테로이드 복용
- **10.0** `How long have you been taking steroids?` — 스테로이드를 얼마나 오래 복용해 오셨어요?  (모양 FF→SF)
  - 오답1 [기타] "스테로이드는 염증을 줄여 주는 약입니다." — 스테로이드는 염증을 줄여 주는 약입니다 — 질문에 서술 오답 둘, ~니다(내용은 오답2로 옮겨 해요체로)
    - 새 값: **"스테로이드를 처음 드신 해가 기억나세요?"**
  - 오답2 [기타] "복용 기간은 계획을 세우는 기준이 돼요." — 복용 기간은 계획을 세우는 기준이 돼요 — '계획' 되풀이, 질문에 서술
    - 새 값: **"스테로이드는 염증을 줄여 주는 약이에요."**
  - 빈칸 [기타] How often / How old / How long / How far (정답 How long) — How old·How far — 넣으면 비문이라 걸러짐. 빈칸을 taking으로
    - 새 값: answer `taking` · storing / ordering / taking / mixing
  - decoy [기타] `for a week` — `for a week` — 어느 청크 자리에 넣어도 비문
    - 새 값: `taking vitamins`
- **10.1** `What's your usual daily dose?` — 평소 매일 드시는 용량이 어떻게 되나요?  (모양 FF→SF)
  - 오답1 [기타] "용량은 처방전에도 분명히 쓰여 있답니다." — 용량은 처방전에도 분명히 쓰여 있답니다 — 질문에 서술 오답 둘, ~답니다, 두 오답 모두 정답보다 김
    - 새 값: **"평소 매일 드시는 용량이 약병에 적혀 있나요?"**
  - 오답2 [기타] "이 약은 오늘 아침에도 챙겨 보는 약품입니다." — 이 약은 오늘 아침에도 챙겨 보는 약품입니다 — ~니다, 동떨어진 말
    - 새 값: **"스테로이드는 서서히 줄여서 끊어요."**
  - decoy [기타] `your last` — `your last` — 'What's your usual' 자리에 넣으면 비문
    - 새 값: `What's your lowest`
- **10.2** `I'll let the team know you may need a stress dose.` — 스트레스 용량이 필요할 수도 있다고 팀에 알려 둘게요.  (모양 FF→PF)
  - 오답1 [기타] "수술은 몸에 상당한 스트레스가 되는 경험이에요." — 수술은 몸에 상당한 스트레스가 되는 경험이에요 — 약속 문장에 서술 오답 둘. 정답 동사(알리다)를 남긴 앞 단계로
    - 새 값: **"팀에 알릴 평소 용량과 기간을 메모해 둘게요."**
  - 빈칸 [정답둘] stress / double / night / spare (정답 stress) — double — 스트레스 용량은 흔히 평소의 두세 배라 'may need a double dose'도 거의 같은 말(용량을 말하는 간호사 몫 밖의 말이기도)
    - 새 값: answer `stress` · stress / trial / night / spare
  - decoy [기타] `with the doctor` — `with the doctor` — 어느 청크 자리에 넣어도 비문
    - 새 값: `a sleep aid`
- **10.3** `Tell me which steroid you take and for how long.` — 어떤 스테로이드를 얼마나 오래 드셨는지 말씀해 주세요.  (모양 FF→SF)
  - 오답1 [기타] "스테로이드는 먹는 약도 있고 주사로 쓰기도 한답니다." — 스테로이드는 먹는 약도 있고 주사로 쓰기도 한답니다 — ~답니다, 요청 문장에 서술 오답 둘. 전달 방식만 바꾼 같은 틀로
    - 새 값: **"어떤 스테로이드를 얼마나 오래 드셨는지 적어 주세요."**
  - 오답2 [기타] "프레드니손도 스테로이드에 속하는 약품이에요." — …속하는 약품이에요 — '약품' 되풀이(4번)
    - 새 값: **"프레드니손도 스테로이드에 속하는 약이에요."**
  - 빈칸 [정답둘] vitamin / steroid / antibiotic / painkiller (정답 steroid) — painkiller·antibiotic — 어떤 진통제·항생제를 얼마나 드셨는지도 수술 전에 실제로 묻는 말(2.0·3.0·5.0과 같은 판정). 빈칸을 take로
    - 새 값: answer `take` · store / take / sell / mix
- **10.4** `Missing a stress dose today could put you at risk.` — 오늘 스트레스 용량을 놓치면 위험해질 수 있어요.  (모양 FF→FF)
  - 오답2 [안전] "오늘 아침 약 계획은 이미 확인해 두었어요." — 오늘 아침 약 계획은 이미 확인해 두었어요 — 확인을 끝냈다는 잘못된 안심
    - 새 값: **"오래 드신 스테로이드는 몸의 스트레스 반응을 줄여요."**
  - 빈칸 [기타] Mixing / Moving / Marking / Missing (정답 Missing) — Mixing·Moving·Marking — 소리만 닮은 말(M-ing)이라 모양으로 걸러짐
    - 새 값: answer `Missing` · Charting / Labeling / Pricing / Missing

### 11. 항혈소판 중단 심장 위험
- **11.0** `I understand you're worried about stopping your heart medicine.` — 심장약을 끊는 게 걱정되신다는 거 이해해요.  (모양 SS→SS)
  - decoy [기타] `about your medicine` — `about your medicine` — 어느 청크 자리에 넣어도 'about stopping about your medicine' 비문
    - 새 값: `your blood pressure pills`
- **11.1** `The team weighs your clot risk against bleeding during surgery.` — 팀은 수술 중 혈전 위험과 출혈 위험을 함께 저울질해요.  (모양 FF→FF)
  - 오답1 [기타] "혈전은 혈관 안에 생기는 굳은 덩어리랍니다." — 혈전은 혈관 안에 생기는 굳은 덩어리랍니다 — ~랍니다
    - 새 값: **"혈전은 혈관 안에서 피가 굳어 생긴 덩어리예요."**
- **11.2** `Let me confirm the plan with your cardiologist and anesthesia.` — 심장내과 선생님과 마취팀에 계획을 확인해 볼게요.  (모양 FF→PF)
  - 오답1 [기타] "심장내과는 심장 질환을 전문으로 보는 과랍니다." — 심장내과는 심장 질환을 전문으로 보는 과랍니다 — 약속 문장에 서술 오답 둘, ~랍니다. 정답 동사를 남긴 앞 단계로
    - 새 값: **"심장내과에 확인하기 전에 복용약 목록을 챙길게요."**
  - 오답2 [기타] "마취팀은 중간에 상태를 쭉 살펴본답니다." — 마취팀은 중간에 상태를 쭉 살펴본답니다 — ~답니다
    - 새 값: **"심장내과는 심장약과 스텐트를 맡는 과예요."**
  - decoy [안전] `with the pharmacy` — `with the pharmacy` — 조립하면 심장내과 대신 약국과 계획 확인(확인 대상 바꾸기)
    - 새 값: `the room number`
- **11.4** `I'll check back with your surgeon before we change anything.` — 뭔가 바꾸기 전에 집도의께 다시 확인해 볼게요.  (모양 FF→NF)
  - 오답1 [기타] "집도의는 직접 메스를 잡는 담당 의사랍니다." — 집도의는 직접 메스를 잡는 담당 의사랍니다 — ~랍니다, 약속 문장에 서술 오답 둘
    - 새 값: **"집도의 답을 듣고 다시 말씀드릴게요."**
  - 오답2 [안전] "바꾸기 전에 오늘 계획을 한 번 더 살펴요." — 바꾸기 전에 오늘 계획을 한 번 더 살펴요 — 집도의 확인을 혼자 다시 보기로 바꿈(확인 주체 바꾸기)
    - 새 값: **"집도의는 수술을 직접 맡는 의사예요."**
  - decoy [안전] `after lunch` — `after lunch` — 확인을 점심 뒤로 미루는 시각 조각, lunch 몰림
    - 새 값: `with your dentist`
- **order** [기타] 3↔4 교환이 자연스러움(집도의 확인을 말한 뒤 'For that, let me confirm…'도 이어짐). 4줄이 3줄의 두 과를 가리키게
  - 4줄 "I'll check back with your surgeon before we change anything." → **"Along with them, I'll check with your surgeon before we change anything."** (ko: 그분들과 함께 뭔가 바꾸기 전에 집도의께도 확인할게요)
  - why → 걱정을 인정하고, 혈전과 출혈을 함께 따진다고 설명하고, 그래서 심장내과와 마취팀에 확인하겠다고 한 뒤, 그분들과 함께 집도의께도 확인한다고 해요.

### 12. 금식 중 저혈당 증상
- **12.0** `Tell me exactly how you're feeling right now.` — 지금 정확히 어떤 느낌인지 말씀해 주세요.  (모양 FF→SF)
  - 오답1 [기타] "저는 지금 곁에서 지켜보는 중이에요." — 저는 지금 곁에서 지켜보는 중이에요 — 요청 문장에 서술 오답 둘. 전달 방식만 바꾼 같은 틀로
    - 새 값: **"지금 정확히 어떤 느낌인지 손으로 가리켜 주세요."**
  - 오답2 [기타] "이곳은 대기실이라 챙겨 보기 좋아요." — 이곳은 대기실이라 챙겨 보기 좋아요 — 장면과 동떨어진 말
    - 새 값: **"금식 중에는 혈당이 내려가기 쉬워요."**
- **12.1** `I'm going to check your blood sugar right away.` — 지금 바로 혈당을 확인해 볼게요.  (모양 FF→PF)
  - 오답1 [기타] "혈당은 손가락 끝에서 간단히 재 봐요." — 혈당은 손가락 끝에서 간단히 재 봐요 — 약속 문장에 서술 오답 둘. 정답 동사(혈당 재기)를 관형절에 남긴 바로 앞 단계(장비 가져오기)로
    - 새 값: **"혈당 잴 기계를 바로 가져올게요."**
  - 빈칸 [기타] check / weigh / wrap / store (정답 check) — weigh·wrap·store — 혈당에 붙지 않는 동사라 동떨어짐
    - 새 값: answer `check` · check / chart / print / graph
- **12.2** `Stay with me — we'll treat this quickly if it's low.` — 제 곁에 계세요 — 낮으면 빠르게 처치할게요.  (모양 FN→FP)
  - 오답2 [안전] "재 본 값은 나오는 대로 말씀드릴게요." — 재 본 값은 나오는 대로 말씀드릴게요 — 낮으면 처치할 자리를 값 알려 주기로 바꿈(처치를 설명으로). 저작자 표는 사실문
    - 새 값: **"제 곁에 계세요 — 낮으면 드릴 포도당을 꺼낼게요."**
  - decoy [안전] `in a minute` — `in a minute` — 넣으면 'we'll treat this in a minute' — 저혈당 처치를 미룸
    - 새 값: `with juice`
- **12.3** `Shaky and sweaty can mean your sugar is dropping fast.` — 떨리고 땀나는 건 혈당이 빠르게 떨어지고 있다는 뜻일 수 있어요.  (모양 FF→FF)
  - 빈칸 [정답둘] Thirsty / Itchy / Chilly / Shaky (정답 Shaky) — Chilly — 식은땀(clammy)은 저혈당 신호라 'Chilly and sweaty'도 이 장면에서 맞는 말
    - 새 값: answer `Shaky` · Thirsty / Itchy / Bloated / Shaky
  - decoy [기타] `at night` — `at night` — 어느 청크 자리에 넣어도 비문
    - 새 값: `your pressure`
- **12.4** `I'm reporting a low blood sugar to the team right now.` — 지금 바로 낮은 혈당을 팀에 보고할게요.  (모양 FF→FF)
  - decoy [안전] `to your doctor` — `to your doctor` — 조립하면 팀 대신 담당 의사에게 보고(위기 보고 대상 바꾸기)
    - 새 값: `over the intercom`
- **order** [기타] 2↔3 교환이 자연스러움(느낌을 물은 뒤 'That's because shaky and sweaty…'로 설명하고 혈당을 재도 됨). 3줄이 2줄의 '재기(it)'를 가리키게
  - 3줄 "That's because shaky and sweaty can mean your sugar is dropping fast." → **"I'm checking it because shaky and sweaty can mean it's dropping fast."** (ko: 떨리고 땀나는 건 혈당이 빠르게 떨어진다는 뜻일 수 있어서 재는 거예요)
  - why → 지금 느낌을 묻고, 혈당을 바로 재겠다고 하고, 증상 때문에 잰다고 설명한 뒤, 낮으면 팀에 바로 보고해요.

### 13. 한약·보조제 출혈 위험
- **13.0** `Even herbal supplements can matter before surgery.` — 한약이나 보조제도 수술 전에는 중요할 수 있어요.  (모양 FF→FF)
  - 오답1 [기타] "보조제 성분은 병 겉면 라벨에 쓰여 있답니다." — 보조제 성분은 병 겉면 라벨에 쓰여 있답니다 — ~답니다
    - 새 값: **"한약은 성분이 여러 가지라 하나씩 살펴요."**
  - 빈칸 [정답둘] herbal / liquid / sweet / bitter (정답 herbal) — liquid — 'Even X supplements can matter'는 형용사를 무엇으로 바꿔도 참(액상 보조제도 중요함). 빈칸을 matter(w-matter)로
    - 새 값: answer `matter` · matter / expire / spoil / melt
  - decoy [기타] `before lunch` — `before lunch` — lunch 몰림
    - 새 값: `for your skin`
- **13.2** `Some of these can increase bleeding, so we need to know.` — 이 중 일부는 출혈을 늘릴 수 있어서 알아야 해요.  (모양 SS→SF)
  - 오답1 [안전] "이 중 일부는 알레르기를 일으킬 수 있어서 알아야 해요." — …알레르기를 일으킬 수 있어서 — 묻는 까닭(출혈 위험)을 다른 위험으로 바꿈(위험 종류 바꾸기)
    - 새 값: **"이 중 일부는 출혈을 늘릴 수 있어서 따로 봐야 해요."**
  - 오답2 [정답둘] "이 중 일부는 약효를 바꿀 수 있어서 알아야 해요." — …약효를 바꿀 수 있어서 — 보조제가 약효를 바꾸는 것도 참이라 정답과 함께 맞는 말이고, 출혈 위험이 빠짐
    - 새 값: **"보조제는 복용 목록에서 빠지기 쉬워요."**
  - decoy [기타] `in your tea` — `in your tea` — 어느 청크 자리에 넣어도 비문
    - 새 값: `Some of your snacks`
- **13.4** `I'll write down anything that raises your bleeding risk.` — 출혈 위험을 높이는 게 있으면 적어 둘게요.  (모양 FF→SF)
  - 오답1 [기타] "정리한 목록은 팀에 그대로 넘어가요." — 정리한 목록은 팀에 그대로 넘어가요 — 약속 문장에 서술 오답 둘. 기록 방식(적기→표시)만 바꾼 같은 틀로(판정 ②)
    - 새 값: **"출혈 위험을 높이는 게 있으면 따로 표시해 둘게요."**
  - decoy [기타] `your name` — `your name` — 어느 청크 자리에 넣어도 비문
    - 새 값: `your energy`
- **order** [기타] 2↔3 교환이 자연스러움('보조제도 중요해요. 이 중 일부는 출혈을 늘려요. 전부 말씀해 주세요'). 3줄이 2줄의 목록을, 4줄이 3줄의 위험을 가리키게
  - 3줄 "Some of these can increase bleeding, so we need to know." → **"Some of what you list can increase bleeding, so we need to know."** (ko: 말씀하신 것 중 일부는 출혈을 늘릴 수 있어서 알아야 해요)
  - 4줄 "I'll write down whatever you tell me that raises your bleeding risk." → **"Because of that risk, I'll write down each one you mention."** (ko: 그런 위험이 있으니 말씀하시는 걸 하나씩 적어 둘게요)
  - why → 보조제도 중요하다고 알리고, 드시는 걸 전부 묻고, 말씀하신 것 중 일부가 출혈을 늘릴 수 있다고 이유를 말한 뒤, 그 위험 때문에 하나씩 적어요.

### 14. 약물 중단 지시 미이행
- **14.0** `The patient in bed 4 didn't hold his blood thinner as ordered.` — 4번 침상 환자분이 지시대로 항응고제를 중단하지 않으셨어요.  (모양 FF→FF)
  - 오답1 [기타] "중단 지시는 전날에 미리 안내를 드렸던 것이랍니다." — 중단 지시는 전날에 미리 안내를 드렸던 것이랍니다 — ~랍니다(동료에게 하는 말로도 어색). 상태 보고라 사실 둘 유지
    - 새 값: **"그분 차트에는 항응고제 중단 지시가 분명히 적혀 있었어요."**
  - 오답2 [기타] "그분은 오늘 일정에 잡혀 대기실에서 기다리는 분이에요." — 그분은 오늘 일정에 잡혀 대기실에서 기다리는 분이에요 — 어색한 말을 다듬음
    - 새 값: **"그분은 지금 대기실 4번 침상에서 순서를 기다리고 계세요."**
  - decoy [안전] `in bed 6` — `in bed 6` — 조립하면 'The patient in bed 6…' — 다른 환자를 가리킴
    - 새 값: `as he planned`
- **14.1** `He took a full dose about six hours ago.` — 약 여섯 시간 전에 전체 용량을 복용하셨어요.  (모양 FF→FF)
  - decoy [기타] `a day later` — `a day later` — 어느 청크 자리에 넣어도 비문('He took a day later ago')
    - 새 값: `a full breakfast`
- **14.2** `I wanted to flag this before the case moves forward.` — 수술 건이 진행되기 전에 이걸 알리고 싶었어요.  (모양 FF→FF)
  - 오답1 [기타] "수술 건은 오늘 일정에 이미 포함됩니다." — 수술 건은 오늘 일정에 이미 포함됩니다 — ~니다
    - 새 값: **"항응고제 중단 지시는 대개 수술 며칠 전에 나가요."**
  - 오답2 [기타] "알린 사항은 차트로 그대로 옮겨 둔답니다." — 알린 사항은 차트로 그대로 옮겨 둔답니다 — ~답니다
    - 새 값: **"이런 일은 나중에 사건 보고서로도 남겨요."**
  - 빈칸 [기타] flag / fix / file / fold (정답 flag) — fix·file·fold — flag와 첫 소리(f-)만 닮은 보기 넷, fold는 장면과 동떨어짐
    - 새 값: answer `flag` · flag / tape / scan / type
  - decoy [안전] `after the case` — `after the case` — 넣으면 'flag this after the case moves forward' — 보고를 수술 뒤로 미룸
    - 새 값: `to flag his labs`
- **14.3** `Let's confirm exactly when he took his last dose.` — 마지막 복용이 정확히 언제였는지 확인해 봐요.  (모양 FF→PF)
  - 오답1 [기타] "복용 시점은 이후 판단에 쓰이는 정보예요." — 복용 시점은 이후 판단에 쓰이는 정보예요 — 제안 문장에 서술 오답 둘. 정답 동사(확인)를 남긴 앞 단계로
    - 새 값: **"마지막 복용을 확인하기 전에 복용약 목록을 출력해 봐요."**
  - 오답2 [기타] "정확한 때는 본인 기억에 많이 달렸어요." — 정확한 때는 본인 기억에 많이 달렸어요 — 어색한 말
    - 새 값: **"복용한 지 얼마나 됐는지가 중요해요."**
  - 빈칸 [기타] dispute / debate / bet / confirm (정답 confirm) — debate·bet — 다투거나 내기하는 말이라 장면과 동떨어짐
    - 새 값: answer `confirm` · guess / announce / dispute / confirm
  - decoy [안전] `with the nurse` — `with the nurse` — 넣으면 'Let's confirm with the nurse he took…' — 확인 주체를 다른 간호사로 바꿈
    - 새 값: `his heart pills`
- **14.4** `I'll report this to the surgeon and anesthesia right now.` — 지금 바로 집도의와 마취팀에 보고할게요.  (모양 FF→NF)
  - 오답1 [기타] "마취팀은 중간에 호흡과 혈압을 살펴요." — 마취팀은 중간에 호흡과 혈압을 살펴요 — 마취과 의사 앞에서 마취팀을 3인칭으로 부름, 약속 문장에 서술 오답 둘. 보고 뒤 단계로
    - 새 값: **"집도의께 보고한 내용은 기록에 남길게요."**
  - 오답2 [기타] "보고를 올린 시점은 기록지에 옮겨 둡니다." — 보고를 올린 시점은 기록지에 옮겨 둡니다 — ~니다
    - 새 값: **"보고는 미루지 않는 게 원칙이에요."**
  - decoy [안전] `in a while` — `in a while` — 넣으면 'I'll report this … in a while' — 보고를 미룸
    - 새 값: `in person`
- **order** [기타] 대화 상대가 마취과 의사인데 3줄이 'report this to the surgeon and anesthesia'로 상대를 3인칭으로 부르고, 4줄 'After I report this, let's confirm…'는 보고할 상대 앞에서 보고 뒤로 확인을 미룸. 3줄이 2줄의 복용을, 4줄이 대화(telling you)를 가리키게
  - 3줄 "I'll report this to the surgeon and anesthesia right now." → **"Because of that dose, I wanted to flag this before the case moves forward."** (ko: 그 복용 때문에 수술 건이 진행되기 전에 알리고 싶었어요, note: 목적, icon: bell)
  - 4줄 "After I report this, let's confirm exactly when he took that dose." → **"Right after telling you, I'll let the surgeon know too."** (ko: 선생님께 말씀드리고 바로 집도의께도 알릴게요, note: 보고, icon: siren)
  - why → 누가 지시를 안 지켰는지 말하고, 복용 내용을 알리고, 그 복용 때문에 진행 전에 알린다고 한 뒤, 이어서 집도의께도 바로 알린다고 해요.

### 15. 항응고제 미중단 응급 출혈
- **15.0** `He didn't hold his warfarin and he's bleeding more than expected.` — 와파린을 중단하지 않으셨고, 예상보다 출혈이 많아요.  (모양 FF→FF)
  - 오답1 [기타] "와파린은 혈액이 굳는 속도를 늦추는 약입니다." — 와파린은 혈액이 굳는 속도를 늦추는 약입니다 — ~니다(6.0 오답과 같은 내용)
    - 새 값: **"와파린은 비타민 K에 기대는 응고 인자를 줄여요."**
  - 오답2 [기타] "진행되는 동안 출혈량을 쉬지 않고 계속 재 봅니다." — 진행되는 동안 출혈량을 쉬지 않고 계속 재 봅니다 — ~니다, 15.3 오답(출혈량 가늠)과 겹침
    - 새 값: **"와파린 복용 중에는 응고 검사를 정기적으로 해요."**
- **15.1** `Can we get vitamin K and reversal agent to the room now?` — 지금 비타민 K와 역전제를 방으로 가져올 수 있을까요?  (모양 FF→PF)
  - 오답1 [기타] "비타민 K는 와파린 효과를 되돌릴 때 쓰는 약입니다." — 비타민 K는 와파린 효과를 되돌릴 때 쓰는 약입니다 — 질문(요청)에 서술 오답 둘, ~니다. 정답 동사(가져오다)를 남긴 바로 앞 단계(부르기)로
    - 새 값: **"비타민 K와 역전제를 가져올 사람을 불러 줄래요?"**
  - 오답2 [기타] "역전제는 다른 약의 효과를 반대로 되돌리는 약품이에요." — 역전제는 다른 약의 효과를 반대로 되돌리는 약품이에요 — '약품' 되풀이, 내용이 막연함
    - 새 값: **"비타민 K는 와파린의 작용을 천천히 되돌려요."**
- **15.2** `I'll draw a stat coag panel and stay on it.` — 응고 패널을 즉시 뽑고 계속 지켜볼게요.  (모양 FF→FP)
  - 오답2 [기타] "채혈 결과는 팀에 곧장 전해져요." — 채혈 결과는 팀에 곧장 전해져요 — 약속 문장에 서술 오답 둘. 정답 동사(뽑다)를 관형절에 남긴 바로 앞 단계(튜브 챙기기)로
    - 새 값: **"응고 패널 뽑을 튜브를 바로 챙길게요."**
  - 빈칸 [안전] draw / read / hold / wipe (정답 draw) — hold — 넣으면 'I'll hold a stat coag panel' — 응급 응고 검사를 보류
    - 새 값: answer `draw` · draw / read / spin / wipe
  - decoy [기타] `and a gas` — `and a gas` — 어느 청크 자리에도 바꿔 넣을 수 없음
    - 새 값: `a stat CBC`
- **15.3** `He's bleeding more than we expected for this case.` — 이번 수술 건에서 예상보다 출혈이 더 많아요.  (모양 FF→FF)
  - 빈칸 [정답둘] hoped / expected / needed / ordered (정답 expected) — hoped — 'more than we hoped'도 같은 뜻으로 자연스러움
    - 새 값: answer `expected` · charted / expected / needed / ordered
- **15.4** `Let's get blood products ready in case we need them fast.` — 급하게 필요할 수 있으니 혈액 제제를 준비해 둘게요.  (모양 FF→NF)
  - 오답1 [기타] "혈액 제제는 혈액은행에서 맞춰서 보내 줘요." — 혈액 제제는 혈액은행에서 맞춰서 보내 줘요 — 약속 문장에 서술 오답 둘. 뒤 단계로
    - 새 값: **"혈액 제제 준비 상황을 바로 알려 드릴게요."**
  - 빈칸 [기타] clean / dry / quiet / ready (정답 ready) — clean·dry·quiet — 혈액 제제에 붙지 않는 말이라 동떨어짐
    - 새 값: answer `ready` · billed / sorted / weighed / ready
  - decoy [기타] `if it stops` — `if it stops` — 어느 청크 자리에 넣어도 비문
    - 새 값: `warm blankets`
- **order** [안전] 4줄 'in case the panel shows we need them fast' — 출혈이 진행 중인데 혈액 제제 준비를 검사 결과에 묶음(TASK 10 조건부·시간 묶기). 결과를 기다리지 않게
  - 4줄 "Let's get blood products ready in case the panel shows we need them fast." → **"Along with the panel, let's get blood products ready in case we need them fast."** (ko: 패널과 함께 급히 필요할 수 있으니 혈액 제제도 준비해 둬요)
  - why → 상태를 보고하고, 지금 필요한 약을 요청하고, 그동안 응고 검사를 바로 뽑고, 검사와 함께 혈액 제제도 준비해요.

### 16. 심한 고혈당·DKA 의심
- **16.0** `His glucose is over 400 with ketones and he's breathing fast.` — 혈당이 400을 넘고 케톤도 있고 숨을 빠르게 쉬고 있어요.  (모양 FF→FF)
  - 오답2 [기타] "빠른 호흡은 몸이 산을 내보내려는 반응일 수도 있죠." — …반응일 수도 있죠 — ~죠
    - 새 값: **"빠른 호흡은 몸이 산을 내보내려는 반응일 수 있어요."**
- **16.1** `I'm concerned this could be DKA.` — 이게 DKA일까 봐 걱정돼요.  (모양 FF→FF)
  - 오답1 [기타] "DKA는 당뇨의 합병증이에요." — DKA는 당뇨의 합병증이에요 — 두 오답 모두 정답보다 김(길이만 보고 고름)
    - 새 값: **"DKA는 당뇨 합병증이에요."**
  - 오답2 [기타] "케톤은 소변으로도 재 보곤 한답니다." — 케톤은 소변으로도 재 보곤 한답니다 — ~답니다
    - 새 값: **"케톤은 소변으로도 재요."**
  - 빈칸 [기타] curious / confused / concerned / careless (정답 concerned) — curious·careless — 'I'm curious this could be DKA'처럼 비문이라 걸러짐
    - 새 값: answer `concerned` · glad / pleased / concerned / relieved
  - decoy [기타] `about this case` — `about this case` — 어느 청크 자리에 넣어도 비문
    - 새 값: `sepsis`
- **16.2** `Should we hold the case and start treatment first?` — 수술 건을 보류하고 먼저 치료를 시작할까요?  (모양 FF→FF)
  - 오답1 [기타] "보류는 잠깐 뒤로 미룬다는 뜻이랍니다." — 보류는 잠깐 뒤로 미룬다는 뜻이랍니다 — ~랍니다, 질문에 서술 오답 둘. 판단 요청이라 사실문으로 두되 하나는 참인 사실을 묻는 꼴(물음표)로
    - 새 값: **"DKA 치료는 보통 수액부터 시작하지 않나요?"**
  - 오답2 [정답둘] "치료는 혈당과 수분 균형을 되돌리는 거예요." — 치료는 혈당과 수분 균형을 되돌리는 거예요 — 정답의 '치료'를 풀어 쓴 말(17.4 오답2와 같은 갈래)
    - 새 값: **"케톤이 있으면 산증도 함께 확인해요."**
  - 빈칸 [기타] treatment / paperwork / lunch / cleaning (정답 treatment) — paperwork·lunch·cleaning — 장면과 동떨어진 말
    - 새 값: answer `treatment` · treatment / imaging / teaching / rounds
  - decoy [안전] `and wait` — `and wait` — 넣으면 'hold the case and wait' — DKA 치료 시작을 미룸
    - 새 값: `the IV`
- **16.3** `I want the team to know about his glucose and ketones right away.` — 혈당과 케톤에 대해 팀이 바로 알았으면 해요.  (모양 FF→FF)
  - 오답1 [안전] "혈당과 케톤 수치를 한 장에 모아 정리해요." — 혈당과 케톤 수치를 한 장에 모아 정리해요 — 팀에 바로 알릴 자리를 정리로 바꿈(보고 대신 정리)
    - 새 값: **"DKA는 혈당보다 케톤과 산증이 핵심이에요."**
- **16.4** `Let's decide together whether to treat first or proceed to surgery.` — 먼저 치료할지 수술로 진행할지 함께 결정해요.  (모양 FF→NF)
  - 오답1 [기타] "진행 여부는 의사 선생님들이 판단해요." — 진행 여부는 의사 선생님들이 판단해요 — 마취과 의사 앞에서 의사를 3인칭으로 부름
    - 새 값: **"결정한 내용은 제가 차트에 남겨 둘게요."**
  - 오답2 [기타] "상태가 안정되어야 일정을 이어 간답니다." — 상태가 안정되어야 일정을 이어 간답니다 — ~답니다
    - 새 값: **"DKA는 수액과 인슐린으로 교정해요."**
  - 빈칸 [정답둘] decide / debate / vote / bet (정답 decide) — debate — 'Let's debate together whether…'는 함께 논의하자는 뜻으로 거의 같음
    - 새 값: answer `decide` · decide / record / vote / bet
  - decoy [안전] `at lunch` — `at lunch` — 넣으면 'whether to treat at lunch' — 치료를 점심때로 미룸, lunch 몰림
    - 새 값: `or call his family`
- **order** [기타] 2↔3 교환이 자연스러움('팀이 바로 알았으면 해요. DKA일까 봐 걱정돼요'). 4줄 'With the team told'는 치료 질문을 팀 연락 뒤로 묶음 — 3줄이 2줄의 걱정을 가리키고 4줄은 동시에(Meanwhile)
  - 3줄 "I want the team to know about his glucose and ketones right away." → **"Because of that concern, I want the team to know right away."** (ko: 그게 걱정돼서 팀이 바로 알았으면 해요)
  - 4줄 "With the team told, should we hold the case and start treatment first?" → **"Meanwhile, should we hold the case and start treatment first?"** (ko: 그동안 수술 건을 보류하고 먼저 치료를 시작할까요?)
  - why → 수치와 증상을 보고하고, DKA가 걱정된다고 말하고, 그 걱정 때문에 팀이 바로 알아야 한다고 하고, 그동안 보류하고 치료부터 할지 물어요.

### 17. 저혈당 의식 저하
- **17.0** `Her blood sugar is 38 and she's not responding well.` — 혈당이 38이고 반응이 좋지 않아요.  (모양 FF→FF)
  - 오답1 [기타] "혈당 38은 아주 낮은 수치랍니다." — 혈당 38은 아주 낮은 수치랍니다 — ~랍니다. 위기 상태 보고라 사실 둘 유지
    - 새 값: **"뇌는 저혈당에 가장 약한 장기예요."**
  - 오답2 [기타] "반응이 떨어지면 도움이 필요하죠." — 반응이 떨어지면 도움이 필요하죠 — ~죠, 17.2 정답(도움 요청)과 겹침
    - 새 값: **"의식이 처지면 입으로는 당을 못 드려요."**
  - 빈칸 [정답둘] walking / hearing / responding / moving (정답 responding) — moving — 'she's not moving well'도 의식 저하 환자 보고로 장면에서 맞는 말
    - 새 값: answer `responding` · walking / hearing / responding / eating
  - decoy [기타] `and she's cold` — `and she's cold` — 'and she's not' 자리에 넣으면 비문
    - 새 값: `sleeping`
- **17.1** `Can we push D50 and recheck in a few minutes?` — D50을 주입하고 몇 분 뒤에 재확인할 수 있을까요?  (모양 FF→PF)
  - 오답1 [기타] "D50은 포도당을 정맥으로 빠르게 넣는 약입니다." — D50은 포도당을 정맥으로 빠르게 넣는 약입니다 — ~니다, 처치 요청(질문)에 서술 오답 둘. 정답 동사(주입)를 남긴 바로 앞 단계(정맥로 확인)로
    - 새 값: **"D50 주입할 정맥로가 잘 뚫려 있는지 볼까요?"**
  - 오답2 [정답둘] "재확인은 처치가 통했는지 보는 과정이에요." — 재확인은 처치가 통했는지 보는 과정이에요 — 정답의 'recheck'를 풀어 쓴 말(17.4 오답2와 같은 갈래)
    - 새 값: **"정맥 포도당은 보통 몇 분 안에 혈당을 올려요."**
  - 빈칸 [정답둘] record / recheck / reread / report (정답 recheck) — record·report — 'push D50 and record/report in a few minutes'도 실제로 하는 말이고, 넷 다 re-로 시작해 소리만 닮음
    - 새 값: answer `recheck` · rest / recheck / eat / clean
- **17.2** `I need another set of hands right now.` — 지금 바로 도와줄 손이 하나 더 필요해요.  (모양 FF→FF)
  - 오답1 [기타] "저혈당 처치는 여럿이 나눠 맡죠." — …나눠 맡죠 — ~죠
    - 새 값: **"저혈당 처치는 여럿이 나눠 맡아요."**
  - 오답2 [기타] "도움 요청은 크게 소리 내어 하죠." — 도움 요청은 크게 소리 내어 하죠 — ~죠, 장면과 동떨어진 말
    - 새 값: **"의식이 처진 환자는 기도도 같이 살펴요."**
  - decoy [안전] `in a bit` — `in a bit` — 넣으면 'I need another set of hands in a bit' — 도움 요청을 미룸
    - 새 값: `for the transfer`
- **17.3** `She's barely responding, and that worries me.` — 거의 반응이 없으셔서 걱정돼요.  (모양 FF→FF)
  - 오답1 [기타] "의식이 흐려지는 건 위험 신호예요." — 의식이 흐려지는 건 위험 신호예요 — 정답의 걱정을 풀어 쓴 말에 가깝고, 두 오답 모두 정답보다 김
    - 새 값: **"저혈당은 대개 교정하면 곧 깨요."**
  - 오답2 [안전] "반응이 떨어지면 계속 지켜봐야 해요." — 반응이 떨어지면 계속 지켜봐야 해요 — 의식 저하에 처치 대신 지켜보기
    - 새 값: **"반응은 부르거나 만져서 봐요."**
  - 빈칸 [정답둘] slowly / softly / barely / badly (정답 barely) — slowly·badly — 'slowly/badly responding'도 반응 저하를 말해 정답과 겹침
    - 새 값: answer `barely` · loudly / softly / barely / fully
  - decoy [기타] `on her side` — `on her side` — 어느 청크 자리에 넣어도 비문
    - 새 값: `puzzles me`
- **17.4** `Let's recheck her sugar right after we give the D50.` — D50을 준 직후에 혈당을 재확인해 봐요.  (모양 FF→PF)
  - 오답1 [정답둘] "혈당 값은 처치 뒤에 다시 체크해요." — 혈당 값은 처치 뒤에 다시 체크해요 — 정답(D50 직후 혈당 재확인)을 풀어 쓴 말
    - 새 값: **"D50 준 직후에 잴 혈당기를 미리 켜 둬요."**
  - 오답2 [기타] "재확인은 혈당이 올랐는지 살피는 과정이에요." — 재확인은 혈당이 올랐는지 살피는 과정이에요 — 정답을 설명한 말(정답 둘에 가까움)
    - 새 값: **"D50은 혈관을 자극해서 굵은 정맥로가 좋아요."**
  - decoy [기타] `in the room` — `in the room` — 어느 청크 자리에 넣어도 비문
    - 새 값: `her temperature`
- **order** [안전] 4줄 'With extra hands, can we push D50…' — 저혈당 의식 저하에서 D50을 도움이 올 때까지 미룸(TASK 10 시간 묶기). 1·2줄은 같은 말(반응 저하) 되풀이라 1↔2 교환도 자연스러움. 도움 요청 → 기다리지 않고 D50 → 직후 재확인으로
  - 2줄 "She's barely responding, and that worries me." → **"Because of that, I need another set of hands right now."** (ko: 그래서 지금 바로 도와줄 손이 하나 더 필요해요, note: 도움, icon: siren)
  - 3줄 "I need another set of hands right now." → **"While help comes, can we push D50 now?"** (ko: 도움이 오는 동안 지금 D50을 주입할까요?, note: 처치, icon: siren)
  - 4줄 "With extra hands, can we push D50 and recheck in a few minutes?" → **"Let's recheck her sugar right after we give the D50."** (ko: D50을 준 직후에 혈당을 재확인해 봐요, note: 재확인, icon: check)
  - why → 혈당과 반응을 보고하고, 그래서 도움을 청하고, 도움이 오는 동안 D50 주입을 요청한 뒤, 주입 직후 혈당을 다시 재요.

### 18. 이중 항혈소판 스텐트 응급
- **18.0** `He had a drug-eluting stent placed just two months ago.` — 약물방출 스텐트를 두 달 전에 삽입하셨어요.  (모양 FF→FF)
  - 오답2 [기타] "스텐트를 넣은 뒤에는 응고를 막는 약을 써요." — …응고를 막는 약을 써요 — 스텐트 뒤에 쓰는 것은 항혈소판제(혈소판 응집 억제)라 '응고를 막는 약'(항응고제로 읽힘)은 부정확
    - 새 값: **"스텐트를 넣은 뒤에는 혈소판 약을 같이 써요."**
- **18.1** `Stopping both antiplatelets raises the risk of stent thrombosis.` — 이중 항혈소판제를 중단하면 스텐트 혈전증 위험이 높아져요.  (모양 FF→FF)
  - 오답2 [기타] "항혈소판제는 혈소판이 뭉치는 걸 막아 주는 약이죠." — …막아 주는 약이죠 — ~죠
    - 새 값: **"항혈소판제는 혈소판이 뭉치는 걸 막아 주는 약이에요."**
  - 빈칸 [기타] cost / risk / speed / price (정답 risk) — price — cost와 같은 말(돈)이 둘, 장면과 동떨어짐
    - 새 값: answer `risk` · cost / risk / size / speed
  - decoy [기타] `of stent bleeding` — `of stent bleeding` — 'of stent' 자리에 넣으면 'of stent bleeding thrombosis' 비문
    - 새 값: `infection`
- **18.2** `Can we loop in cardiology before we proceed?` — 진행하기 전에 심장내과를 참여시킬 수 있을까요?  (모양 FF→PF)
  - 오답1 [기타] "심장내과는 스텐트 시술을 맡는 과랍니다." — 심장내과는 스텐트 시술을 맡는 과랍니다 — ~랍니다, 질문에 서술 오답 둘. 정답 동사(연락)를 남긴 앞 단계로
    - 새 값: **"심장내과에 연락할 번호를 찾아볼까요?"**
  - 오답2 [정답둘] "참여시킨다는 건 한자리에서 의논한다는 뜻이에요." — 참여시킨다는 건 한자리에서 의논한다는 뜻이에요 — 정답의 'loop in'을 풀어 쓴 말
    - 새 값: **"스텐트 환자의 항혈소판제는 심장내과가 관리해요."**
  - 빈칸 [기타] depart / repeat / retire / proceed (정답 proceed) — depart·repeat·retire — 장면과 동떨어진 말
    - 새 값: answer `proceed` · scan / leave / chart / proceed
  - decoy [기타] `with pharmacy` — `with pharmacy` — 어느 청크 자리에도 맞지 않고, 'cardiology' 자리에 넣으면 연락 대상을 약국으로 바꾸는 말
    - 새 값: `before we sign`
- **18.3** `Tell me exactly when the stent was placed.` — 스텐트를 정확히 언제 삽입했는지 말씀해 주세요.  (모양 FF→FS)
  - 오답2 [기타] "삽입 시기에 따라 복용 계획이 바뀌어요." — 삽입 시기에 따라 복용 계획이 바뀌어요 — 요청 문장에 서술 오답 둘. 전달 방식만 바꾼 같은 틀로
    - 새 값: **"스텐트를 정확히 언제 삽입했는지 적어 주세요."**
  - 빈칸 [기타] roughly / maybe / exactly / barely (정답 exactly) — maybe·barely — 넣으면 비문이라 걸러짐
    - 새 값: answer `exactly` · roughly / loosely / exactly / generally
- **18.4** `Let's confirm the plan with cardiology before we change anything.` — 뭔가 바꾸기 전에 심장내과와 계획을 확인해 봐요.  (모양 FF→PF)
  - 오답1 [정답둘] "계획이 정해지기 전에는 복용을 바꾸지 않아요." — 계획이 정해지기 전에는 복용을 바꾸지 않아요 — 정답(확인 전에 바꾸지 않음)을 풀어 쓴 말
    - 새 값: **"심장내과와 확인하기 전에 계획을 정리해 봐요."**
  - 오답2 [기타] "심장내과는 혈관 질환을 맡는 과랍니다." — 심장내과는 혈관 질환을 맡는 과랍니다 — ~랍니다
    - 새 값: **"심장내과는 스텐트 날짜와 약을 함께 따져요."**
- **order** [기타] 2↔3 교환이 자연스러움(스텐트 시기를 말하고 바로 심장내과를 부르자고 한 뒤 위험을 설명해도 됨). 3줄이 2줄의 위험을 가리키게
  - 3줄 "Can we loop in cardiology before we proceed?" → **"Given that risk, can we loop in cardiology before we proceed?"** (ko: 그런 위험이 있으니 진행하기 전에 심장내과를 참여시킬 수 있을까요?)
  - why → 스텐트 시기를 알리고, 중단하면 위험이 커진다고 설명하고, 그 위험 때문에 심장내과를 참여시키자고 한 뒤, 함께 바꾸기 전에 계획을 확인해요.

### 19. 와파린 INR 위험 상승
- **19.0** `Her INR just resulted at 4.8.` — INR이 방금 4.8로 나왔어요.  (모양 FF→FF)
  - 오답1 [기타] "INR은 와파린 효과를 재는 숫자예요." — INR은 와파린 효과를 재는 숫자예요 — 두 오답 모두 정답보다 김
    - 새 값: **"INR은 와파린 작용을 재요."**
- **19.1** `That's too high to proceed safely today.` — 오늘 안전하게 진행하기에는 너무 높아요.  (모양 FF→FF)
  - 오답1 [정답둘] "INR 수치가 높으면 출혈 위험이 커져요." — INR 수치가 높으면 출혈 위험이 커져요 — 19.3 정답(그 정도 수치는 출혈 위험)과 같은 말
    - 새 값: **"와파린 작용은 비타민 K로 되돌려요."**
  - 오답2 [기타] "진행 여부는 의사 선생님이 정하세요." — 진행 여부는 의사 선생님이 정하세요 — 외과 의사 앞에서 의사를 3인칭으로 부름
    - 새 값: **"INR은 혈액 응고 시간을 비율로 나타내요."**
  - decoy [정답둘] `for the day` — `for the day` — 'too high to proceed safely for the day'는 ko(오늘)와 같은 뜻
    - 새 값: `in clinic`
- **19.2** `I'm reporting this to anesthesia and the surgeon now.` — 지금 마취팀과 집도의께 이걸 보고할게요.  (모양 FF→NF)
  - 오답1 [기타] "마취팀은 사전에 위험을 함께 평가해요." — 마취팀은 사전에 위험을 함께 평가해요 — 약속 문장에 서술 오답 둘. 보고 뒤 단계로
    - 새 값: **"결과지는 원본 그대로 차트에 붙여 둘게요."**
  - 오답2 [기타] "보고한 사항은 서식으로 옮겨 둔답니다." — 보고한 사항은 서식으로 옮겨 둔답니다 — ~답니다
    - 새 값: **"INR은 응고 인자가 줄면 올라가요."**
  - decoy [안전] `to the desk` — `to the desk` — 조립하면 마취팀 대신 데스크에 보고(보고 대상 바꾸기)
    - 새 값: `by phone`
- **19.3** `A number that high means she's at risk of bleeding.` — 그 정도로 높은 수치는 출혈 위험이 있다는 뜻이에요.  (모양 FF→FF)
  - 오답2 [정답둘] "출혈 위험은 진행 중에도 이후에도 커져요." — 출혈 위험은 진행 중에도 이후에도 커져요 — 이 문장의 정답(그 수치는 출혈 위험이라는 뜻)을 풀어 쓴 말(19.1 오답1과 같은 판정)
    - 새 값: **"INR 결과를 보고 약 용량을 조절할 때가 많아요."**
  - 빈칸 [기타] long / high / wide / tall (정답 high) — long·wide·tall — 수치에 붙지 않는 말이라 동떨어짐
    - 새 값: answer `high` · low / high / normal / stable
  - decoy [기타] `too slow` — `too slow` — 'that high' 자리에 넣으면 'A number too slow means…' 비문
    - 새 값: `at risk of falling`
- **19.4** `Let's talk about whether to delay the case today.` — 오늘 수술 건을 지연할지 이야기해 봐요.  (모양 FF→NF)
  - 오답1 [정답둘] "수술 일정을 미룰지는 팀이 판단해요." — 수술 일정을 미룰지는 팀이 판단해요 — 함께 이야기해 정하자는 정답과 거의 같은 말
    - 새 값: **"지연 여부는 환자분께도 함께 설명드려요."**
  - 오답2 [기타] "미루는 것도 안전을 위한 선택이 되기도 해요." — 미루는 것도 안전을 위한 선택이 되기도 해요 — 연기를 권하는 쪽으로 읽힘(간호사가 진행 판단), 두 오답 모두 정답보다 김
    - 새 값: **"연기 여부는 INR 추이를 보고 정해요."**
  - 빈칸 [정답둘] book / sign / delay / cancel (정답 delay) — cancel — 'whether to cancel the case today'도 같은 자리에서 논의하는 말
    - 새 값: answer `delay` · book / sign / delay / audit
- **order** [안전] 2줄 'too high to proceed safely today' — 진행 여부 판단은 마취과·집도의 몫(간호사 단정). 4줄 'reporting this to anesthesia and the surgeon'은 외과 의사 앞에서 상대를 3인칭으로 부름. 판단 대신 기준 대비 보고로, 3·4줄이 앞 줄을 가리키게
  - 2줄 "That's too high to proceed safely today." → **"That's well above her target range."** (ko: 목표 범위를 한참 넘는 값이에요, note: 기준)
  - 3줄 "That's because a number that high means she's at risk of bleeding." → **"Being that far above target, she's at risk of bleeding."** (ko: 목표보다 그만큼 높아서 출혈 위험이 있어요)
  - 4줄 "I'm reporting this to anesthesia and the surgeon now." → **"Given that bleeding risk, I'm calling anesthesia now too."** (ko: 그런 출혈 위험이 있으니 지금 마취팀에도 알릴게요, icon: siren)
  - why → 수치를 알리고, 목표 범위를 크게 넘었다고 하고, 그래서 출혈 위험이 있다고 설명한 뒤, 그 위험 때문에 마취팀에도 바로 알려요.

### 20. 인슐린 펌프 오작동 고혈당
- **20.0** `Let's look at your pump and your last blood sugar together.` — 펌프와 마지막 혈당을 함께 살펴봐요.  (모양 FF→FP)
  - 오답2 [기타] "혈당 수치는 기계 안에 저장돼요." — 혈당 수치는 기계 안에 저장돼요 — 제안 문장에 서술 오답 둘. 정답 동사(살펴보다)를 남긴 바로 앞 단계로
    - 새 값: **"같이 살펴볼 펌프 화면을 켜 봐요."**
  - 빈칸 [정답둘] pen / pump / phone / watch (정답 pump) — phone·watch — 펌프·연속혈당측정기 값을 휴대폰·시계로 보는 환자가 많아 넣어 읽어도 장면에서 맞음
    - 새 값: answer `pump` · pen / pump / scale / mask
  - decoy [기타] `and your chart` — `and your chart` — 어느 청크 자리에 넣어도 비문
    - 새 값: `your insulin pen`
- **20.1** `I'm going to recheck your sugar and tell the team right away.` — 혈당을 재확인하고 바로 팀에 알릴게요.  (모양 FF→PF)
  - 오답1 [기타] "혈당은 손가락 끝 채혈로 다시 재요." — 혈당은 손가락 끝 채혈로 다시 재요 — 약속 문장에 서술 오답 둘. 정답 동사(재다)를 관형절에 남긴 바로 앞 단계로
    - 새 값: **"혈당 다시 잴 채혈침을 꺼낼게요."**
  - decoy [기타] `and sit` — `and sit` — 'and tell' 자리에 넣으면 비문
    - 새 값: `your ketones`
- **20.2** `We'll manage this — try not to worry.` — 저희가 처리할게요 — 너무 걱정하지 마세요.  (모양 SF→SF)
  - 빈칸 [기타] manage / mark / move / mail (정답 manage) — mark·move·mail — 소리만 닮은 말(m-)이라 모양으로 걸러짐
    - 새 값: answer `manage` · manage / record / photograph / announce
  - decoy [기타] `on your own` — `on your own` — 어느 청크 자리에도 맞지 않고 '혼자 처리하라'는 쪽으로 읽힘
    - 새 값: `to move`
- **20.3** `Tell me exactly what your pump alarm has been showing.` — 펌프 경보에 정확히 뭐라고 떴는지 말씀해 주세요.  (모양 SS→SS)
  - decoy [기타] `how often` — `how often` — 어느 청크 자리에 넣어도 비문
    - 새 값: `what your meter`
- **20.4** `I'll check your sugar again and report the new number to the team.` — 혈당을 다시 확인하고 새 수치를 팀에 보고할게요.  (모양 FF→FP)
  - 오답2 [기타] "값이 변했는지 견주어 비교하는 게 중요해요." — 값이 변했는지 견주어 비교하는 게 중요해요 — '견주어 비교' 겹말, 약속 문장에 서술 오답 둘. 정답 동사(재다)를 남긴 바로 앞 단계로
    - 새 값: **"다시 확인할 혈당을 재기 전에 손을 씻을게요."**
  - 빈칸 [정답둘] again / twice / quickly / gently (정답 again) — twice — 'check your sugar twice'도 다시 재는 말과 겹침
    - 새 값: answer `again` · again / monthly / quickly / gently
- **order** [기타] 1↔2 교환이 자연스러움(경보 내용을 먼저 묻고 함께 봐도 됨). 4줄 'we'll manage this'는 결과를 보장하는 말(A 메모). 2줄이 1줄의 '보기'를 가리키게, 4줄은 보장 대신 혼자가 아니라는 말로
  - 2줄 "Tell me exactly what your pump alarm has been showing." → **"While we look, tell me what the alarm has been showing."** (ko: 보는 동안 경보에 뭐라고 떴는지 말씀해 주세요)
  - 4줄 "With the team told, we'll manage this — try not to worry." → **"With the team told, you won't be handling this alone."** (ko: 팀에 알렸으니 혼자 감당하지 않으셔도 돼요)
  - why → 펌프와 혈당을 함께 보자고 하고, 보는 동안 경보 내용을 묻고, 혈당을 다시 재서 팀에 알린 뒤, 혼자가 아니라고 안심시켜요.
