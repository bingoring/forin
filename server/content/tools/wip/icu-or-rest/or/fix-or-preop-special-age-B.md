# or-preop-special-age — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상: `or-preop-special-age.yaml`(A·B 합친 파일, 수정하지 않음 — md5 전후 같음 `c97251fe…`) · 문장 106 · 상황 21 · 대화 상대는 정본 `nurse/topics/or.yaml`에서 21상황 모두 확인(환자 9 — 노인 8·7세 아이 1, 보호자 7 — 소아 부모 6·대리인 딸 1, 동료 5 — 마취과 의사 4(16 David Cho·17 Karen Willis·18 Marcus Bell·20 Priya Nair)·동료 간호사 1(19 Laura Mendez)).
**새 값 전부를 넣은 사본:** `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or/_reviewB_or-preop-special-age_after.yaml`
→ `verify_one_theme.py or …_after.yaml` **위반 0 · 경고 0(`[!]` 없음) · 통과**. 바뀐 것은 문장 `distractorsKo`·`blank`·`decoy`·`why` 1·`tag` 1과 order 21장(줄 en·ko·note·icon, why)뿐이고, 단어·뉘앙스·문장 en/ko/chunks/words/goal은 원본 그대로입니다(`_patch.py`가 대조).
**목록·사본 대조(`_check.py`):** 제안 210건 = 사본 차이 210곳, 목록의 새 값이 모두 사본과 같음 — 대조 오류 0.

스크립트(같은 폴더, 이름에 `_reviewB_or-preop-special-age_`): `dump.py`(en|ko|오답 둘|why·decoy를 청크 자리마다 넣어 읽기·빈칸 네 줄·order 인접 교환 → `_table.txt`/`_after_table.txt`) · `prop1~4.py`(새 값과 사유 — 한 곳에서 관리) · `patch.py`(적용 + V20·한쪽은 정답 길이 이하·빈칸 경계·정답 칸 유지·decoy·order 15단어·B 필드만 바뀜 확인 → `_after.yaml`, `_proposal.json`) · `shapes.py`(오답 두 칸 모양을 손으로 단 표, 전·후) · `stats.py`(표지 몰림·사실문 둘·길이·빈칸 위치·빈칸 오답 되풀이·decoy 모양·3인칭·관사) · `w19.py`(검사기 W19와 같은 앞 두 음절 셈 + 조사 뗀 셈, 위치까지) · `md.py`(이 파일 생성) · `check.py`(목록·사본 대조).

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 4 | 106개 대부분 어순·표현을 설명해 '왜 이렇게 말하나'에 맞음. 사실 문제 1(18.3 '기준 수치' — 180은 측정값). 16.4 why는 위험한 en('bag him hard')을 그대로 설명(en 문제라 보고만) |
| 2 빈칸 | 2 | 51문장 고침: 동떨어지거나 문법·관사로 걸러짐 37(gown·luggage·invoice·birthday·hobby·rude/rich/tiny·an scan 등), 정답 둘 11(briefly·copy·slowly·driving·fed·quick·mild·hour·noisy·sleepy·dry/itchy), 넣어 읽으면 위험 3(7.0 meal — 금식 아이에게 음식, 20.0 noting — 위기에 적기, 1.0 awake — 깰 때까지 곁에) |
| 3 decoy | 3 | 27개: 조립하면 위험·지연·잘못된 약속 15(for ten minutes·to know·for rounds·for a consult·before the bolus·until he wakes·his brother·confirm your phone·after surgery·an old set·and wipe·on the chart·and a pillow·and temperature·for a break), ko에 맞거나 장면에서 맞는 말 7, 모양 5 |
| 4 distractorsKo | 1 | 212칸 중 109칸(68문장): 안전 76칸(48문장), 정답 둘 16, 기타 17. 원본이 거의 모든 오답을 '같은 틀·세부 하나 바꾸기'로 써서 확인 문장은 확인 대상을, 위기 문장은 처치·시점을 바꿈. 두 오답 모두 정답보다 긴 문장 11 |
| 5 order | 2 | 21장 모두 고침: 인접 교환이 자연스러움 대부분(앞 줄을 가리키는 말 없이 문장을 늘어놓음), 임상 순서·역할 3장(S15 권한 확인 전에 동의 자격 단정, S16 간호사가 양압 환기, S19 위기에 호출이 소견 보고 뒤), 3인칭 1(S17), 15단어 넘음 1(S8). 머리말 ko는 모두 맞음 |
| 6 tag·icon | 5 | 상황 안에서 일관, 아이콘도 맞음. 16.0 '환기 지시'(지시가 아니라 내가 하겠다는 말) 1 |
| 8 파일럿 갈래 | 2 | 동떨어진 빈칸 오답(파일럿 2), 위기 장면 decoy·오답이 처치를 늦추거나 바꿈, order 앞 줄 가리키는 말 부족(파일럿 3)이 주제 전체에 퍼짐 |

## 심각한 문제
1. **위기 장면(S16~S20) 오답·decoy가 처치를 늦추거나 바꿈 — 안전 44건.** 호출을 '부르려고 해요·호출할 예정이에요·부르고 있다고 들었어요'로 늦춤(16.2·19.2), 처치를 제안·알람·커튼·기저귀·가져오기·닦기로 바꿈(20.0·20.4·19.4), 환기 방법 바꾸기(16.4 빠르게), 재평가 시점 바꾸기(18.4 투여 중·전), 판단 바꾸기(18.1 빈혈·발열, 18.2 체온), 경보 보고를 덜 급하게(18.3 160·130, 19.3 약간 느려, 20.3 30분, 17.0 회복이 느릴 수), 보고 항목 바꾸기(19.0 심박수·산소포화도, 19.1 체온만), decoy로 시각·지연·옆 일(16.0 for ten minutes, 16.2 for a break, 16.3 to know, 17.1 for rounds, 18.4 before the bolus, 19.1 an old set, 19.2 for a consult, 19.4 and a pillow, 20.2 on the chart, 20.4 and wipe), 빈칸 20.0 noting.
2. **보호자에게 잘못된 안심·지킬 수 없는 약속.** 1.0 '내일까지'·decoy `until he wakes`·빈칸 awake, 1.4 '아이가 깨면', 7.1 '깰 때까지', 7.4 '금방 그칠 거예요', 9.4 '크게 울지는 않을 거예요'·'따뜻할 수 있지만'(아픔 예고 대신).
3. **노인·소아의 확인 대상 바꾸기.** 체중(3.3 '열'·'잰 곳이 어디', 3.1 '서명받을게요'), 금식(5.0 '토한 게'·'처음으로'), 이해 확인 주체(0.4 '따님 말로'), 복용 시점(6.1 '어젯밤'), 약 표시 기준(6.2 진통제), 섬망 이력(10.0 통증·수술 전), 감염·접종(11.0 '구토'·'예전에', 11.1 '어디서'·'누가'), 사전연명의향 변경(14.3 '병원'), 대리 권한(15.2 '정리'·'연락처', 15.3 '사진', decoy `confirm your phone`).
4. **간호사가 의사·마취과 몫을 하거나 결정권을 옮김.** 14.2 '가족이 논의'(판단력 있는 환자의 결정을 가족에게), 15.1 위험 설명이 빠짐('수술 절차'·'검토', decoy `his brother`), order S15가 권한 확인 전에 '대신 동의하실 수 있어요'를 단정, order S16 3줄 간호사가 양압 환기·턱 밀어올리기(마스크는 마취과 의사가 잡고 있음), order S18 4줄 간호사가 마취과 의사에게 'recheck his vitals' 지시, order S17 4줄 마취과 의사 앞에서 '마취과'를 3인칭으로.
5. **낙상·피부·저체온 처치 바꾸기.** 8.0 '뒤 난간'(옆 난간이 내려간 채), 8.1 '저희가 지켜볼게요'·'일어나려'(금지 범위 좁히기), 8.2 '덮어드릴게요', 8.3 '난간부터'·'베개부터', 8.4 '천천히 말씀해', 2.0 '닦고', 2.1 '닦아서', 12.1·12.4 '수술 후', 9.0 '소독 크림'·'IV 넣은 뒤에'.
6. **order S19 호출 지연** — 동료가 '지금 부르라'고 한 위기에서 정답 순서가 모니터 소견(2줄)을 호출(3줄)보다 앞에 둠.

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전:** 정답 행동의 바로 앞·뒤 단계는 통과, 그 순간 정답 행동 대신 하는 일은 실패. 부르는 쪽 목록(호출 대상·확인 주체·확인 위치·용량·약·시점 바꾸기, 처치를 늦추는 decoy, 넣어 읽으면 위험한 빈칸, 위기에 곁을 비우는 말, 노인·소아의 신원·체중·금식·동의 확인 대상 바꾸기, 보호자 잘못된 안심, 간호사가 의사·마취과의 몫을 하는 말)을 그대로 적용.
- **앞 묶음 판정 세 가지:** ① 상태 보고에서 정답이 안심 쪽이고 오답이 덜 안심되는 쪽이면 통과(2.3 피부 변화 설명 등), 확인 대상을 바꾼 것은 실패. ② 기록 항목을 바꾼 오답은 안전(14.1 사본 '연락처를 기록에'). ③ decoy는 청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가.
- **더한 규칙 1 — 경보 쪽 보고·판단문(17.0·18.1·18.3·19.0·19.3·20.3):** ①은 정답이 안심 쪽일 때만 정하므로, 정답이 경보 쪽일 때는 **덜 급한 쪽으로 바꾼 오답(수치 낮추기·속도 늦추기·위험 축소)과 보고 항목을 다른 지표로 바꾼 오답을 실패**(잘못된 안심·빠뜨린 보고)로, **같은 항목을 더 급한 쪽으로 바꾼 것은 통과**(20.3 원래 '2도', 사본 18.3 '200·220', 20.3 '5분')로 봤습니다. 여섯 문장에 똑같이 적용.
- **더한 규칙 2 — 위기 장면(S16~S20) decoy:** 청크가 전부 처치 요소라 자리에 맞는 decoy는 무엇이든 처치 하나를 뺍니다. 그래서 **조립한 문장이 그 순간 누군가 실제로 할 법한 다른 처치·지연·옆 일·자리 비움이면 실패, 아무도 하지 않을 터무니없는 조립(apply … a lullaby, bag his shoes, with a smile, and paint)은 통과, 어느 자리에도 모양이 맞지 않으면 실패**. 원래 값과 새 값에 같은 기준을 씀(16.1 `and labeled`·20.0 `and humidity`·20.1 `and sing`·20.3 `in the isolette`·19.3 `earlier today`·18.0·18.1·18.3·17.0·17.2·17.3·17.4는 통과).
- **더한 규칙 3 — 동반·결과 약속:** 보호자에게 동반 범위·결과를 실제보다 넓게 약속하는 오답(깰 때까지·내일까지·금방 그칠 거예요)은 '덜 안심되는 쪽'이 아니므로 실패, 범위를 좁힌 오답(마스크를 쓸 때까지·문 앞·복도)은 통과.
- **더한 규칙 4 — 선별 질문:** 체중·섬망·감염·접종·금식·복용 선별 질문에서 나열 항목·시점을 옆 항목이나 장소로 바꾼 오답은 확인 대상 바꾸기(TASK B ICU 1번)로 실패(3.3 '잰 곳이 어디'·6.1 '어젯밤'·10.0 '수술 전'·11.0 '예전에'·11.1 '어디서'·'누가'). 같은 대상을 다른 방법으로 받는 것(말씀 → 적어 주기, 질문 → 수첩에서 찾기, 모니터 → 심전도 출력지)은 통과.
- **정답 둘:** 정답 행위에 하나를 더한 말(16.0 마스크·산소, 20.2 알리기·적기, 11.4 검토, 8.0 앉아), 같은 뜻 낱말(6.4 놓치거나, 1.0 서 계셔도, 7.3 들고, 4.1 편안하게, 16.4 깊게), 같은 상황 다른 문장 정답(4.0 날짜 = 4.3), 참인 다른 실천(10.2 시계).
- **사실문 둘:** 금지(8.1)·판단(18.1)·경보 보고(19.0)·위기 호출(16.2·19.2)·위기 처치 지시(20.4)만 허용 — 호출 대상·시점, 보고 항목·수치, 처치를 바꿀 수 없는 문장. 위기 처치 문장(16.0·16.4·19.4·20.0·20.1·20.2)은 하나를 정답 동사를 종속절·관형절에 남긴 바로 앞 단계로.
- **참인 이유 오답:** 정답 문장에 없는 이유·효과(8.3 바퀴가 풀리면 밀림, 12.4 수술 중 체온 저하, 16.0 턱 밀어올리기가 기도를 엶, 16.4 근이완제, 18.2 저혈량 유도 시 저혈압, 20.1 감싸면 열 손실 감소, 20.4 문이 열리면 공기가 빠짐)는 브리프('처치가 하나뿐인 문장은 참인 다른 효과·이유')와 TASK B('위기 문장의 오답은 바로 앞 단계나 참인 이유로만')에 따라 허용. 정답 문장이 이미 말한 것을 풀어 쓴 이유(묶음 7의 '즉시 말하면 증거가 남아요')는 정답 둘로 봄 — 새 값은 그런 것을 쓰지 않았습니다.
- **모양 단서:** 정답이 질문·청유·지시인데 오답 둘이 모두 평서문이면 모양만 보고 맞힘 — 원본 0, 사본은 작업 중 생긴 5곳(5.0·10.0·11.1·18.2·20.4)을 고쳐 1곳(20.4 — 위기 처치 지시라 사실 둘 허용)만 남김.
- **빈칸:** '이 장면에서 맞는가 · 관사·문법으로 걸러지는가 · 넣어 읽으면 위험한가'. 저체온 장면에서는 같은 분야라도 냉각(fans·ice·lowering)을 쓰지 않음. 19.3 새 선택지 flat은 심정지(일직선)라 혈압·리듬이 불안정한 이 장면 보고로는 맞지 않음(noisy는 이 장면에서도 쓰는 잡음 보고라 뺌).

## 저작자가 부탁한 곳
| 곳 | 판정 | 새 값 |
|---|---|---|
| B 메모 1 — 16.1 KP `Succinylcholine is drawn up and ready.`(간호사가 약 준비를 알림) | **통과.** 준비 상태 보고라 투여 결정(마취과 몫)을 넘지 않습니다. 석시닐콜린은 소아 후두경련 구조 약으로 쓰는 약이라 문장도 사실. 오답 둘('전달됐어요'·'표시했어요')도 뒤 단계라 통과 | 바꾸지 않음. order S16에서 '용량을 말씀하시면 바로 건네 드릴게요'로 결정을 마취과에 둠 |
| B 메모 2 — 16.4 `Push the succinylcholine now and bag him hard.` | **en은 B가 못 고침 — A·수정 담당 판단 필요.** 투여 지시는 마취과 몫이고 'bag him hard'(세게)는 위 팽창 위험이 있어 간호사 문장으로 가르치기 부적절합니다. why('힘 있게 환기하라는 말')도 그대로 가르침. 마취과 대사로 옮기거나 간호사 역할 문장으로 바꾸기를 권함 | 오답 둘만 고침 — '빠르게'(환기 방법 바꾸기, 안전)·'깊게'(세게와 같은 말, 정답 둘) |
| B 메모 3 — order S16 4줄 `If that doesn't break the spasm, succinylcholine is drawn up and ready.` | **고칠 것.** 조건문이 약 준비를 '안 풀리면'에 묶고(TASK 10 — 약은 이미 준비돼 있어야 함), 3줄은 간호사가 양압 환기·턱 밀어올리기(마취과 몫), why는 줄 순서와 다르고 줄에 없는 '투여 지시'를 설명 | 2~4줄·why 새로(아래 S16 order) |
| 저작자가 오답 둘 다 사실문으로 둔 문장 — 5.4 | **같은 모양이 가능 → 고칠 것.** 원래 두 오답('마취 전 준비가 더 쉽습니다'·'안내가 더 짧습니다')은 사실도 아닌 뜻 모를 말(①③). 주어만 바꾼 같은 틀('모유는 고형식보다…')이 ASA 기준으로 참이라 해가 없음 | 오답1 같은 틀(모유), 오답2 참인 사실(맑은 액체 = 물·과육 없는 주스) |

## 세기 (원본 → 사본)
- **오답 둘 다 사실문:** **1 → 6**(106문장의 6%) — 원본 5.4 / 사본 8.1·16.2·18.1·19.0·19.2·20.4. 원본은 거의 모든 오답을 같은 틀·세부 바꾸기로 써서 사실문 둘이 1개뿐이었지만, 그 대가로 확인·위기 문장에서 확인 대상·처치를 바꾼 안전 실패가 76칸. 사본은 위 6문장만 사실 둘이고 나머지는 하나 이상이 같은 모양(S·P·N). 칸 모양(손으로 단 표): S 207 · P 3 · F 2 → S 143 · P 20 · N 14 · F 35.
- **'~려고·~려면':** 오답에만 있는 칸 2(16.2·18.0) / 정답 ko 0문장 → 2(18.0·20.2) / 0. 212칸 중 2칸이라 몰림 아님(새 값은 '~려고'를 20.2 한 곳에만 썼고, 앞 단계는 '~기 전에'·'~고 나서'·관형절·표지 없는 문장으로 섞음).
- **다른 표지(오답에만 있는 칸 / 정답 ko 문장):** '~기 전에(전에)' 2/3 → 4/3 · '~고 나서·뒤·후' 6/2 → 6/2 · '~면(조건)' 0/16 → 18/16 · '동안' 0/0 → 1/0 · 목적 '~게' 0/4 → 1/4. **오답 둘 다 같은 표지 틀: 0 → 0.** 작업 중 새 값에 '~기 전에'가 14칸까지 몰려서(W19 '전에' 상한도 넘음) '~고 나서'·'테니'·관형절·표지 없는 앞 단계로 나눴습니다.
- **정답만 질문·청유·지시 모양(오답 둘 다 평서문):** 0 → 1(20.4).
- **오답 둘 다 정답보다 긴 문장:** 11 → 0.
- **빈칸 정답 위치(1~4번 칸):** **27·27·26·26 → 27·27·26·26** — 고르게 나뉘어 있고 새 빈칸도 정답 칸 자리를 원래대로 둠(11.4는 빈칸을 know → anesthesia로 옮겼지만 정답 칸은 1번 그대로). 수정 담당이 빈칸을 다시 고칠 때도 정답 칸 번호를 바꾸지 마세요.
- **빈칸 오답 되풀이(3회):** sign·late·noisy·lunch → sign·hungry. W18 0.
- **decoy 모양:** 전치사구 55 · and/or 구 19 · 명사구·동사구·절 31 · 한 낱말 1 → 49 · 17 · 39 · 1(장소 구 몰림 없음). 낱말 3회 이상: before 6·if 5·than 5·you 5·surgery 4·with 4 → if 5·than 5·you 4·with 4·before 4(lunch·room·family 3).
- **되풀이 상한(검사기 W19와 같은 앞 두 음절 셈):** 원본 최다 준비 5 → 사본 최다 준비 5·시간 5, W19 0. 조사 뗀 셈도 최다 시간 5. (작업 중 새 값에서 기록 7·둘게 6·뒤 6이 나서 고쳤습니다.)
- **'~려고'가 오답 쪽에만 몰렸는가:** 아니오(위 2칸).
- **대화 상대를 그 앞에서 3인칭으로(원본·새 오답·order 전체를 훑음):** 17.2 KP `I want anesthesia to weigh in on this plan.`과 그 오답 둘('마취과 의견도 알리고'·'마취과 동의도') — 대화 상대가 마취과 의사(Karen Willis). en이 KP라 보고만 합니다(A·수정 담당 판단). order S17 4줄 `I'd like anesthesia to weigh in on that plan.`은 고침(`What's your view on that plan?`). S16·S18·S20(마취과 의사)·S19(동료 간호사)의 오답·order에는 없음. 사본에서 새로 쓴 오답은 마취과 의사 앞에서 '선생님'(2인칭)으로 씀(18.2), 보호자에게는 '어머님'(2인칭 호칭, 7.2·7.4). 작업 중 15.3 새 오답에 대리인 본인을 '대리인 성함'으로 부른 것을 '성함과 관계'로 고침.
- **관사로 걸러지는 빈칸:** 19.1 `an scan`·`an culture` 2 → 0.

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **A 쪽에 넘길 것:** 20.0 ko '병실'은 수술실(OR 4) — ko를 고쳐도 사본 오답은 '병실'을 쓰지 않아 그대로 쓸 수 있음(order S20 2줄 ko는 '수술실'로 씀). 18.3 'over one-eighty'(소아 빈맥 기준은 나이마다 다름)·9.3 'a few minutes'(마취 크림은 보통 수십 분~1시간) — en이 바뀌면 18.3 오답(200·220)과 9.3 빈칸(seconds·doses·tubes)·오답('몇 초')을 다시 보세요. 16.4 en·why, 17.2 KP 3인칭, 15.0 KP(간호사가 대리 자격을 단정 — order에서는 권한 확인 뒤로 옮김), 3.4 'not their age' 단정.
- **위기 장면 decoy 새 값은 터무니없는 조립이 많습니다**(a lullaby·a recipe·his shoes·with a smile·a sticker·her name tag·paint·is reading high·to rehearse·until his hair·Once he's bathed). 처치 하나를 빼는 자리에서 그럴듯한 대안은 모두 지연·옆 일이 되기 때문입니다(규칙 2). 수정 담당이 바꾸려면 규칙 2로 다시 확인하세요.
- **20.1 빈칸 scales·pens·carts는 동떨어진 말이지만 그대로 뒀습니다** — 같은 분야 대안이 넣어 읽으면 냉각(fans·ice)이거나 정답 둘(blankets·lights·drapes)이라.
- **사실문 오답의 임상 내용은 A 검토를 거치지 않은 새 주장입니다:** 3.1(소아 체중은 킬로그램으로 기록), 5.0(금식 지침은 마취팀), 5.4(ASA 맑은 액체·모유), 9.4(마취 크림 뒤에도 누르는 느낌), 10.0(노인 수술 뒤 섬망 흔함), 12.4(수술 중 체온 저하), 14.2(사전연명의향서는 언제든 바꿀 수 있음), 15.1·15.2(대리 동의도 위험 설명 뒤·병원 절차), 16.0·16.2·16.4, 17.0·17.4, 18.0·18.1·18.2·18.4, 19.0·19.2·19.3·19.4, 20.0·20.1·20.2·20.4 — 결과 검토 때 사실 대조를 권합니다. 수치·제품·병원마다 다른 관행은 넣지 않았습니다.
- **order 21장을 모두 고쳤습니다** — 원본 order가 대부분 앞 줄을 가리키는 말 없이 문장을 그대로 늘어놓아 인접 교환이 자연스러웠습니다. 새 줄의 While·Once·When은 TASK 10번으로 다시 봤습니다(S16 3줄 'While you hold the mask'·S19 3줄 'While they come'은 처치를 미루거나 그동안만 하게 하지 않음, S2 4줄 'Once you're on the table'·S18 4줄 'Once he's bolused'는 실제 시점).
- **'~면(조건)' 칸이 0 → 18로 늘었습니다** — 정답 ko 16문장과 비슷한 수준(1.1배)이라 모양 단서는 아닙니다. '~고 나서·뒤·후'는 원본과 같은 6/2.
- **남은 모양 단서 둘:** 20.4(정답만 지시)·8.1(정답은 금지, 오답은 사실 둘) — 처치·금지 범위를 바꿀 세부가 없어 사실 둘로 뒀습니다. 수정 담당이 같은 모양의 안전한 옆 단계를 찾으면 바꿔도 됩니다.
- 값을 다시 바꾸면 `_patch.py` → `_w19.py`·`_stats.py` → `verify_one_theme.py` → `_md.py` → `_check.py` 순서로 돌려 주세요. 되풀이 상한(준비·시간 5)이 가장 빡빡합니다.

## 종합
고칠 것을 반영하면 내보내도 됩니다. 다만 **안전 97건(오답 76칸·decoy 15·빈칸 3·order 3)은 반영 없이 내보내면 안 됩니다** — 특히 위기 장면 S16~S20(44건)과 보호자 약속(S1·S7·S9), 확인 대상 바꾸기(S3·S5·S6·S10·S11·S14·S15). 반영값은 사본에 다 들어 있고 검사기 위반 0·경고 0입니다. 16.4 en·17.2 KP 3인칭은 A·수정 담당의 판단이 필요합니다.

## 고칠 것 — 210건 (안전 97 · 정답 둘 34 · 기타 79)
오답2 58(안전 38 · 정답둘 9 · 기타 11) · 빈칸 51(안전 3 · 정답둘 11 · 기타 37) · order 21(안전 3 · 정답둘 0 · 기타 18) · 오답1 51(안전 38 · 정답둘 7 · 기타 6) · decoy 27(안전 15 · 정답둘 7 · 기타 5) · tag 1(안전 0 · 정답둘 0 · 기타 1) · why 1(안전 0 · 정답둘 0 · 기타 1)

문장 88개 · order 21장. 값은 전부 사본 `_reviewB_or-preop-special-age_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, (모양)은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실) 원본→사본입니다. 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다.

### 0. 노인 청력 고려 소통
- **0.1** `I'll speak slowly and check that you understand.` — 천천히 말하면서 이해하셨는지 확인할게요.  (모양 SS→SS)
  - 오답2 [기타] "빨리 말하면서 이해하셨는지 확인할게요." — '빨리'는 slowly를 반대말로 뒤집은 것(규칙 ⑤) — 아무도 하지 않을 말이라 듣지 않고 걸러짐. 말하는 방식만 다른 세부로
    - 새 값: **"크게 말하면서 이해하셨는지 확인할게요."**
  - 빈칸 [정답둘] quickly / slowly / quietly / briefly (정답 slowly) — briefly — 'speak briefly'(짧게 말하기)도 청력·이해가 떨어진 노인에게 권하는 방법이라 장면에서 맞음
    - 새 값: answer `slowly` · quickly / slowly / quietly / formally
- **0.3** `I'll sit close so you can hear me better.` — 더 잘 들리시게 가까이 앉을게요.  (모양 SS→SS)
  - 빈칸 [기타] far / late / close / slow (정답 close) — late·slow — 'sit late/slow'는 뜻이 안 되는 말이라 읽기만 해도 걸러짐(파일럿 2)
    - 새 값: answer `close` · far / behind / close / apart
- **0.4** `Can you tell me in your own words what we just talked about?` — 방금 말씀드린 내용을 본인 말로 다시 말씀해 주시겠어요?  (모양 SS→SS)
  - 오답2 [안전] "방금 말씀드린 내용을 따님 말로 다시 말씀해 주시겠어요?" — '따님 말로' — 이해 확인(teach-back)의 주체를 환자에서 딸로 바꿈(확인 주체 바꾸기), 장면에 딸도 없음
    - 새 값: **"어제 말씀드린 내용을 본인 말로 다시 말씀해 주시겠어요?"**
  - 빈칸 [기타] first / own / last / short (정답 own) — last — 'in your last words'는 '유언'이라는 말이라 수술을 앞둔 노인 장면에 부적절
    - 새 값: answer `own` · first / own / best / short
- **0.5** `I'll write it down if that's easier for you.` — 그게 더 편하시면 적어드릴게요.  (모양 SS→SS)
  - 빈칸 [정답둘] draw / sign / write / copy (정답 write) — copy — 'copy it down'은 '받아 적다'로 write it down과 같은 뜻
    - 새 값: answer `write` · draw / sign / write / turn
- **order** [기타] 2↔3 교환이 자연스러움('Let me face you… / Please tell me if you need me to repeat anything. / I'll speak slowly…'). 3줄이 2줄의 'slowly'를 받게(still)
  - 3줄 "Please tell me if you need me to repeat anything." → **"If I still go too fast, please tell me to repeat it."** (ko: 그래도 빠르면 다시 말해 달라고 해 주세요)
  - why → 먼저 마주 보고, 천천히 말하며 이해를 확인하겠다고 한 뒤, 그래도 빠르면 다시 말해 달라고 청하고, 마지막에 본인 말로 되짚게 해요.

### 1. 소아 보호자 동반 안내
- **1.0** `You can stay with him until he's asleep.` — 잠들 때까지 아이 곁에 계셔도 됩니다.  (모양 SS→SS)
  - 오답1 [안전] "내일까지 아이 곁에 계셔도 됩니다." — '내일까지' — 보호자에게 지킬 수 없는 동반을 약속(잘못된 안심), 아무도 하지 않을 말이라 걸러지기도 함
    - 새 값: **"마스크를 쓸 때까지 아이 곁에 계셔도 됩니다."**
  - 오답2 [정답둘] "잠들 때까지 아이 곁에 서 계셔도 됩니다." — '서 계셔도' — 서서 곁에 있는 것도 곁에 있는 것이라 정답과 뜻이 같음
    - 새 값: **"잠들 때까지 복도에 계셔도 됩니다."**
  - 빈칸 [안전] awake / ready / quiet / asleep (정답 asleep) — awake — 넣어 읽으면 '깰 때까지 곁에 계셔도 돼요'라는 잘못된 약속. ready·quiet도 '준비될 때까지·진정될 때까지'로 장면에서 그럴듯함(정답 둘)
    - 새 값: answer `asleep` · dressed / weighed / changed / asleep
  - decoy [안전] `until he wakes` — 조립하면 'You can stay with him until he wakes' — 수술 끝까지 곁에 있다는 잘못된 약속
    - 새 값: `by the door`
- **1.2** `We'll help him feel safe the whole time.` — 내내 아이가 안전하다고 느끼도록 도울게요.  (모양 SS→SS)
  - 오답2 [기타] "내내 아이가 안전하다고 알리도록 도울게요." — '안전하다고 알리도록 도울게요' — 아이가 알리도록 돕는다는 뜻 모를 말(비문)
    - 새 값: **"잠깐 아이가 안전하다고 느끼도록 도울게요."**
  - 빈칸 [기타] sick / safe / late / angry (정답 safe) — late — 'feel late'는 뜻이 안 되는 말이라 걸러짐
    - 새 값: answer `safe` · sick / safe / bored / angry
  - decoy [정답둘] `before surgery` — 조립하면 'We'll help him feel safe before surgery' — 장면에서 그대로 맞는 말이고 ko(내내 안전하게)와도 거의 같음
    - 새 값: `in the car`
- **1.4** `Once he's asleep, I'll walk you back out to the waiting area.` — 아이가 잠들면 대기 구역까지 다시 안내해 드릴게요.  (모양 SS→SS)
  - 오답2 [안전] "아이가 깨면 대기 구역까지 다시 안내해 드릴게요." — '아이가 깨면' — 깰 때까지(수술 내내) 보호자가 곁에 있다는 잘못된 안심
    - 새 값: **"아이가 잠들면 대기 구역 위치를 알려드릴게요."**
- **order** [기타] 1↔2 교환이 자연스러움('I'll walk you through… / You can stay with him…'). 2줄이 1줄의 허락을 받게
  - 2줄 "I'll walk you through what to expect in the room." → **"Since you'll be there, I'll walk you through what to expect in the room."** (ko: 함께 계실 테니 방 안에서 일어날 일을 알려드릴게요)
  - why → 동반을 허락하고, 함께 있을 테니 방 안 일을 미리 알리고, 그동안 내내 안전하게 돕겠다고 안심시킨 뒤, 잠들면 대기 구역으로 안내한다고 해요.

### 2. 노인 피부 상태 사정
- **2.0** `I'm checking your skin for any fragile or bruised areas.` — 약해졌거나 멍든 부위가 있는지 피부를 확인하고 있어요.  (모양 SS→NS)
  - 오답1 [안전] "약해졌거나 멍든 부위가 있는지 피부를 닦고 있어요." — '피부를 닦고' — 피부 사정(확인)을 닦기로 바꿈. 확인이 빠지고 약한 피부를 문지르는 동작
    - 새 값: **"약해졌거나 멍든 부위가 있으면 수술팀에 전할게요."**
- **2.1** `We'll pad the pressure points to protect you.` — 압박이 가해지는 부위는 덧대서 보호해 드릴게요.  (모양 SS→SS)
  - 오답2 [안전] "압박이 가해지는 부위는 닦아서 보호해 드릴게요." — '닦아서' — 압박 손상 예방 처치(덧대기)를 닦기로 바꿈
    - 새 값: **"압박이 가해지는 부위는 덧대서 따뜻하게 해 드릴게요."**
- **2.2** `Let me know if any spot feels sore right now.` — 지금 아픈 부위가 있으면 알려주세요.  (모양 SS→SS)
  - 빈칸 [정답둘] dry / itchy / sore / pale (정답 sore) — dry·itchy — 피부 사정에서 '건조하거나 가려운 곳'도 그대로 묻는 말(정답 둘). pale — 'feels pale'은 문법에 안 맞아 걸러짐
    - 새 값: answer `sore` · smooth / normal / sore / soft
- **2.3** `Your skin looks a little thinner than it used to.` — 피부가 예전보다 조금 얇아지신 것 같아요.  (모양 SS→SS)
  - 오답2 [기타] "피부가 예전보다 조금 어두워지신 것 같아요." — 두 오답 모두 정답(18자)보다 김 — 하나는 정답 길이 이하로(세부만 바꿈)
    - 새 값: **"피부가 예전보다 조금 붉어지신 것 같아요."**
- **2.4** `I'm going to move your arm gently, so tell me if it pulls.` — 팔을 부드럽게 움직여 볼게요, 당기면 말씀해 주세요.  (모양 SS→SS)
  - 빈칸 [정답둘] firmly / gently / quickly / slowly (정답 gently) — slowly — 'move your arm slowly'도 얇은 피부 장면에서 맞는 말
    - 새 값: answer `gently` · firmly / gently / quickly / sharply
- **order** [기타] 2↔3('checking… / I'm going to move your arm… / Your skin looks…')·3↔4 교환이 모두 자연스러움. 줄마다 앞 줄을 받게(From what I see·Because it's thin·Once you're on the table)
  - 2줄 "Your skin looks a little thinner than it used to." → **"From what I see, your skin looks a little thinner than it used to."** (ko: 제가 보기엔 피부가 예전보다 조금 얇아지셨어요)
  - 3줄 "I'm going to move your arm gently, so tell me if it pulls." → **"Because it's thin, I'll move your arm gently — tell me if it pulls."** (ko: 얇으니까 팔을 부드럽게 움직일게요, 당기면 말씀해 주세요)
  - 4줄 "We'll pad the pressure points to protect you." → **"Once you're on the table, we'll pad the pressure points to protect you."** (ko: 수술대에 오르시면 압박 부위를 덧대서 보호해 드릴게요)
  - why → 피부를 살피고 있다고 알리고, 본 것을 설명하고, 얇으니 팔을 부드럽게 움직이며 당기면 말하라고 한 뒤, 수술대에서는 압박 부위를 덧댄다고 해요.

### 3. 소아 체중 기준 준비
- **3.0** `We dose his medications by his exact weight.` — 정확한 체중에 맞춰 약물 용량을 정합니다.  (모양 SS→SS)
  - 빈칸 [기타] age / height / weight / gown (정답 weight) — gown — 'by his exact gown' 동떨어진 말
    - 새 값: answer `weight` · age / height / weight / pulse
- **3.1** `Let me confirm the weight we have on file.` — 기록된 체중이 맞는지 확인할게요.  (모양 SS→NF)
  - 오답1 [정답둘] "기록된 체중이 맞는지 찾아볼게요." — '맞는지 찾아볼게요' — 기록된 체중이 맞는지 찾아보는 것이 곧 확인
    - 새 값: **"기록된 체중이 맞으면 용량표에 쓸게요."**
  - 오답2 [안전] "기록된 체중이 맞는지 서명받을게요." — '서명받을게요' — 체중 확인을 보호자 서명으로 바꿈(빠뜨린 확인)
    - 새 값: **"체중은 킬로그램으로 기록해요."**
  - 빈칸 [기타] file / wall / scale / bed (정답 file) — wall·scale·bed — 관사 없이 'on ___'에 들어가 'on file'만 문법에 맞음(관사로 걸러짐)
    - 새 값: answer `file` · file / call / duty / hold
- **3.2** `This keeps everything safe and accurate for him.` — 이렇게 하면 아이에게 안전하고 정확하게 해줄 수 있어요.  (모양 SS→SS)
  - 빈칸 [기타] secret / accurate / costly / noisy (정답 accurate) — secret·costly·noisy — 체중 용량 장면과 동떨어진 말
    - 새 값: answer `accurate` · estimated / accurate / average / rounded
- **3.3** `Can you tell me the last time he was weighed?` — 아이 체중을 마지막으로 잰 게 언제였나요?  (모양 SS→SP)
  - 오답1 [안전] "아이 체중을 마지막으로 잰 곳이 어디였나요?" — '잰 곳이 어디였나요' — 확인할 것(마지막 체중 측정 시점)을 장소로 바꿈(선별 질문의 시점 바꾸기, 규칙 4)
    - 새 값: **"아이 체중을 마지막으로 잰 기록이 있으세요?"**
  - 오답2 [안전] "아이 열을 마지막으로 잰 게 언제였나요?" — '아이 열을' — 확인 대상(체중)을 체온으로 바꿈
    - 새 값: **"체중을 다시 잴 테니 신발을 벗겨 주세요."**
  - 빈칸 [정답둘] washed / dressed / fed / weighed (정답 weighed) — fed — 'the last time he was fed'는 수술 전 금식 확인에서 그대로 쓰는 질문
    - 새 값: answer `weighed` · washed / dressed / bathed / weighed
- **3.4** `Every child's dose is calculated from their weight, not their age.` — 아이의 용량은 나이가 아니라 체중으로 계산됩니다.  (모양 SS→SS)
  - 오답2 [기타] "아이의 용량은 나이가 아니라 체중으로 저장됩니다." — '저장됩니다' — 오답1 '기록됩니다'와 뜻이 같아 두 오답이 겹치고 말도 어색함
    - 새 값: **"어른의 용량은 나이가 아니라 체중으로 계산됩니다."**
  - 빈칸 [기타] doubled / stored / calculated / printed (정답 calculated) — doubled·stored·printed — 'is stored/printed from their weight'는 뜻이 안 되는 말
    - 새 값: answer `calculated` · guessed / rounded / calculated / averaged
- **order** [기타] 2↔3 교환이 자연스러움('…by his exact weight. / Can you tell me the last time he was weighed? / So let me confirm the weight we have on file.'). 3줄이 2줄의 기록(on file)을 받게
  - 3줄 "Can you tell me the last time he was weighed?" → **"It says eighteen kilos — when was he last weighed?"** (ko: 기록엔 18킬로인데, 마지막으로 잰 게 언제인가요?)
  - why → 체중이 기준이라고 알리고, 그래서 기록된 체중을 확인하고, 기록된 값을 읽어 주며 마지막 측정 시점을 묻고, 이 과정이 안전을 위한 것이라고 마무리해요.

### 4. 노인 인지 상태 확인
- **4.0** `Can you tell me your name and where you are today?` — 성함과 오늘 여기가 어딘지 말씀해 주시겠어요?  (모양 SS→SS)
  - 오답1 [정답둘] "성함과 오늘 날짜가 며칠인지 말씀해 주시겠어요?" — '오늘 날짜가 며칠인지' — 같은 상황 4.3 정답(날짜 질문)과 같은 말
    - 새 값: **"성함과 여기 오신 이유를 말씀해 주시겠어요?"**
  - 빈칸 [기타] shirt / mask / tray / name (정답 name) — shirt·mask·tray — 지남력 질문과 동떨어진 말
    - 새 값: answer `name` · dose / room / chart / name
- **4.1** `There are no wrong answers — just take your time.` — 틀린 답은 없어요 — 천천히 하셔도 됩니다.  (모양 SS→SS)
  - 오답2 [정답둘] "틀린 답은 없어요 — 편안하게 하셔도 됩니다." — '편안하게 하셔도' — take your time(천천히)과 뜻이 거의 같음
    - 새 값: **"틀린 답은 없어요 — 짧게만 답하셔도 됩니다."**
- **4.4** `You're doing fine — this is just part of our routine check.` — 잘하고 계세요 — 이건 그냥 일상적인 확인 절차예요.  (모양 SS→SS)
  - 오답1 [기타] "잘하고 계세요 — 이건 그냥 일상적인 약 확인이에요." — '약 확인' — en에 약(medication)이 없어 바꾼 자리가 들리지 않음(③)
    - 새 값: **"잘하고 계세요 — 이건 그냥 마지막 확인 절차예요."**
- **order** [기타] 1↔2 교환이 자연스러움(묻기 전에 '틀린 답은 없어요'라고 하는 것도 흔함). 2줄이 1줄의 대답을 받게(Thank you)
  - 2줄 "There are no wrong answers — just take your time." → **"Thank you — there are no wrong answers, so take your time."** (ko: 고마워요 — 틀린 답은 없으니 천천히 하세요)
  - why → 이름과 장소를 묻고, 대답에 고마워하며 틀려도 괜찮다고 안심시키고, 다음으로 날짜를 묻고, 일상적인 확인이라고 마무리해요.

### 5. 소아 금식 시간 안내
- **5.0** `When did she last have anything to eat or drink?` — 마지막으로 뭔가 먹거나 마신 게 언제였나요?  (모양 SS→SF)
  - 오답1 [안전] "마지막으로 뭔가 먹거나 토한 게 언제였나요?" — '토한 게' — 금식 확인 대상(마신 것)을 구토로 바꿈
    - 새 값: **"마지막으로 뭔가 먹거나 마신 시간을 적어 주시겠어요?"**
  - 오답2 [안전] "처음으로 뭔가 먹거나 마신 게 언제였나요?" — '처음으로' — 마지막 섭취를 첫 섭취로(반대말 뒤집기이자 금식 확인 시점 바꾸기)
    - 새 값: **"금식 시간은 마취팀이 정한 지침을 따라요."**
  - 빈칸 [기타] spill / share / drink / lift (정답 drink) — lift — 'anything to eat or lift'는 뜻이 안 되는 말
    - 새 값: answer `drink` · spill / share / drink / read
- **5.1** `Clear liquids and solids have different cutoff times.` — 맑은 액체와 고형식은 제한 시간이 다릅니다.  (모양 SS→SS)
  - 빈칸 [기타] cutoff / visiting / parking / lunch (정답 cutoff) — parking·lunch — 금식 장면과 동떨어진 말
    - 새 값: answer `cutoff` · cutoff / visiting / dosing / discharge
- **5.4** `Clear liquids are allowed closer to surgery than solid food.` — 맑은 액체는 고형식보다 수술에 더 가까운 시간까지 허용됩니다.  (모양 FF→SF)
  - 오답1 [기타] "맑은 액체는 고형식보다 마취 전 준비가 더 쉽습니다." — 저작자가 둘 다 사실문으로 둔 문장 — 그런데 두 오답 모두 틀을 버린 뜻 모를 말이고(①) 바꾼 자리가 en에서 들리지 않음(③). 주어만 바꾼 같은 틀이 가능(모유 4시간 < 고형식은 ASA 기준으로도 참이라 해가 없음)
    - 새 값: **"모유는 고형식보다 수술에 더 가까운 시간까지 허용됩니다."**
  - 오답2 [기타] "맑은 액체는 고형식보다 수술 전 안내가 더 짧습니다." — '수술 전 안내가 더 짧습니다' — 뜻 모를 말(①③). 참인 다른 사실로(ASA: 맑은 액체 = 물·과육 없는 주스)
    - 새 값: **"맑은 액체에는 물과 과육 없는 사과 주스가 들어갑니다."**
  - decoy [정답둘] `than breast milk` — 조립하면 'Clear liquids are allowed closer to surgery than breast milk' — ASA 기준으로 참인 말(맑은 액체 2시간, 모유 4시간)
    - 새 값: `than last week`
- **order** [기타] 2↔3 교환이 자연스러움(주스 얘기 뒤에 제한 시간을 설명해도 됨)·1↔2도 경계. 2줄이 1줄의 대답을, 3줄이 2줄의 제한 시간을 받게
  - 2줄 "Clear liquids and solids have different cutoff times." → **"Depending on what she had, clear liquids and solids have different cutoffs."** (ko: 무엇을 먹었는지에 따라 맑은 액체와 고형식은 제한 시간이 달라요)
  - 3줄 "A little juice can push her surgery time back." → **"Because of those cutoffs, even a little juice can push her surgery time back."** (ko: 그 제한 시간 때문에 주스를 조금 마셔도 수술이 미뤄질 수 있어요)
  - why → 마지막 섭취를 묻고, 먹은 것에 따라 제한 시간이 다르다고 설명하고, 그 때문에 주스 한 모금도 일정에 영향을 준다고 알리고, 이 모두가 안전을 위한 것이라고 마무리해요.

### 6. 노인 다약제 정리
- **6.0** `Let's go through each medication one at a time.` — 약물을 하나씩 차례로 살펴볼게요.  (모양 SS→PN)
  - 오답1 [안전] "약물을 하나씩 따로 포장할게요." — '따로 포장할게요' — 약을 하나씩 살펴보는 확인(약물 재조정)을 포장으로 바꿈(빠뜨린 확인)
    - 새 값: **"가져오신 목록부터 받을게요."**
  - 오답2 [안전] "약물을 하나씩 차례로 세어 볼게요." — '세어 볼게요' — 무엇을 언제 먹는지 보는 확인을 알약 세기로 바꿈(그 순간 볼 것을 놓침)
    - 새 값: **"다 살펴본 약은 봉투에 다시 넣을게요."**
  - 빈칸 [기타] bandage / medication / invoice / luggage (정답 medication) — invoice·luggage — 약 정리 장면과 동떨어진 말
    - 새 값: answer `medication` · bandage / medication / syringe / wristband
- **6.1** `Which of these did you take this morning?` — 이 중에서 오늘 아침에 드신 건 어떤 건가요?  (모양 SS→NS)
  - 오답1 [안전] "이 중에서 어젯밤에 드신 건 어떤 건가요?" — '어젯밤에' — 확인 시점을 바꿔 수술 당일 아침 복용(항응고제·인슐린 등) 확인이 빠짐
    - 새 값: **"오늘 아침에 드신 약은 시간도 적을게요."**
  - 빈칸 [기타] weekend / morning / winter / birthday (정답 morning) — birthday — 'this birthday' 동떨어진 말
    - 새 값: answer `morning` · weekend / morning / winter / evening
- **6.2** `I'll flag any that could interact with anesthesia.` — 마취와 상호작용할 수 있는 약은 표시해 둘게요.  (모양 SS→NP)
  - 오답1 [안전] "마취와 상호작용할 수 있는 약은 따로 모아 둘게요." — '따로 모아 둘게요' — 의료진이 보게 하는 표시(flag)를 약 모아 두기로 바꿈(알림이 빠짐)
    - 새 값: **"표시해 둔 약은 마취과 선생님께 알릴게요."**
  - 오답2 [안전] "진통제와 상호작용할 수 있는 약은 표시해 둘게요." — '진통제와' — 표시 기준(마취와의 상호작용)을 진통제로 좁힘(표시할 약을 놓침)
    - 새 값: **"약 이름을 하나씩 소리 내어 읽어 드릴게요."**
- **6.3** `Some of these can raise your bleeding risk during surgery.` — 이 중 일부는 수술 중 출혈 위험을 높일 수 있어요.  (모양 SS→SS)
  - 빈칸 [기타] bleeding / fever / hair / sleep (정답 bleeding) — hair·sleep — 'hair risk·sleep risk' 동떨어진 말
    - 새 값: answer `bleeding` · bleeding / fever / fall / rash
- **6.4** `I want to make sure nothing gets missed or doubled.` — 빠뜨리거나 중복되는 약이 없는지 확실히 하고 싶어요.  (모양 SS→NS)
  - 오답1 [기타] "빠뜨리거나 중복되는 약이 없는지 확실히 적어 두고 싶어요." — '없는지 확실히 적어 두고 싶어요' — 뜻이 어색한 말(없는지를 적다)이고 정답에 기록을 더한 꼴
    - 새 값: **"빠뜨리거나 중복된 약이 있으면 바로 알려 드릴게요."**
  - 오답2 [정답둘] "놓치거나 중복되는 약이 없는지 확실히 하고 싶어요." — '놓치거나' — 빠뜨리다와 같은 뜻이라 정답과 같은 말
    - 새 값: **"빠뜨리거나 바뀐 약이 없는지 확실히 하고 싶어요."**
  - 빈칸 [기타] stored / shared / sold / doubled (정답 doubled) — stored·shared·sold — 'nothing gets missed or sold' 동떨어진 말
    - 새 값: answer `doubled` · crushed / refilled / labeled / doubled
  - decoy [기타] `or hidden` — 어느 청크 자리에도 맞지 않음('nothing gets or hidden') — 모양으로 걸러짐
    - 새 값: `spilled or broken`
- **order** [기타] 1↔2·2↔3·3↔4 교환이 모두 자연스러움(4줄 'I want to make sure nothing gets missed…'는 목적문이라 어디에 둬도 됨). 줄마다 앞 줄을 받게(As we go·the ones you took·Because of that)
  - 2줄 "Which of these did you take this morning?" → **"As we go, tell me which of these you took this morning."** (ko: 하나씩 보면서 오늘 아침에 드신 걸 말씀해 주세요)
  - 3줄 "Some of those can raise your bleeding risk during surgery." → **"Some of the ones you took can raise your bleeding risk during surgery."** (ko: 드신 것 중 일부는 수술 중 출혈 위험을 높일 수 있어요)
  - 4줄 "I want to make sure nothing gets missed or doubled." → **"Because of that, I'll flag any that could interact with anesthesia."** (ko: 그래서 마취와 상호작용할 수 있는 약은 표시해 둘게요) note: 목적→표시 icon: check→bulb
  - why → 하나씩 보겠다고 알리고, 그러면서 오늘 아침 복용을 묻고, 드신 약 중 출혈 위험이 있는 것을 설명한 뒤, 그 때문에 마취와 상호작용할 약을 표시하겠다고 해요.

### 7. 소아 분리 불안 완화
- **7.0** `We can bring his favorite toy into the room.` — 아이가 가장 좋아하는 장난감을 방에 가져올 수 있어요.  (모양 SS→SS)
  - 빈칸 [안전] card / toy / meal / shoe (정답 toy) — meal — 넣어 읽으면 금식 중인 아이에게 좋아하는 음식을 가져온다는 말
    - 새 값: answer `toy` · card / toy / chair / shoe
- **7.1** `You'll stay right beside him until he's asleep.` — 아이가 잠들 때까지 바로 곁에 계실 수 있어요.  (모양 SS→SS)
  - 오답1 [안전] "아이가 깰 때까지 바로 곁에 계실 수 있어요." — '깰 때까지' — 수술 내내 곁에 있다는 잘못된 약속
    - 새 값: **"아이가 잠들 때까지 바로 문 앞에 계실 수 있어요."**
  - 오답2 [기타] "아이가 울 때까지 바로 곁에 계실 수 있어요." — '울 때까지' — 아무도 하지 않을 말이라 듣지 않고 걸러짐
    - 새 값: **"마스크를 쓸 때까지 바로 곁에 계실 수 있어요."**
- **7.2** `Let's make this feel like a calm, safe game for him.` — 아이에게는 차분하고 안전한 놀이처럼 느끼게 해줄게요.  (모양 SS→SS)
  - 오답2 [기타] "아이에게는 즐겁고 시끄러운 놀이처럼 느끼게 해줄게요." — '시끄러운' — calm을 반대말로 뒤집은 것(⑤), 아무도 하지 않을 말
    - 새 값: **"어머님께는 차분하고 안전한 놀이처럼 느끼게 할게요."**
  - 빈칸 [정답둘] loud / quick / calm / messy (정답 calm) — quick — 'a quick, safe game'도 분리 불안 장면에서 좋은 말
    - 새 값: answer `calm` · loud / rough / calm / messy
- **7.3** `Some kids do better holding something soft from home.` — 집에서 가져온 부드러운 것을 안고 있으면 더 나은 아이들도 있어요.  (모양 SS→SS)
  - 오답2 [정답둘] "집에서 가져온 부드러운 것을 들고 있으면 더 나은 아이들도 있어요." — '들고 있으면' — holding의 다른 번역(안고·들고)이라 정답과 같은 뜻
    - 새 값: **"집에서 가져온 부드러운 것을 보고 있으면 더 나은 아이들도 있어요."**
- **7.4** `It's okay if he cries — that's a normal reaction.` — 울어도 괜찮아요 — 정상적인 반응이에요.  (모양 SS→SS)
  - 오답2 [안전] "울어도 괜찮아요 — 금방 그칠 거예요." — '금방 그칠 거예요' — 보호자에게 지킬 수 없는 결과를 약속(잘못된 안심)
    - 새 값: **"울어도 괜찮아요 — 어머님 탓이 아니에요."**
- **order** [기타] 1↔2('You'll stay right beside him… / We can bring his favorite toy…')·2↔3('With the toy'가 1줄을 가리켜 2줄 자리에 와도 됨) 교환이 자연스러움. 줄마다 바로 앞 줄을 받게
  - 2줄 "You'll stay right beside him until he's asleep." → **"With the toy in his arms, you'll stay right beside him until he's asleep."** (ko: 장난감을 안은 아이 곁에 잠들 때까지 계실 수 있어요)
  - 3줄 "With the toy, let's make this feel like a calm, safe game for him." → **"With you there, let's make this feel like a calm, safe game."** (ko: 어머님이 곁에 계시니 차분하고 안전한 놀이처럼 느끼게 해요)
  - 4줄 "It's okay if he cries — that's a normal reaction." → **"Even so, it's okay if he cries — that's a normal reaction."** (ko: 그래도 울어도 괜찮아요, 정상적인 반응이에요)
  - why → 좋아하는 장난감을 허락하고, 그걸 안은 채 잠들 때까지 곁에 있게 하고, 엄마가 곁에 있으니 놀이처럼 느끼게 하겠다고 한 뒤, 그래도 울 수 있고 정상이라고 안심시켜요.

### 8. 노인 낙상 위험 이송
- **8.0** `I've got the side rails up and I'm right here with you.` — 옆 난간을 올렸고 제가 바로 옆에 있어요.  (모양 SS→NS)
  - 오답1 [정답둘] "옆 난간을 올렸고 제가 바로 옆에 앉아 있어요." — '옆에 앉아 있어요' — 정답(바로 옆에 있어요)에 앉는 동작만 더한 말
    - 새 값: **"옆 난간을 올렸으니 이제 천천히 출발할게요."**
  - 오답2 [안전] "뒤 난간을 올렸고 제가 바로 옆에 있어요." — '뒤 난간을' — 올린 난간을 옆→뒤로 바꿈(옆 난간이 내려간 채 이송 — 낙상), 이송 침대에 '뒤 난간'도 없음
    - 새 값: **"옆 난간을 올렸고 담요도 덮어 드렸어요."**
- **8.1** `Please don't try to move on your own — let us do the work.` — 혼자 움직이려 하지 마세요 — 저희가 할게요.  (모양 SS→FF)
  - 오답1 [안전] "혼자 움직이려 하지 마세요 — 저희가 지켜볼게요." — '저희가 지켜볼게요' — 환자가 움직이고 간호사는 지켜본다는 말(낙상 위험 환자 스스로 이동)
    - 새 값: **"어지러우실 때 혼자 움직이면 넘어지기 쉬워요."**
  - 오답2 [안전] "혼자 일어나려 하지 마세요 — 저희가 할게요." — '일어나려' — 금지 범위를 일어나기로 좁힘(돌아눕기·미끄러져 내려오기는 열림). 금지 문장이라 세부를 바꿀 곳이 없어 참인 사실 둘로
    - 새 값: **"이송할 때는 저희가 침대째 밀어서 옮겨요."**
  - 빈칸 [정답둘] shopping / work / cleaning / driving (정답 work) — driving — 'let us do the driving'은 '이동은 저희가 할게요'로 이송 장면에서 맞는 말. shopping·cleaning은 동떨어진 말
    - 새 값: answer `work` · talking / work / paperwork / charting
- **8.2** `We'll go slowly and keep you steady the whole way.` — 천천히 가면서 내내 안정되게 잡아드릴게요.  (모양 SS→PS)
  - 오답1 [안전] "천천히 가면서 내내 따뜻하게 덮어드릴게요." — '따뜻하게 덮어드릴게요' — 낙상을 막는 처치(안정되게 잡기)를 담요 덮기로 바꿈. 환자는 '잡아 달라'고 청함
    - 새 값: **"침대 높이를 낮추고 나서 천천히 갈게요."**
  - 빈칸 [기타] quiet / late / steady / busy (정답 steady) — late — 'keep you late'는 뜻이 안 되는 말
    - 새 값: answer `steady` · quiet / waiting / steady / busy
- **8.3** `Let me lock the wheels before you shift at all.` — 조금이라도 움직이시기 전에 바퀴부터 고정할게요.  (모양 SS→PF)
  - 오답1 [안전] "조금이라도 움직이시기 전에 난간부터 고정할게요." — '난간부터 고정' — 옮겨 눕기 전 바퀴 고정을 난간으로 바꿈(침대가 밀려 낙상)
    - 새 값: **"바퀴를 고정하기 전에 두 침대를 나란히 댈게요."**
  - 오답2 [안전] "조금이라도 움직이시기 전에 베개부터 올려 드릴게요." — '베개부터 올려 드릴게요' — 바퀴 고정을 편의 동작으로 바꿈
    - 새 값: **"바퀴가 풀려 있으면 침대가 밀려날 수 있어요."**
- **8.4** `Tell me right away if you feel dizzy or off balance.` — 어지럽거나 균형이 안 잡히면 바로 말씀해 주세요.  (모양 SS→SS)
  - 오답1 [안전] "어지럽거나 균형이 안 잡히면 천천히 말씀해 주세요." — '천천히 말씀해' — 낙상 직전 신호 보고를 늦춤
    - 새 값: **"어지럽거나 균형이 안 잡히면 바로 손을 들어 주세요."**
- **order** [기타] 3줄이 15단어를 넘음(18). 1↔2 교환도 자연스러움('Let me lock the wheels… / I've got the side rails up…'). 2줄이 1줄의 난간을 받게
  - 2줄 "Let me lock the wheels before you shift at all." → **"With the rails up, let me lock the wheels before you shift at all."** (ko: 난간을 올렸으니 움직이시기 전에 바퀴부터 고정할게요)
  - 3줄 "With the wheels locked, please don't try to move on your own — let us do the work." → **"With the wheels locked, don't move on your own — let us do it."** (ko: 바퀴가 고정됐으니 혼자 움직이지 마세요, 저희가 할게요)
  - why → 난간과 곁에 있음을 알리고, 난간을 올린 채 바퀴를 고정하고, 바퀴가 고정됐으니 혼자 움직이지 말라고 한 뒤, 어지러우면 바로 알리라고 해요.

### 9. 소아 정맥로 확보 배려
- **9.0** `We'll use numbing cream before the IV.` — IV 넣기 전에 마취 크림을 발라드릴게요.  (모양 SS→NP)
  - 오답1 [안전] "IV 넣기 전에 소독 크림을 발라드릴게요." — '소독 크림' — 바르는 약(마취 크림)을 다른 것으로 바꿈(아이에게 마취 없이 바늘). 처치·검사를 바꾸지 않도록 뒤 단계로
    - 새 값: **"크림이 충분히 들면 그때 IV를 넣을게요."**
  - 오답2 [안전] "IV 넣은 뒤에 마취 크림을 발라드릴게요." — 'IV 넣은 뒤에' — 처치 시점을 바늘 뒤로 바꿈
    - 새 값: **"마취 크림을 바르기 전에 손등을 닦아 드릴게요."**
- **9.2** `We'll do it as quickly and gently as possible.` — 최대한 빠르고 부드럽게 해드릴게요.  (모양 SS→SS)
  - 빈칸 [기타] loudly / rarely / cheaply / gently (정답 gently) — rarely·cheaply — 'as quickly and rarely/cheaply as possible' 동떨어지거나 뜻이 안 되는 말
    - 새 값: answer `gently` · loudly / roughly / loosely / gently
  - decoy [정답둘] `as carefully` — 조립하면 'We'll do it as carefully and gently as possible' — ko와 거의 같은 약속
    - 새 값: `as late`
- **9.3** `The cream needs a few minutes to start working.` — 크림이 듣기까지 몇 분 걸려요.  (모양 SS→SS)
  - 오답1 [기타] "크림이 듣기까지 몇 시간 걸려요." — 두 오답 모두 정답(13자)보다 김 — 하나는 정답 길이 이하로
    - 새 값: **"크림이 듣기까지 몇 초 걸려요."**
  - 오답2 [기타] "크림이 닦이기까지 몇 분 걸려요." — '닦이기까지' — 뜻이 어색한 말(크림이 닦인다)
    - 새 값: **"크림이 마르기까지 몇 분 걸려요."**
  - 빈칸 [기타] years / weeks / minutes / turns (정답 minutes) — years·weeks·turns — 시간 단위 묶음 돌려쓰기·동떨어진 말(크림이 몇 년 걸린다)
    - 새 값: answer `minutes` · seconds / doses / minutes / tubes
- **9.4** `She might feel a quick pinch, but it won't last long.` — 따끔할 수 있지만 오래가지는 않을 거예요.  (모양 SS→FN)
  - 오답1 [안전] "따끔할 수 있지만 크게 울지는 않을 거예요." — '크게 울지는 않을 거예요' — 보호자에게 아이 반응을 약속(잘못된 안심)
    - 새 값: **"크림을 발라도 누르는 느낌은 남을 수 있어요."**
  - 오답2 [안전] "따뜻할 수 있지만 오래가지는 않을 거예요." — '따뜻할 수 있지만' — 아픔 예고를 따뜻함으로 바꿈(거짓 안심). 결과 예고라 세부를 바꿀 곳이 없어 참인 사실·뒤 단계로
    - 새 값: **"IV를 넣으면 테이프로 고정해요."**
- **order** [기타] 3↔4 교환이 자연스러움('…You can hold her… / She might feel a quick pinch…'), 2↔3도 경계. 3줄이 2줄(크림이 듣는다)을, 4줄이 3줄(따끔한 순간)을 받게
  - 3줄 "She might feel a quick pinch, but it won't last long." → **"Even once it works, she may feel a quick pinch."** (ko: 크림이 들어도 잠깐 따끔할 수는 있어요)
  - 4줄 "You can hold her and help keep her calm." → **"For that moment, you can hold her and help keep her calm."** (ko: 그 순간에는 아이를 안고 진정하도록 도와주셔도 돼요)
  - why → 크림을 먼저 바른다고 알리고, 듣는 데 시간이 걸린다고 설명하고, 크림이 들어도 따끔할 수 있다고 알린 뒤, 그 순간 보호자가 안아 줄 수 있다고 해요.

### 10. 노인 섬망 위험 선별
- **10.0** `Have you ever felt confused after surgery before?` — 예전 수술 후에 혼란스러웠던 적이 있으세요?  (모양 SS→SF)
  - 오답1 [안전] "예전 수술 후에 아팠던 적이 있으세요?" — '아팠던 적이' — 섬망 선별 대상(수술 후 혼란 이력)을 통증으로 바꿈
    - 새 값: **"예전 수술 후 일을 가족분께도 여쭤봐도 될까요?"**
  - 오답2 [안전] "예전 수술 전에 혼란스러웠던 적이 있으세요?" — '수술 전에' — 선별할 것(수술 뒤 혼란 이력)을 수술 전으로 바꿈
    - 새 값: **"섬망은 수술 뒤 노인에게 흔히 생겨요."**
- **10.2** `Keeping your glasses and hearing aids nearby helps.` — 안경과 보청기를 가까이 두는 것이 도움이 됩니다.  (모양 SS→SS)
  - 오답1 [정답둘] "안경과 시계를 가까이 두는 것이 도움이 됩니다." — '시계' — 시계·달력(시간 지남력 도구)도 섬망 예방에 실제로 권하는 것이라 참인 말
    - 새 값: **"안경과 지갑을 가까이 두는 것이 도움이 됩니다."**
- **10.3** `Getting good sleep and staying oriented can help prevent it.` — 잘 자고 지남력을 유지하면 예방에 도움이 돼요.  (모양 SS→SS)
  - 빈칸 [기타] sleep / sugar / salt / noise (정답 sleep) — noise — 'Getting good noise' 뜻이 안 되는 말
    - 새 값: answer `sleep` · sleep / sugar / salt / news
- **10.4** `Your family noticing any sudden confusion is important too.` — 갑작스러운 혼란을 가족이 알아차리는 것도 중요해요.  (모양 SS→SS)
  - 빈칸 [정답둘] slow / mild / sudden / rare (정답 sudden) — mild — 'any mild confusion'도 가족이 알아차려야 할 것이라 장면에서 맞음
    - 새 값: answer `sudden` · slow / expected / sudden / rare
  - decoy [정답둘] `for the nurses` — 조립하면 '…any sudden confusion is important for the nurses' — ko(가족이 알아차리는 것도 중요해요)와 거의 같음
    - 새 값: `is unusual`
- **order** [기타] 3↔4 교환이 자연스러움('…lower the risk of delirium. / Your family noticing… too. / To lower it, keeping your glasses…' — 'it'이 위험을 가리켜 그대로 읽힘). 'too'는 어느 줄 뒤에도 붙음. 4줄이 3줄의 안경·보청기를 받게
  - 4줄 "Your family noticing any sudden confusion is important too." → **"Along with those, your family noticing any sudden confusion is important."** (ko: 그것들과 함께, 가족이 갑작스러운 혼란을 알아차리는 것도 중요해요)
  - why → 예전 경험을 묻고, 위험을 낮추겠다고 하고, 그 방법으로 안경과 보청기를 두라고 안내한 뒤, 그것들과 함께 가족도 변화를 봐 달라고 해요.

### 11. 소아 최근 감염·접종 확인
- **11.0** `Has she had any fever, cough, or cold recently?` — 최근에 열이나 기침, 감기 증상이 있었나요?  (모양 SS→NS)
  - 오답1 [안전] "예전에 열이나 기침, 감기 증상이 있었나요?" — '예전에' — 물을 시점(최근)을 예전으로 바꿈. 마취에 걸리는 최근 감염 확인을 놓침(규칙 4)
    - 새 값: **"열이나 기침이 있었다면 날짜도 여쭤볼게요."**
  - 오답2 [안전] "최근에 열이나 기침, 구토 증상이 있었나요?" — '구토 증상' — 나열 항목 하나(감기)를 옆 항목으로 바꿈. 마취 전 상기도 감염 확인(후두경련 위험)을 놓침
    - 새 값: **"최근 열, 기침, 감기 증상을 여기 적어 주시겠어요?"**
- **11.1** `When did she get her last vaccination?` — 마지막 예방접종은 언제 맞았나요?  (모양 SS→SF)
  - 오답1 [안전] "마지막 예방접종은 어디서 맞았나요?" — '어디서' — 확인할 것(접종 시점)을 장소로 바꿈
    - 새 값: **"마지막 예방접종 날짜가 수첩에 있나요?"**
  - 오답2 [안전] "마지막 예방접종은 누가 놔줬나요?" — '누가 놔줬나요' — 접종 시점 확인을 놓은 사람으로 바꿈. 질문 틀에서 바꿀 세부가 모두 확인 대상이라 하나는 같은 대상을 다른 방법으로, 하나는 참인 사실로
    - 새 값: **"독감 주사는 해마다 새로 맞아요."**
  - 빈칸 [기타] vacation / haircut / holiday / vaccination (정답 vaccination) — vacation — 철자·소리만 닮은 말(TASK 6), haircut·holiday — 동떨어진 말
    - 새 값: answer `vaccination` · X-ray / filling / stitches / vaccination
- **11.2** `A recent infection can affect anesthesia safety.` — 최근 감염은 마취 안전에 영향을 줄 수 있어요.  (모양 SS→SS)
  - 오답2 [기타] "최근 감염은 수술 비용에 영향을 줄 수 있어요." — '수술 비용' — 두 군데(마취→수술, 안전→비용)를 바꾼 데다 장면에서 아무도 하지 않을 말
    - 새 값: **"최근 감염은 회복 속도에 영향을 줄 수 있어요."**
- **11.4** `I'll let the anesthesia team know what you told me.` — 말씀해 주신 내용을 마취팀에 전달할게요.  (모양 SS→SP)
  - 오답2 [정답둘] "말씀해 주신 내용을 마취팀과 검토할게요." — '마취팀과 검토할게요' — 검토하려면 전하게 되므로 정답에 하나를 더한 말
    - 새 값: **"말씀해 주신 내용을 다시 여쭤볼게요."**
  - 빈칸 [기타] know / thank / pay / hug (정답 know) — thank·pay·hug — 'let the team thank/pay/hug what you told me'는 문법이 안 맞아 걸러짐. 동사 자리는 know만 들어가니 빈칸을 anesthesia로
    - 새 값: answer `anesthesia` · anesthesia / billing / cleaning / security
  - decoy [기타] `what I found` — 'know what' 청크와 겹쳐 어느 자리에도 맞지 않음('know what what I found')
    - 새 값: `I found`
- **order** [기타] 2↔3 교환이 자연스러움('…cold recently? / A recent infection can affect anesthesia safety. / Thank you. When did she get her last vaccination?'). 3줄이 1·2줄의 두 답을 받게
  - 3줄 "A recent infection can affect anesthesia safety." → **"Both answers matter for anesthesia safety."** (ko: 두 답 모두 마취 안전에 중요해요)
  - why → 최근 증상을 묻고, 고마워하며 마지막 접종을 묻고, 두 답 모두 마취 안전에 중요하다고 설명한 뒤, 들은 내용을 마취팀에 전하겠다고 해요.

### 12. 노인 저체온 취약성
- **12.1** `We'll use a warming device during your surgery.` — 수술 중에는 보온 장치를 사용할 거예요.  (모양 SS→SP)
  - 오답2 [안전] "수술 후에는 보온 장치를 사용할 거예요." — '수술 후에는' — 보온 시점을 수술 뒤로 바꿈(수술 중 저체온)
    - 새 값: **"수술 전에 보온 장치가 잘 되는지 점검할게요."**
- **12.2** `Staying warm helps you heal and stay safe.` — 따뜻하게 지내는 것이 회복과 안전에 도움이 됩니다.  (모양 SS→SS)
  - 빈칸 [기타] rude / rich / tiny / safe (정답 safe) — rude·rich·tiny — 동떨어진 말
    - 새 값: answer `safe` · cold / hungry / awake / safe
- **12.3** `Older skin loses heat faster than you'd think.` — 나이 든 피부는 생각보다 빨리 열을 잃어요.  (모양 SS→SS)
  - 오답1 [기타] "젊은 피부는 생각보다 빨리 열을 잃어요." — '젊은' — Older를 반대말로 뒤집은 것(⑤)
    - 새 값: **"아기 피부는 생각보다 빨리 열을 잃어요."**
  - 빈칸 [기타] heat / color / sound / oil (정답 heat) — sound — 'skin loses sound' 동떨어진 말
    - 새 값: answer `heat` · heat / color / blood / oil
- **12.4** `I'll keep checking your temperature throughout the case.` — 수술 내내 체온을 계속 확인할게요.  (모양 SS→PF)
  - 오답1 [안전] "수술 끝나고 체온을 계속 확인할게요." — '수술 끝나고' — 체온 감시 시점을 수술 뒤로 바꿈(수술 중 감시가 빠짐)
    - 새 값: **"지금 체온을 한 번 재 두고 시작할게요."**
  - 오답2 [안전] "수술 내내 체온을 직접 알려드릴게요." — '직접 알려드릴게요' — 감시를 환자에게 알려 주기로 바꿈(마취 중에는 들을 수도 없음). 두 오답 모두 정답보다 김
    - 새 값: **"수술 중에는 체온이 쉽게 떨어져요."**
- **order** [기타] 1↔2('We'll use a warming device… / I'll bring you a warmed blanket…')·3↔4('…keep checking your temperature… / That's because older skin…') 교환이 자연스러움. 줄마다 앞 줄을 받게
  - 2줄 "We'll use a warming device during your surgery." → **"After this blanket, we'll use a warming device during your surgery."** (ko: 이 담요 다음엔 수술 중에 보온 장치를 쓸 거예요)
  - 3줄 "That's because older skin loses heat faster than you'd think." → **"Both are needed because older skin loses heat faster than you'd think."** (ko: 나이 든 피부는 생각보다 열을 빨리 잃어서 둘 다 필요해요)
  - 4줄 "I'll keep checking your temperature throughout the case." → **"Because of that, I'll keep checking your temperature throughout the case."** (ko: 그래서 수술 내내 체온을 계속 확인할게요)
  - why → 담요를 바로 주겠다고 하고, 그다음 수술 중 보온 장치를 쓴다고 알리고, 둘 다 필요한 이유를 설명한 뒤, 그래서 체온을 계속 확인하겠다고 해요.

### 13. 소아 연령별 설명법
- **13.2** `You're being so brave — I'll be right here with you.` — 정말 용감하구나 — 내가 바로 옆에 있을게.  (모양 SS→SS)
  - decoy [정답둘] `and I'll wait` — 조립하면 'You're being so brave — and I'll wait right here with you' — ko(내가 바로 옆에 있을게)와 거의 같음
    - 새 값: `I'll call`
- **13.4** `It's okay to feel a little nervous — lots of kids do.` — 조금 긴장돼도 괜찮아 — 많은 아이들이 그래.  (모양 SS→SS)
  - 빈칸 [정답둘] sleepy / nervous / proud / cold (정답 nervous) — sleepy — 진정제를 먹은 아이에게 'a little sleepy — lots of kids do'도 맞는 말. cold도 수술실에서 그럴듯함
    - 새 값: answer `nervous` · guilty / nervous / proud / lucky
- **order** [기타] 1↔2·3↔4 교환이 자연스러움(스티커 고르기와 긴장 공감은 어느 순서도 됨). 공감을 앞에 두고 줄마다 앞 줄을 받게(To help·With the mask on·Before your nap)
  - 1줄 "The sleepy medicine works like a magic mask, no big needle." → **"It's okay to feel a little nervous — lots of kids do."** (ko: 조금 긴장돼도 괜찮아, 많은 아이들이 그래) note: 설명→공감 icon: baby→faceWorried
  - 2줄 "You'll take a nap and wake up when it's all done." → **"To help, the sleepy medicine works like a magic mask — no big needle."** (ko: 걱정 덜게, 잠 오는 약은 마법 마스크 같아 — 큰 바늘은 없어) note: 안내→설명 icon: star→baby
  - 3줄 "Do you want to pick which sticker goes on your arm?" → **"With the mask on, you'll take a nap and wake up when it's all done."** (ko: 마스크를 쓰면 낮잠을 자고 일어나면 다 끝나 있을 거야) note: 선택→안내 icon: bulb→star
  - 4줄 "It's okay to feel a little nervous — lots of kids do." → **"Before your nap, do you want to pick which sticker goes on your arm?"** (ko: 낮잠 자기 전에 팔에 붙일 스티커를 골라볼래?) note: 안심→선택 icon: faceWorried→bulb
  - why → 긴장해도 괜찮다고 먼저 받아 주고, 그걸 덜어 줄 마법 마스크를 설명하고, 마스크를 쓰면 낮잠을 잔다고 알린 뒤, 낮잠 전에 스티커를 고르게 해요.

### 14. 노인 사전연명의향 확인
- **14.0** `Thank you for telling me about your living will.` — 생전 유언장에 대해 말씀해 주셔서 감사합니다.  (모양 SS→SS)
  - 빈칸 [기타] bill / gown / will / bed (정답 will) — bill·gown·bed — 'living bill/gown/bed'는 뜻이 안 되는 말이라 걸러짐
    - 새 값: answer `will` · room / trust / will / wage
- **14.1** `Let's make sure your wishes are on the record for today.` — 오늘 뜻을 기록에 정확히 남겨 둘게요.  (모양 SS→SN)
  - 오답1 [안전] "오늘 뜻을 팀에게 정확히 말해 둘게요." — '팀에게 말해 둘게요' — 공식 기록을 말로 바꿈(사전연명의향이 기록에 남지 않음). 14.4 정답(팀이 알게)과도 겹침
    - 새 값: **"오늘 연락처를 기록에 정확히 남겨 둘게요."**
  - 오답2 [기타] "오늘 뜻을 기록에 정확히 알려 둘게요." — '기록에 알려 둘게요' — 뜻이 안 되는 말(비문)
    - 새 값: **"기록에 남긴 뒤 사본을 한 장 드릴게요."**
  - 빈칸 [기타] tomorrow / monday / yesterday / today (정답 today) — monday — 요일은 대문자(표기 오류)
    - 새 값: answer `today` · tomorrow / Monday / yesterday / today
- **14.2** `The team will discuss how this applies during surgery.` — 이게 수술 중 어떻게 적용될지 팀이 논의할 거예요.  (모양 SS→PF)
  - 오답1 [안전] "이게 수술 후 어떻게 적용될지 팀이 논의할 거예요." — '수술 후' — 적용을 논의할 때를 수술 뒤로 바꿈(수술 중 DNR 재논의가 빠짐)
    - 새 값: **"논의할 수 있게 이 서류를 차트에 넣어 둘게요."**
  - 오답2 [안전] "이게 수술 중 어떻게 적용될지 가족이 논의할 거예요." — '가족이 논의할' — 판단력 있는 환자의 결정을 가족 논의로 넘김(결정권을 가져감)
    - 새 값: **"사전연명의향서는 언제든 바꿀 수 있어요."**
  - decoy [안전] `after surgery` — 조립하면 'The team will discuss how this applies after surgery' — 오답1과 같은 시점 바꾸기
    - 새 값: `to your son`
- **14.3** `Has anything changed about your wishes since you signed this?` — 이걸 서명하신 이후로 뜻이 바뀐 게 있나요?  (모양 SS→NS)
  - 오답1 [안전] "이걸 서명하신 이후로 병원이 바뀐 게 있나요?" — '병원이 바뀐 게' — 확인 대상(바뀐 뜻)을 병원으로 바꿈
    - 새 값: **"뜻이 바뀌었다면 오늘 기록을 새로 고칠게요."**
  - decoy [기타] `since you read` — 'since you' 청크와 겹쳐 어느 자리에도 맞지 않음('since you since you read')
    - 새 값: `read this`
- **14.4** `I want to make sure the whole team knows your decision.` — 팀 전체가 환자분의 결정을 알도록 하고 싶어요.  (모양 SS→SS)
  - 빈칸 [기타] birthday / decision / address / hobby (정답 decision) — birthday·hobby — 동떨어진 말
    - 새 값: answer `decision` · schedule / decision / address / insurance
- **order** [기타] 2↔3 교환이 자연스럽고 오히려 임상 순서가 맞음 — 지금 뜻이 바뀌었는지 확인한 뒤에 기록해야 하는데 정답이 기록 → 확인 순서. 확인을 앞에 두고 줄마다 앞 줄을 받게
  - 2줄 "Let's make sure your wishes are on the record for today." → **"Has anything changed about your wishes since you signed it?"** (ko: 서명하신 이후로 뜻이 바뀐 게 있나요?) note: 기록→확인 icon: pencil→calendar
  - 3줄 "Has anything changed about your wishes since you signed this?" → **"With that answer, let's make sure your wishes are on the record for today."** (ko: 그 답대로 오늘 뜻을 기록에 정확히 남겨 둘게요) note: 확인→기록 icon: calendar→pencil
  - 4줄 "I want to make sure the whole team knows your decision." → **"Once it's recorded, I want the whole team to know your decision."** (ko: 기록되면 팀 전체가 결정을 알게 할게요)
  - why → 알려 준 것에 감사하고, 서명 이후 바뀐 뜻이 있는지 먼저 묻고, 그 답대로 오늘 기록에 남긴 뒤, 팀 전체가 결정을 알게 하겠다고 해요.

### 15. 노인 응급 인지저하 동의
- **15.0** `As his proxy, you can consent on his behalf.` — 대리인으로서 환자분을 대신해 동의하실 수 있어요.  (모양 SS→SS)
  - 빈칸 [기타] vote / swim / drive / consent (정답 consent) — swim·drive — 동떨어진 말
    - 새 값: answer `consent` · vote / pay / apply / consent
- **15.1** `I'll get the surgeon to explain the risks to you now.` — 외과의가 지금 위험성을 설명하도록 할게요.  (모양 SS→PF)
  - 오답1 [안전] "외과의가 지금 수술 절차를 설명하도록 할게요." — '수술 절차를' — 동의에 필요한 위험 설명을 절차 설명으로 바꿈
    - 새 값: **"외과의가 올 동안 동의서를 준비해 둘게요."**
  - 오답2 [안전] "외과의가 지금 위험성을 검토하도록 할게요." — '검토하도록' — 대리인에게 설명하기를 외과의 혼자 검토로 바꿈(설명이 빠짐)
    - 새 값: **"대리 동의도 위험 설명을 듣고 나서 해요."**
  - 빈칸 [기타] costs / risks / hours / rooms (정답 risks) — rooms — 'explain the rooms' 동떨어진 말
    - 새 값: answer `risks` · costs / risks / hours / rules
  - decoy [안전] `his brother` — 조립하면 'I'll get his brother to explain the risks to you now' — 위험 설명을 의사가 아닌 사람에게 맡김
    - 새 값: `the lights`
- **15.2** `We need to move quickly, so let's confirm your authority.` — 신속히 움직여야 하니 권한부터 확인할게요.  (모양 SS→SF)
  - 오답1 [안전] "신속히 움직여야 하니 권한부터 정리할게요." — '정리할게요' — 대리 권한 확인을 정리로 바꿈(빠뜨린 확인)
    - 새 값: **"응급 수술이라도 권한부터 확인할게요."**
  - 오답2 [안전] "신속히 움직여야 하니 연락처부터 확인할게요." — '연락처부터' — 확인 대상(대리 권한)을 연락처로 바꿈
    - 새 값: **"대리인 권한은 병원 절차에 따라 확인해요."**
  - decoy [안전] `confirm your phone` — 조립하면 '…so let's confirm your phone' — 오답2와 같은 확인 대상 바꾸기
    - 새 값: `park your car`
- **15.3** `Do you have paperwork that shows you're his proxy?` — 대리인이라는 걸 보여줄 서류가 있으세요?  (모양 SS→SP)
  - 오답1 [기타] "대리인이라는 걸 써줄 서류가 있으세요?" — '써줄 서류' — 뜻이 어색한 말(서류가 써 준다)
    - 새 값: **"대리인이라는 걸 보여줄 서류가 차에 있으세요?"**
  - 오답2 [안전] "대리인이라는 걸 보여줄 사진이 있으세요?" — '사진' — 권한 증빙을 사진으로 바꿈(사진에는 대리 권한이 없음 — 확인 출처 바꾸기)
    - 새 값: **"서류를 보면서 성함과 관계도 여쭐게요."**
  - 빈칸 [기타] paperwork / luggage / medicine / furniture (정답 paperwork) — luggage·medicine·furniture — 동떨어진 말
    - 새 값: answer `paperwork` · paperwork / insurance / ID / mail
  - decoy [정답둘] `that explains` — 조립하면 'Do you have paperwork that explains you're his proxy?' — ko(보여줄 서류)와 거의 같음
    - 새 값: `that cancels`
- **15.4** `Every minute counts, so I'll stay right here with you.` — 1분 1초가 중요하니 제가 바로 옆에 있을게요.  (모양 SS→SS)
  - 빈칸 [정답둘] minute / hour / week / month (정답 minute) — hour — 'Every hour counts'도 급한 상황에서 그대로 쓰는 말. week·month는 시간 단위 묶음 돌려쓰기
    - 새 값: answer `minute` · minute / vote / penny / point
  - decoy [정답둘] `with him` — 조립하면 'Every minute counts, so I'll stay right here with him' — ko(제가 바로 옆에 있을게요)에 그대로 맞음
    - 새 값: `by the phone`
- **order** [안전] 정답 순서가 권한 확인(2·3줄) 전에 '대신 동의하실 수 있어요'(1줄)를 단정 — 대리 권한을 확인하기 전에 동의 자격을 알리는 거꾸로 된 순서. 2↔3 교환도 자연스러움
  - 1줄 "As his proxy, you can consent on his behalf." → **"We need to move quickly, so let's confirm your authority."** (ko: 신속히 움직여야 하니 권한부터 확인할게요) note: 자격→확인 icon: handshake2→check
  - 2줄 "We need to move quickly, so let's confirm your authority." → **"For that, do you have paperwork that shows you're his proxy?"** (ko: 그걸 위해 대리인임을 보여줄 서류가 있으세요?) note: 확인→서류 icon: check→pencil
  - 3줄 "Do you have paperwork that shows you're his proxy?" → **"With that confirmed, you can consent on his behalf."** (ko: 그게 확인되면 대신 동의하실 수 있어요) note: 서류→자격 icon: pencil→handshake2
  - 4줄 "Once that's confirmed, I'll get the surgeon to explain the risks to you now." → **"Before you do, I'll get the surgeon to explain the risks to you now."** (ko: 동의하시기 전에 외과의가 지금 위험성을 설명하게 할게요)
  - why → 응급이라도 권한부터 확인하고, 그 서류를 받아, 권한이 확인된 뒤에야 대신 동의할 수 있다고 알리고, 동의 전에 외과의가 위험을 설명하게 해요.

### 16. 소아 유도 중 후두경련 위험
- **16.0** `I'll apply positive pressure and jaw thrust now.` — 양압 환기와 턱 밀어올리기를 지금 적용할게요.  (모양 PP→PF)
  - 오답1 [정답둘] "마스크를 대고 양압 환기와 턱 밀어올리기를 할게요." — '마스크를 대고' — 양압 환기는 마스크로 하므로 정답에 하나를 더한 말('지금'만 빠짐). 두 오답 모두 정답보다 김
    - 새 값: **"양압 환기를 하기 전에 마스크를 꽉 밀착할게요."**
  - 오답2 [정답둘] "산소를 연결하고 양압 환기와 턱 밀어올리기를 할게요." — '산소를 연결하고' — 100% 산소 연결은 후두경련 처치에 함께 하는 일이라 정답에 하나를 더한 말
    - 새 값: **"턱 밀어올리기는 혀를 들어 기도를 열어 줘요."**
  - decoy [안전] `for ten minutes` — 조립하면 '…jaw thrust for ten minutes' — '지금'이 빠지고 10분 동안만, 위기에서 다음 처치를 늦추는 시각 decoy
    - 새 값: `and a lullaby`
  - tag [기타] `환기 지시` — 'I'll apply…'는 지시가 아니라 내가 하겠다는 말
    - 새 값: `기도 처치`
- **16.2** `I'm calling for backup and the difficult airway cart.` — 지원 인력과 어려운 기도용 카트를 부르고 있어요.  (모양 SS→FF)
  - 오답1 [안전] "지원 인력과 어려운 기도용 카트를 부르려고 해요." — '부르려고 해요' — 지금 부르는 중을 '부르려 한다'로 늦춤(말투만 다른 오답이기도 함, TASK 5)
    - 새 값: **"후두경련이 길어지면 손이 더 필요해요."**
  - 오답2 [안전] "지원 인력과 어려운 기도용 카트를 부르고 있다고 들었어요." — '부르고 있다고 들었어요' — 전해 들은 말(TASK 5)이고 부르는 사람을 남으로 바꿈(TASK 2). 호출 문장은 대상·시점을 바꿀 수 없어 참인 이유 둘로
    - 새 값: **"마스크 환기는 둘이서 할 때 훨씬 더 잘 돼요."**
  - decoy [안전] `for a break` — 조립하면 'I'm calling for a break and the difficult airway cart' — 위기에서 쉬자는 말(곁을 비움)
    - 새 값: `for a recipe`
- **16.3** `His oxygen saturation is dropping fast — we need to act.` — 산소포화도가 빠르게 떨어지고 있어요 — 바로 대응해야 해요.  (모양 SS→SS)
  - decoy [안전] `to know` — 조립하면 '…dropping fast — we need to know' — 대응 대신 알아보기(처치 지연)
    - 새 값: `is wearing socks`
- **16.4** `Push the succinylcholine now and bag him hard.` — 지금 석시닐콜린을 투여하고 세게 백 환기 해주세요.  (모양 SS→PF)
  - 오답1 [안전] "지금 석시닐콜린을 투여하고 빠르게 백 환기 해주세요." — '빠르게 백 환기' — 환기 방법을 바꿈(과환기·위 팽창)
    - 새 값: **"석시닐콜린을 밀기 전에 정맥 라인을 열어 주세요."**
  - 오답2 [정답둘] "지금 석시닐콜린을 투여하고 깊게 백 환기 해주세요." — '깊게 백 환기' — '세게'와 같은 지시
    - 새 값: **"석시닐콜린은 성대 근육을 풀어 주는 근이완제예요."**
  - 빈칸 [기타] bag / tape / rub / hang (정답 bag) — hang — 'hang him'은 '목을 매다'로 읽혀 소아 장면에 부적절
    - 새 값: answer `bag` · bag / tape / rub / turn
  - decoy [기타] `and tell him` — 'now and' 청크와 겹쳐 어느 자리에도 맞지 않음('now and and tell him') — 모양으로 걸러짐
    - 새 값: `bag his shoes`
- **order** [안전] 3줄 'To buy time, I'll apply positive pressure and jaw thrust now' — 대화 상대(마취과 의사)가 마스크를 잡고 있는데 간호사가 양압 환기·턱 밀어올리기를 하겠다는 말(마취과 몫). 4줄은 '안 풀리면'으로 약 준비를 조건에 묶음(TASK 10). why가 줄 순서와 다르고 줄에 없는 '투여 지시'를 설명. 1↔2 교환도 자연스러움
  - 2줄 "I'm calling for backup and the difficult airway cart." → **"Because of that drop, I'm calling for backup and the difficult airway cart."** (ko: 그 하락 때문에 지원과 어려운 기도 카트를 부르고 있어요)
  - 3줄 "To buy time, I'll apply positive pressure and jaw thrust now." → **"While you hold the mask, succinylcholine is drawn up and ready."** (ko: 선생님이 마스크를 잡는 동안 석시닐콜린을 뽑아 준비해 뒀어요) note: 처치→준비 icon: siren→pill
  - 4줄 "If that doesn't break the spasm, succinylcholine is drawn up and ready." → **"Say the dose, and I'll hand it to you right away."** (ko: 용량을 말씀하시면 바로 건네 드릴게요) note: 준비→전달 icon: pill→handshake2
  - why → 포화도가 빠르게 떨어진다고 알리고, 그 때문에 지원과 기도 카트를 부르고, 선생님이 마스크를 잡는 동안 약이 준비됐다고 알린 뒤, 용량을 말하면 바로 건네겠다고 해요 — 투여 결정은 마취과 몫이에요.

### 17. 노쇠 환자 수술 위험 재논의
- **17.0** `His frailty markers put him at high risk today.` — 노쇠 지표를 보면 오늘 고위험군이에요.  (모양 SS→SF)
  - 오답1 [안전] "노쇠 지표를 보면 오늘 회복이 느릴 수 있어요." — '회복이 느릴 수 있어요' — 고위험 판단을 회복 지연으로 낮춤(경보 보고를 덜 급하게 — 잘못된 안심)
    - 새 값: **"검사 수치를 보면 오늘 고위험군이에요."**
  - 오답2 [안전] "노쇠 지표를 보면 오늘 낙상 위험도 있어요." — '낙상 위험도' — 수술 고위험 판단을 낙상 위험으로 바꿈(위험 축소). 두 오답 모두 정답보다 김
    - 새 값: **"노쇠는 나이보다 기능으로 판단해요."**
  - 빈칸 [기타] cost / rate / plan / risk (정답 risk) — plan — 'at high plan' 문법이 안 맞아 걸러짐
    - 새 값: answer `risk` · cost / rate / dose / risk
- **17.1** `Let's page the surgeon to reassess before induction.` — 마취유도 전에 외과의를 호출해서 재평가하죠.  (모양 SS→SP)
  - 오답1 [안전] "마취유도 전에 외과의를 호출해서 동의를 받죠." — '동의를 받죠' — 재평가를 동의 받기로 바꿈(재평가 없이 진행)
    - 새 값: **"입실 전에 외과의를 호출해서 재평가하죠."**
  - 오답2 [안전] "마취유도 전에 외과의를 호출해서 수술실을 정하죠." — '수술실을 정하죠' — 재평가를 수술실 정하기로 바꿈
    - 새 값: **"외과의를 호출하기 전에 노쇠 점수를 정리해 둘게요."**
  - 빈칸 [기타] rename / park / page / greet (정답 page) — rename·park — 동떨어진 말
    - 새 값: answer `page` · email / thank / page / fax
  - decoy [안전] `for rounds` — 조립하면 'Let's page the surgeon to reassess for rounds' — 유도 전 재평가를 회진으로 미룸
    - 새 값: `to rehearse`
- **17.4** `I'd rather delay than push him into a bad outcome.` — 안 좋은 결과로 몰아가느니 차라리 미루는 게 나아요.  (모양 SS→SF)
  - 오답2 [기타] "나쁜 소식으로 놀라게 하느니 차라리 미루는 게 나아요." — 두 군데를 바꾼 데다 바꾼 자리가 en에서 들리지 않음(③), 두 오답 모두 정답보다 김. 판단 문장이라 참인 사실로
    - 새 값: **"노쇠한 환자는 수술 뒤 합병증이 더 많아요."**
- **order** [기타] 4줄 'I'd like anesthesia to weigh in on that plan' — 대화 상대가 마취과 의사(Karen Willis)인데 그 앞에서 '마취과'를 3인칭으로 부름. 1↔2 교환도 자연스러움('His labs… are worse… / His frailty markers put him at high risk…')
  - 2줄 "His labs and function scores are worse than they look on paper." → **"That shows in his labs and function scores — worse than on paper."** (ko: 그건 검사 수치와 기능 점수에 보여요 — 서류보다 나빠요)
  - 4줄 "I'd like anesthesia to weigh in on that plan." → **"What's your view on that plan?"** (ko: 그 계획에 대한 선생님 의견은 어떠세요?)
  - why → 위험이 높다고 말하고, 그 근거가 서류보다 나쁜 수치라고 대고, 그러니 외과의를 불러 재평가하자고 한 뒤, 그 계획에 대한 선생님 의견을 물어요.

### 18. 소아 급성 탈수·저혈량
- **18.0** `I'll draw up a weight-based fluid bolus now.` — 체중 기반 수액 볼루스를 지금 뽑아둘게요.  (모양 PS→PF)
  - 오답2 [정답둘] "체중 기반 수액 볼루스를 지금 따뜻하게 뽑아둘게요." — '따뜻하게 뽑아둘게요' — 소아 수액을 데워 쓰는 것도 맞는 일이라 정답에 하나를 더한 말. 두 오답 모두 정답보다 김
    - 새 값: **"소아 볼루스 양은 체중으로 계산해요."**
- **18.1** `His heart rate and cap refill say he's dry.` — 심박수와 모세혈관 재충전을 보면 탈수 상태예요.  (모양 SS→FF)
  - 오답1 [안전] "심박수와 모세혈관 재충전을 보면 빈혈 상태예요." — '빈혈 상태' — 판단(탈수)을 빈혈로 바꿈(처치가 수액에서 수혈로)
    - 새 값: **"탈수가 심해지면 아이는 심박수부터 올라요."**
  - 오답2 [안전] "심박수와 모세혈관 재충전을 보면 열이 나요." — '열이 나요' — 판단을 발열로 바꿈. 판단 문장이라 참인 사실 둘로
    - 새 값: **"저혈량인 아이는 혈압이 늦게 떨어져요."**
  - 빈칸 [기타] full / calm / dry / happy (정답 dry) — calm·happy — 동떨어진 말
    - 새 값: answer `dry` · full / wet / dry / stable
- **18.2** `Let's hold induction until his volume improves.` — 혈량이 좋아질 때까지 마취유도를 미루죠.  (모양 SS→SF)
  - 오답1 [안전] "혈량이 좋아질 때까지 수술 동의를 미루죠." — '수술 동의를' — 미룰 것(유도)을 동의로 바꿈(저혈량인 채 유도)
    - 새 값: **"마취유도 시점은 선생님이 정하시죠."**
  - 오답2 [안전] "체온이 좋아질 때까지 마취유도를 미루죠." — '체온이' — 보류를 푸는 기준(혈량)을 체온으로 바꿈
    - 새 값: **"저혈량에 유도하면 혈압이 크게 떨어져요."**
  - 빈칸 [기타] volume / mood / diet / hobby (정답 volume) — mood·diet·hobby — 동떨어진 말
    - 새 값: answer `volume` · volume / pain / rash / appetite
  - decoy [기타] `until he is awake` — 'until his volume' 청크와 모양이 달라 어느 자리에도 맞지 않음('until he is awake improves')
    - 새 값: `until his hair`
- **18.3** `He's tachycardic, with a heart rate over one-eighty.` — 빈맥이고 심박수가 180이 넘어요.  (모양 SS→SS)
  - 오답1 [안전] "빈맥이고 심박수가 160이 넘어요." — '160' — 경보 보고의 수치를 낮춤(덜 급하게 — 잘못된 안심)
    - 새 값: **"빈맥이고 심박수가 200이 넘어요."**
  - 오답2 [안전] "빈맥이고 심박수가 130이 넘어요." — '130' — 같은 이유(130은 나이에 따라 정상 범위)
    - 새 값: **"빈맥이고 심박수가 220이 넘어요."**
  - why [기타] `tachycardic은 맥박이 빠른 상태를 가리키고, over one-eighty로 기준 수치를 바로 덧붙여 말해요.` — '기준 수치' — 180은 이 아이의 측정값이지 기준(역치)이 아님. 소아 빈맥 기준은 나이마다 다름
    - 새 값: `tachycardic은 맥박이 빠른 상태를 가리키고, over one-eighty로 지금 잰 값을 바로 덧붙여 판단의 근거를 줘요.`
- **18.4** `Once he's bolused, recheck his vitals right away.` — 볼루스 투여 후에는 바로 활력징후를 다시 확인하세요.  (모양 SS→NF)
  - 오답1 [안전] "볼루스 투여 중에는 바로 활력징후를 다시 확인하세요." — '투여 중에는' — 반응 재평가 시점을 투여 중으로 바꿈(투여 뒤 재평가가 빠짐)
    - 새 값: **"볼루스가 들어가면 다시 잰 활력징후를 알려 주세요."**
  - 오답2 [안전] "볼루스 투여 전에는 바로 활력징후를 다시 확인하세요." — '투여 전에는' — 재평가를 투여 전으로 바꿈
    - 새 값: **"볼루스 뒤에는 아이 반응을 보고 더 줄지 정해요."**
  - decoy [안전] `before the bolus` — 조립하면 'Before the bolus, recheck his vitals right away' — 재평가를 투여 전으로
    - 새 값: `Once he's bathed`
- **order** [기타] 1↔2 교환이 자연스러움(수치 → 판단이 오히려 자연스러움). 4줄 'recheck his vitals'는 대화 상대(마취과 의사)에게 간호사가 지시하는 말 — 간호사가 하겠다는 말로
  - 1줄 "His heart rate and cap refill say he's dry." → **"He's tachycardic, with a heart rate over one-eighty."** (ko: 빈맥이고 심박수가 180이 넘어요) note: 판단→보고 icon: magnify→monitor
  - 2줄 "He's tachycardic, with a heart rate over one-eighty." → **"That and his slow cap refill say he's dry."** (ko: 그것과 느린 모세혈관 재충전을 보면 탈수예요) note: 보고→판단 icon: monitor→magnify
  - 4줄 "Once he's bolused, recheck his vitals right away." → **"Once he's bolused, I'll recheck his vitals right away."** (ko: 볼루스가 들어가면 제가 바로 활력징후를 다시 잴게요) note: 지시→재확인
  - why → 빈맥 수치를 보고하고, 그것과 모세혈관 재충전으로 탈수라고 판단하고, 그래서 볼루스를 준비한 뒤, 들어가면 바로 활력징후를 다시 재겠다고 해요.

### 19. 노인 심혈관 불안정 도착
- **19.0** `His blood pressure and rhythm are unstable.` — 혈압과 심장 리듬이 불안정해요.  (모양 SS→FF)
  - 오답1 [안전] "혈압과 심박수가 불안정해요." — '심박수가' — 보고 항목(리듬)을 다른 지표로 바꿈(리듬 이상·심전도 필요가 전해지지 않음)
    - 새 값: **"노인은 증상이 늦게 보여요."**
  - 오답2 [안전] "혈압과 산소포화도가 불안정해요." — '산소포화도가' — 같은 이유. 경보 보고는 항목·수치를 바꾸면 다른 보고가 되어 참인 사실 둘로
    - 새 값: **"혈압이 떨어지면 장기 혈류가 줄어요."**
  - 빈칸 [기타] weight / height / rhythm / age (정답 rhythm) — age — 'age are unstable' 뜻이 안 되는 말
    - 새 값: answer `rhythm` · weight / height / rhythm / mood
  - decoy [안전] `and temperature` — 조립하면 'His blood pressure and temperature are unstable' — 오답과 같은 보고 항목 바꾸기
    - 새 값: `and handwriting`
- **19.1** `I'm getting a fresh set of vitals and an EKG.` — 새로 활력징후 한 세트와 심전도를 잴게요.  (모양 SS→NS)
  - 오답1 [안전] "새로 체온 한 세트와 심전도를 잴게요." — '체온 한 세트' — 다시 잴 것(활력징후 전부)을 체온으로 좁힘
    - 새 값: **"새로 잰 활력징후와 심전도를 바로 보여 줄게요."**
  - 빈칸 [기타] EKG / X-ray / scan / culture (정답 EKG) — scan·culture — 'an scan'·'an culture' 관사로 걸러짐
    - 새 값: answer `EKG` · EKG / X-ray / MRI / EEG
  - decoy [안전] `an old set` — 조립하면 'I'm getting an old set of vitals' — fresh의 반대(지난 값으로 보고)
    - 새 값: `a spare set`
- **19.2** `Paging anesthesia and the surgeon to the bedside.` — 마취과와 외과의를 침상으로 호출하고 있어요.  (모양 SS→FF)
  - 오답1 [안전] "마취과와 외과의를 침상으로 호출할 예정이에요." — '호출할 예정이에요' — 지금 호출을 예정으로 늦춤(말투만 다른 오답이기도 함)
    - 새 값: **"불안정한 환자는 의사가 침상에서 직접 봐야 해요."**
  - 오답2 [안전] "마취과와 외과의를 침상으로 안내하고 있어요." — '안내하고 있어요' — 호출을 안내로 바꿈(호출이 빠짐). 호출 문장은 대상·시점을 바꿀 수 없어 참인 사실 둘로
    - 새 값: **"호출할 때는 환자 위치를 함께 말해요."**
  - decoy [안전] `for a consult` — 조립하면 'Paging anesthesia and the surgeon for a consult' — 침상 호출을 협진 의뢰로 낮춤(지연)
    - 새 값: `with a smile`
- **19.3** `His rhythm looks irregular on the monitor right now.` — 지금 모니터에서 리듬이 불규칙해 보여요.  (모양 SS→SF)
  - 오답1 [안전] "지금 모니터에서 리듬이 매우 빨라 보여요." — '매우 빨라' — 보고할 소견(불규칙)을 다른 소견으로 바꿈
    - 새 값: **"지금 심전도 출력지에서 리듬이 불규칙해 보여요."**
  - 오답2 [안전] "지금 모니터에서 리듬이 약간 느려 보여요." — '약간 느려' — 소견을 바꾸고 덜 급하게(잘못된 안심)
    - 새 값: **"리듬이 불규칙하면 맥박도 손으로 짚어요."**
  - 빈칸 [정답둘] noisy / crooked / heavy / irregular (정답 irregular) — noisy — 'rhythm looks noisy on the monitor'(잡음 섞인 파형)도 모니터 보고에서 쓰는 말
    - 새 값: answer `irregular` · flat / crooked / heavy / irregular
- **19.4** `Let's get him on oxygen and a stretcher immediately.` — 즉시 산소를 달고 이동식 침대에 옮기죠.  (모양 SS→PF)
  - 오답1 [안전] "즉시 산소를 달고 이동식 침대를 가져오죠." — '가져오죠' — 위기에서 옮기기를 준비 동작(가져오기)으로 바꿈
    - 새 값: **"이동식 침대에 옮기기 전에 바퀴부터 잠그죠."**
  - 오답2 [안전] "즉시 산소를 달고 이동식 침대를 닦아두죠." — '닦아두죠' — 위기에서 옆 일. 두 오답 모두 정답보다 김
    - 새 값: **"불안정한 환자는 여럿이 함께 옮겨요."**
  - 빈칸 [기타] lunch / music / cuffs / oxygen (정답 oxygen) — lunch·music — 동떨어진 말
    - 새 값: answer `oxygen` · bedrest / hold / cuffs / oxygen
  - decoy [안전] `and a pillow` — 조립하면 'Let's get him on oxygen and a pillow immediately' — 위기에 이송 침대 대신 베개(옆 일)
    - 새 값: `and a sticker`
- **order** [안전] 동료가 '지금 부르라'고 한 위기인데 정답이 모니터 소견(2줄)을 호출(3줄)보다 앞에 둠(호출 지연). 1↔2·2↔3 교환이 자연스럽고 4줄 'for them'은 두 줄 앞을 가리킴
  - 2줄 "His rhythm looks irregular on the monitor right now." → **"Because of that, I'm paging anesthesia and the surgeon to the bedside."** (ko: 그래서 마취과와 외과의를 침상으로 호출하고 있어요) note: 소견→호출 icon: chartup→pager
  - 3줄 "Given that, I'm paging anesthesia and the surgeon to the bedside." → **"While they come, I'm getting a fresh set of vitals and an EKG."** (ko: 오시는 동안 새로 활력징후와 심전도를 잴게요) note: 호출→측정 icon: pager→chartup
  - 4줄 "I'm getting a fresh set of vitals and an EKG for them." → **"When they arrive, I'll show them the EKG and new vitals."** (ko: 도착하면 심전도와 새 활력징후를 보여 드릴게요) note: 측정→보고 icon: check→check
  - why → 불안정하다고 알리고, 그래서 바로 마취과와 외과의를 부르고, 오는 동안 새 활력징후와 심전도를 잰 뒤, 도착하면 그 결과를 보여 줘요.

### 20. 미숙아 체온 위기
- **20.0** `I'm raising the room and warmer temperature now.` — 지금 병실과 보온기 온도를 올리고 있어요.  (모양 SS→PF)
  - 오답1 [안전] "지금 병실과 보온기 온도를 올리자고 해요." — '올리자고 해요' — 지금 올리는 처치를 제안으로 늦춤(말투만 다른 오답이기도 함)
    - 새 값: **"온도를 올릴 보온기 전원부터 볼게요."**
  - 오답2 [안전] "지금 병실과 보온기 알람을 올리고 있어요." — '알람을' — 보온(온도)을 알람 설정으로 바꿈
    - 새 값: **"미숙아는 피부가 얇아 열을 빨리 잃어요."**
  - 빈칸 [안전] noting / raising / covering / signing (정답 raising) — noting — 넣어 읽으면 'I'm noting the room and warmer temperature now' — 위기에 올리는 대신 적기(처치 지연)
    - 새 값: answer `raising` · dimming / raising / covering / signing
- **20.1** `Let's wrap her and use warmed fluids and gases.` — 아이를 감싸고 데운 수액과 가스를 쓰죠.  (모양 SS→PF)
  - 오답1 [정답둘] "아이를 감싸고 데운 수액과 산소를 쓰죠." — '데운 수액과 산소' — 데운 가스에는 산소가 들어 있어 정답과 거의 같은 말
    - 새 값: **"아이를 감쌀 데운 담요를 바로 꺼내죠."**
  - 오답2 [안전] "아이를 안고 데운 수액과 가스를 쓰죠." — '안고' — 감싸기(열 손실 차단)를 안기로 바꿈
    - 새 값: **"감싸면 피부로 잃는 열이 줄어요."**
- **20.2** `I'll keep monitoring her temp every few minutes.` — 몇 분마다 체온을 계속 확인할게요.  (모양 SS→PF)
  - 오답1 [정답둘] "몇 분마다 체온을 계속 알려드릴게요." — '알려드릴게요' — 몇 분마다 알리려면 재야 하므로 정답에 알림을 더한 말
    - 새 값: **"체온을 계속 재려고 피부 센서를 붙일게요."**
  - 오답2 [정답둘] "몇 분마다 체온을 계속 적어둘게요." — '적어둘게요' — 몇 분마다 적으려면 재야 하므로 정답과 같은 말
    - 새 값: **"추우면 저혈당이 오기 쉬워요."**
  - 빈칸 [기타] temp / mood / hair / shoes (정답 temp) — mood·hair·shoes — 동떨어진 말
    - 새 값: answer `temp` · temp / weight / length / diaper
  - decoy [안전] `on the chart` — 조립하면 'I'll keep monitoring her temp on the chart' — 직접 재는 대신 차트로 보기(감시 지연)
    - 새 값: `her name tag`
- **20.3** `Her temp dropped almost a full degree in ten minutes.` — 체온이 10분 만에 거의 1도나 떨어졌어요.  (모양 SS→SS)
  - 오답2 [안전] "체온이 30분 만에 거의 1도나 떨어졌어요." — '30분 만에' — 하락 속도를 느리게 보고(덜 급하게 — 잘못된 안심)
    - 새 값: **"체온이 5분 만에 거의 1도나 떨어졌어요."**
- **20.4** `Grab the extra blankets and shut the isolette door.` — 여분의 담요를 가져오고 인큐베이터 문을 닫으세요.  (모양 SS→FF)
  - 오답1 [안전] "여분의 담요를 가져오고 인큐베이터 커튼을 닫으세요." — '커튼을' — 열 손실을 막는 문 닫기를 커튼으로 바꿈(문은 열린 채)
    - 새 값: **"인큐베이터 문이 열리면 따뜻한 공기가 빠져나가요."**
  - 오답2 [안전] "여분의 기저귀를 가져오고 인큐베이터 문을 닫으세요." — '기저귀를' — 위기에 담요 대신 기저귀(옆 일). 두 오답 모두 정답보다 김. 처치 지시라 바꿀 세부가 없어 참인 이유 둘로
    - 새 값: **"미숙아는 큰 머리로 열을 특히 많이 잃어요."**
  - decoy [안전] `and wipe` — 조립하면 'Grab the extra blankets and wipe the isolette door' — 문 닫기를 닦기로(문이 열린 채)
    - 새 값: `and paint`
- **order** [기타] 1↔2 교환이 자연스러움('I'm raising… / Her temp dropped…'). 2줄이 1줄의 하락을 받게. 2줄 ko '병실'은 수술실(OR 4)
  - 2줄 "I'm raising the room and warmer temperature now." → **"Because of that drop, I'm raising the room and warmer temperature now."** (ko: 그 하락 때문에 지금 수술실과 보온기 온도를 올려요)
  - why → 체온 하락을 알리고, 그 때문에 온도를 올린다고 말하고, 그 열을 지키려 감싸고 데운 수액을 쓰자고 한 뒤, 효과가 있는지 몇 분마다 체온을 확인하겠다고 해요.
