# or-sterile-field A 저작 노트 (검토 판단용)

문장 en·ko·chunks는 하나도 바꾸지 않았다(keyPhrase 포함). 아래는 의심되어 뉘앙스의 정답·why에서 옳다고 가르치지 않은 것들이다.

## keyPhrase 의심 (판정은 검토)
- 상황 11 문장 1 "Only the front from chest to waist stays sterile." — AORN은 가운 앞면을 가슴에서 멸균 필드(테이블) 높이까지, 소매는 팔꿈치 위부터 소매 끝(커프스 제외)까지로 설명한다. 허리까지라는 말은 정확하지 않을 수 있다. w-chest·w-waist 카드는 가운 범위를 말하지 않고 몸 부위만 설명하게 썼다. 상황 1 문장 1·3의 "above waist level"은 손을 두는 높이 기준이라 가운 멸균 범위와 별개로 보고 뉘앙스(상황 1 swap)에서 사용했다. 뉘앙스에서는 가운 범위를 가르치지 않고 "앞면 오염 → 재가운"만 다뤘다.
- 상황 14 문장 2 "Let's minimize traffic and cover it if there's a delay." 및 문장 4 "We'll cover the tray until we're ready again." — 열어 둔 필드를 덮어 두는 것은 AORN이 권하는 방식이 아닐 수 있다(필드는 쓰기 직전에 펼치고 지켜본다). 뉘앙스는 "오래 열릴수록 위험이 커진다"(문장 3)와 통행 최소화만 다뤘다.
- 상황 10 문장 1 "We need at least a foot of clearance from the drapes." — 거리 수치. 새 수치는 쓰지 않았고 w-foot·w-least·w-clearance 카드가 이 수치를 가르친다. 기관 정책 기준인지 확인 필요.
- 상황 2 문장 2 "Let me flip it in so my gloves stay clear." — 물품을 여는 순회간호사는 보통 멸균 장갑을 끼지 않는다. 화자가 스크럽이면 "my gloves stay clear"는 맞지만, 상황 2의 다른 문장(0·3·4)은 순회간호사가 말하는 것이라 화자가 섞여 있다. 문장 4 "Hold the wrapper steady while I drop the contents."도 누가 포장을 잡고 누가 떨어뜨리는지 역할이 불분명하다. 뉘앙스에서는 두 문장을 정답으로 쓰지 않았다.

## 그 밖에 보이는 문장 문제
- 상황 7 문장 0·3 "You just reached across…", "I saw your hand cross over the sterile side." — 손을 넘긴 사람이 멸균 가운을 입은 사람(자기 필드 위)이면 오염이 아니다. 비멸균자의 손일 때만 오염이다. 화자와 대상이 문장에 드러나지 않는다. 뉘앙스에서는 "멸균되지 않은 팔"로 한정했다.
- 상황 7 문장 2 "Let's re-check that section for contamination." — 의심되면 오염으로 본다는 원칙(문장 4)과 달리 "다시 확인"으로 읽혀 확인 뒤 계속 써도 된다는 뜻으로 번질 수 있다. 뉘앙스 정답으로 쓰지 않았다.
- 상황 15 문장 0·3 ko의 "붕괴" — break in the sterile field는 "멸균 상태가 깨짐·뚫림"에 가깝다. 상황 20 문장 0·3의 "break in sterility"도 같다.
- 상황 17 문장 0 ko "즉시멸균 증기로 소독할 수 있을까요" — sterilize를 "소독"으로 옮겼다(멸균이 맞다). 문장 3 "Flash sterilizing works, but it's not our first choice." / ko "순간멸균" — flash는 낡은 용어(지금은 IUSS)이고 상황 17 tagline에도 flash-sterilize가 남아 있다. w-flash 카드는 지웠다(changes 참고). 뉘앙스에는 flash를 "예전에 쓰던 말"로만 한 번 다뤘다.
- 상황 16 문장 4 "We'll pull a verified set before the next case." — 이번 케이스의 실패 트레이 대체가 아니라 다음 케이스 이야기로 읽혀 대체를 미루는 듯하다.
- 상황 3 문장 4 ko "교체품을 집어 오세요" — "Let's grab…"(함께 하자)를 명령으로 옮겼다. 상황 3 문장 4 en도 "if anything looks damaged"로 조건만 있어 단독으로는 약하다.
- 상황 18 문장 0 "The observer contaminated the field." — 참관자 본인 앞에서 3인칭으로 부르면 어색하다(팀에게 말할 때는 맞다). 뉘앙스 context에서 어색한 장면으로 썼다.
- 상황 19 문장 3 "give me one second", 문장 1 "a second" — 시간 약속 성격은 약하지만 필드 정리에 실제로 걸리는 시간은 다를 수 있다.
- 상황 5 문장 3 "Let's put on our gowns and gloves before we start." — 중심정맥관 삽입에서 가운·장갑은 시술자가 입고, 순회간호사는 입지 않는다. "our"의 범위가 모호하다.

- 상황 2 w-flip 카드는 누가 장갑을 끼는지 말하지 않게 중립으로 썼다.

## 결정 11 정리 요약 (changes-or-sterile-field.yaml)
- word-remove 18: 공통 쉬운 단어 10(now·patient·body·hand·head·know·go·see·come·good), 판단분 7(here·everything·everyone·something·thank·later·up), w-flash(낡은 용어). w-flash 삭제는 지시서의 정리 범주(쉬운 단어·헤드워드·ko·문장)에 없는 판단이라 검토가 확인해야 한다. 되살리려면 카드를 "예전 이름"으로 쓰고 문장 17.3의 태그를 되돌리면 된다.
- word 수정 15: ko 14(need·check·assume·section·zone·pack·grab·pick·note·document·quick·break·turn·cover), quick은 en도 quickly로(부사 문장), prolong은 예문을 문장 14.1로, break는 예문을 문장 20.0으로.
- sentence words 태그 28건: 위 삭제 단어 태그와 w-set(set aside·세트 명사 6곳)·w-over(over here 1곳).
- 합쳐 단어의 약 17%를 건드렸다("1할 안쪽이 보통"을 넘는다). 같은 ko가 겹치는 쌍(확인·구역·포장·집다·기록·빠르게)과 헤드워드·문장 불일치를 정리한 것이라 줄이려면 ko 수정 일부를 되돌려도 검사는 통과한다(ko 겹침은 듣고 뜻 고르기에서 정답이 둘이 되는 위험).
- 헤드워드가 문장과 아직 어긋나는 곳(손대지 않음): w-hold(잡다 vs "Hold the case"=보류), w-reach(명사 ko vs 문장 0 동사), w-back(13.1의 back은 "다시"), w-clear("깨끗하게 유지"와 "비켜 있는" 혼재).

## 기타
- git status의 `_edit.py` 변경은 이 저작이 아니라 같은 폴더의 다른 에이전트 작업이다.
