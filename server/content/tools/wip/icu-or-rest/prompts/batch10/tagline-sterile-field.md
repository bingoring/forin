# sterile-field tagline 질문 (2026-12-03, 묶음 10)

## 왜 묻나
- tagline은 대화 화면에서 상대 캐릭터의 첫 대사로 쓰인다. 생성된 sterile-field 시나리오는 `steps`가 비어 있어 `mobile/src/app/dialogue/[id].tsx:57-62`가 tagline을 그대로 상대의 첫 대사로 띄운다. 서버 롤플레이 프롬프트에도 `Scenario: <제목> — <tagline>`으로 들어간다(`server/internal/domain/conversation/engine.go:592`).
- 승인된 결정 3(검토 A §9 U2)은 sterile-field 상황 0·2·4·10·11·12의 `persona.sub`만 바꾼다. 그런데 이 여섯 상황의 tagline은 학습자 쪽의 말이라, persona만 바꾸면 새 상대가 하지 않을 말로 대화를 시작한다(예: 10의 견학자가 「평상복이라 필드에 너무 가깝다, 물러나 달라」고 말함, 11의 소독간호사가 학습자에게 「당신 가운 앞면이 오염됐다」고 말함). 검토 A는 persona와 keyPhrase만 대조했고 tagline의 목소리는 보지 않았다.
- scrub-gowning은 같은 문제를 결정 2 (나)에서 「tagline을 상대의 말로」 고쳤다. 여기서도 같은 기준을 쓰는 것을 권한다.

## 이번 결정 때문에 생기는 것 (정본 seed 적용 전에 정해야 함)

| 상황 | 새 persona | 지금 tagline(학습자 쪽 말) | 제안 tagline(새 상대의 말) |
|---|---|---|---|
| 0 멸균 필드 설정 | Rachel Kim · 순회간호사 | I'm about to open the sterile drapes — can you confirm the case cart is complete first? | The case cart's complete — are you ready to open the sterile drapes? |
| 2 무균 물품 개봉 | Diane Foster · 소독간호사 | I'll open these onto the field with an aseptic technique — peel the pack away from me, right? | I need a suture pack on the field — can you open one for me? |
| 4 멸균 테이블 정돈 | Thomas Reyes · 순회간호사 | Let me organize the back table so everything's within reach before we start. | The surgeon's on the way — how's the back table looking? |
| 10 비멸균자 필드 접근 | Brian Walsh · 견학자 | Could you step back, please? You're too close to the sterile field in street clothes. | Is that the sterile field? Mind if I get a closer look? |
| 11 멸균 가운 앞면 오염 | Sandra Ruiz · 소독간호사 | The front of your gown touched the non-sterile edge — you'll need to regown before you continue. | I'm gowned and gloved — ready to head back to the table. |
| 12 기기 이동 시 오염 | Derek Hansen · 소독간호사 | Let me guide the C-arm in — everyone keep the sterile cover clear so we don't break asepsis. | The field's ready for imaging — are you bringing the C-arm in now? |

- 제안 tagline은 학습자의 첫 keyPhrase(0.0 `I'm opening the sterile drapes now.`, 2.0 `I'll peel the pack open away from the field.`, 4.0 `I'll arrange the instruments in order of use.`, 10.0 `Please step back from the sterile field.`, 11.0 `The front of your gown is contaminated.`, 12.0 `Watch the sterile drape as the C-arm moves in.`)로 바로 답할 수 있는 말로 골랐다. brief·goals·keyPhrase·lesson 문장은 바꾸지 않는다.
- 선택지
  - **A(권고)**: 결정 2 (나)의 기준을 여섯 상황에 넓혀 위 tagline으로 바꾼다. DECISIONS 초안에 「역할을 바꾼 뒤에는 tagline이 새 persona가 학습자에게 할 수 있는 말이어야 한다」 한 문장을 더한다.
  - B: 승인된 대로 persona만 바꾸고 tagline 모순은 후속 과제로 남긴다.

## 이번 묶음 전부터 있던 것 (후속 과제 후보, 이번에 고치지 않음)
- sterile-field
  - 7: 상대와 학습자가 서로 「당신이 필드 위로 손을 뻗었다」고 말함
  - 9: 상대와 학습자가 둘 다 「개봉하다 오염됐을 수 있다」고 말함(누가 열었는지 겹침)
  - 18: 상대가 학습자에게 「나가 달라」고 말하는데, 학습자의 18.1도 참관자에게 같은 말
  - 20: 은폐를 압박하는 외과의 persona가 「보고해야 한다」로 대화를 시작함
  - 3·8·19: 같은 편이 학습자의 keyPhrase를 거의 그대로 먼저 말함(약함)
  - 17: persona(순회간호사)와 context 장면의 화자(순회간호사 → 스크럽)가 같은 쪽
- scrub-gowning: 검토 A가 ✓로 둔 8·9·10·13·14·18은 tagline이 학습자의 X.0과 같은 문자열이다(새 상대가 할 수 있는 말이라 모순은 아님). 14는 이번에 새 14.0과 같은 문자열로 바꾼다(사실 고침).
- 다른 OR 주제와 이미 합친 묶음 1~9도 같은 꼴(학습자 목소리의 tagline)이 있을 수 있다. 35주제 전체를 한 번 훑는 점검을 따로 권한다.
