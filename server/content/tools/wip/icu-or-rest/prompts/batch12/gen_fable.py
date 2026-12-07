"""OR 묶음 12 Fable 독립 리뷰 지시문 넷을 만든다(2026-12-07). 묶음 11 fable-*.md 꼴.
    python3 gen_fable.py  → fable-<주제>-<1|2>.md
"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
WD = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content'
K = 'tools/wip/kp-2026-12-07'

COMMON_HEAD = """## 역할
당신은 독립적이고 적대적인 콘텐츠 리뷰어입니다. 이 값들을 쓰지 않았습니다. 작성자가 과신했다고 가정하세요. **기본값은 의심(refute)**입니다. 결함이 아니라고 확신할 수 없으면 결함으로 보고합니다. 파일은 읽기만 하고 고치지 마세요. git 커밋도 하지 마세요.

## 프로젝트 컨텍스트
forin은 한국인 간호사가 미국 병원 직무 영어를 배우는 앱입니다. 수술실(OR) 주제 `{t}`({desc})의 학습 콘텐츠를 검토합니다. 학습자는 수술실·회복실 간호사이고, 상황마다 상대(persona)가 있습니다. tagline은 상대 캐릭터가 대화 화면에서 하는 첫 대사이고, 서버 롤플레이 프롬프트에도 들어갑니다. 문장마다 학습 카드 필드가 있습니다.
- `distractorsKo` 듣고 뜻 고르기의 한국어 오답 둘
- `blank` 빈칸 채우기의 정답과 선택지 넷
- `decoy` 청크 조립 풀에 섞이는 틀린 조각 하나
- `why` 그 말을 왜 그렇게 하는지
- `tag`·`icon`
- 상황마다 `nuance`(slider·context·swap)와 `order` 순서 배열 카드(4줄)

이 값 대부분은 독립 검토(검토 B)를 거쳤습니다. 이번에 검토할 것은 다음과 같습니다.
{scope}

**이번 리뷰어가 맡는 범위: 상황 {lo}~{hi}.** 이 범위 밖의 상황은 맥락 확인용으로만 읽고 보고하지 않습니다. 다른 리뷰어가 나머지 범위를 맡습니다.

## 검토 범위 (작업 디렉터리 `{wd}`)
- 검토 대상 목록: `{k}/REVIEW-input-{t}-{n}.md`(상황 {lo}~{hi} 나눔본). 상황마다 새 seed(바뀐 필드와 옛 값), 문장의 지금 값과 검토 B가 본 옛 값, decoy를 자리마다 넣어 읽은 문장이 있습니다.
- 사실문 오답 목록: `{k}/B-facts-{t}.md`(범위 안의 상황만 봅니다)
- 최종 파일(필요하면 전체 맥락 확인): `{k}/merge/{t}.yaml`
- 결정과 근거: `{k}/BRIEF.md`, `tools/wip/icu-or-rest/prompts/batch12/owner-decisions.md`, `tools/wip/icu-or-rest/or/fix-{t}-A.md` §0(원문 대조)·§9
- 검토 제외: 오너가 결정한 keyPhrase 문장의 en 자체와 오너가 승인한 seed 값의 방향. 다만 en·seed가 사실과 다르거나 위험하면 「오너 확인」으로 따로 적어도 됩니다. 단어 은행은 아래에 적은 항목만 봅니다.

## 메인 세션이 특히 다시 봐 달라고 표시한 값
{focus}

## 기준 (리뷰어의 취향이 아니라 이 기준으로 판정)
- `tools/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절 전부(파일럿에서 배운 것, 흔한 실수 포함)
- `tools/pipeline/TASK.md`의 "B — 덧붙여 지킬 것" 절과 그 아래 실패 목록 전부. 2026-11-24 "확인·위기 문장의 오답 모양: 안전 우선, 하나는 같은 모양 목표"를 포함합니다.
- `tools/pipeline/REVIEW.md`의 "v46 보강 검토" 절 1~6·8
- 미국 병원 관행(AORN·ASA·AHRQ·NPIAP 등). 사실 판정이 원문 확인 없이 기억에 기댄 것이면 그렇게 적으세요.

## 사냥 대상 (항목마다 상황.문장 번호 인용)
- [ ] 안전: {safety}
- [ ] 역할: seed가 바뀐 상황에서 문장·why·뉘앙스(cue·scene who·swap who)·order가 새 상대와 맞는가. 상대를 그 사람 앞에서 3인칭으로 부르거나, 역할을 거꾸로 말하는가. **새 tagline을 새 상대가 학습자에게 첫마디로 할 수 있는가, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어지는가, 학습자가 이어서 할 말을 먼저 하지 않는가.** persona의 personality·speakingStyle이 학습자를 묘사하지 않는가.{role_extra}
- [ ] 새 keyPhrase: {kp_hunt}
- [ ] 정답 둘: 오답이 정답과 같은 뜻인가(실제로 같은 행동·같은 경고를 말하면 정답 둘). 빈칸 선택지 가운데 장면에서 맞는 것이 또 있는가. decoy를 넣은 조립이 ko에 맞는 다른 문장이 되는가.
- [ ] distractorsKo ①~⑥: 틀 유지(한두 군데만 바꿈), 길이 1.25배·3자 이내, 바꾼 자리가 en에서 들림, 뜻이 분명히 다름, 뒤집기·부정 아님, 안전. 오답 둘 다 사실문이면 같은 모양으로 쓸 수 있었는지, 두 사실문이 서로 같은 말을 되풀이하지 않는지.
- [ ] decoy: 다시 자른 chunks의 어느 자리에 넣어도 모양이 맞는가, 장면과 동떨어진 말이나 같은 낱말 되풀이로 걸러지지 않는가, 넣어 읽은 문장이 위기 장면에서 처치를 대신하는 지시가 되지 않는가.
- [ ] 빈칸: 같은 품사, 같은 분야의 틀린 말, 관사·문법으로 걸러지지 않음, 새 chunks와 어긋나지 않음, 넣어 읽으면 위험한 지시가 되지 않음.
- [ ] why: 사실인가, ko를 되풀이하지 않는가, 새 문장·새 seed와 맞는가.
- [ ] order: 인접 교환(1↔2, 2↔3, 3↔4)이 모두 부자연스러워 순서가 하나로 정해지는가, 줄이 앞 줄을 가리키는 말로 묶였는가(And·Also·Then ✕), 조건·시간 묶음이 행동을 미루지 않는가.
- [ ] 사실문 오답(B-facts와 새로 쓴 사실문): 그 문장 자체가 사실인가(틀린 사실을 정답처럼 보이는 문장으로 가르치지 않는가), 위험한 행동을 권하지 않는가.
- [ ] 모양 단서: 오답 어미가 정답과 다른 계열(합쇼체·`~답니다·~랍니다`)이라 걸러지는가. {shape}

## 출력
`{k}/REVIEW-fable-{t}-{n}.md`에 저장하고, 최종 메시지에도 같은 내용을 적습니다. 사람용 인사말은 쓰지 않습니다. 한국어로 씁니다. **결과 파일은 찾은 것이 생길 때마다 이어 써서, 도중에 멈춰도 그때까지의 결과가 남게 하세요.**
- finding마다 `[SEVERITY]`(CRITICAL / HIGH / MEDIUM / LOW / NIT), `상황.문장`(또는 `order N`, `뉘앙스 N·j`, `tagline N`, `persona N`), 무엇이 왜 문제인지, 제안 값(구체적으로 — 고친 뒤에도 V20 길이 규칙과 오답 전용 어간 5회 상한을 지킬 수 있게)
- 확신하는 결함만 보고합니다. 찾아봤지만 잘 처리된 부류는 한 줄씩 남깁니다(무엇을 점검했는지 알 수 있게).
- seed가 바뀐 범위 안의 상황마다 따로 절을 두어 「tagline·persona 그대로 / 고침(제안 값)」과 「문장·뉘앙스·order 역할 맞음 / 고칠 곳」을 한 줄씩 판정합니다.
- 마지막에 "종합 판정" 한 줄.
"""

PI = dict(
    t='or-position-injury',
    desc='체위로 생기는 손상을 막고 대처하는 21상황: 척골신경 보호, 비골신경 압박 예방, 압력점 점검, 각막 눈 보호, 안면 압박 확인, 보호대 패딩, 상완신경총 견인 예방, 장시간 압박 조직 감시, 복와위 안면 부종, 천골·발꿈치 욕창 위험, 팔 외전 각도 제한, 체형별 압박 관리, 취약군 말초 보호, 말초 순환 감시, 체위 재조정, 술후 신경 손상 발견, 급성 시력 손상 의심, 구획증후군 조기 징후, 압박성 횡문근융해 의심, 장시간 수술 손상 재평가, 손상 발생 기록·보고',
    scope="""1. 검토 B **뒤에** 새로 쓰이거나 바뀐 값
   - 수정 단계에서 문장 en·ko가 바뀌어 새로 쓴 필드: 0.3 `I'll keep both palms turned up on the arm boards.`(사실 고침, 팔 받침대 장면), 7.4, keyPhrase ko를 고친 13.0·14.0과 그 오답 둘
   - 수정 단계에서 chunks만 바뀐 비keyPhrase 11문장(6.3·9.3·12.4·13.4·17.4·19.4·3.4·16.4·18.4·20.4·11.4)의 decoy·blank. 특히 17.4·19.4·20.4의 decoy는 새로 쓴 값이다.
   - order 3 줄 1(학습자가 눈 보호가 되어 있음을 확인하는 보고로 고침), order 17·18·20 줄 3 ko(번역투 고침)
   - **오너 결정으로 en을 바꾼 keyPhrase 4문장**: 0.0 `On arm boards, keep the forearms supinated to protect the ulnar nerve.`, 15.1 `I can't say yet what's causing the numbness.`, 18.2 `Let's notify the team and ask whether to send a CK.`, 19.1 `After a long case like this, we check every pressure point.`와 그 연쇄(단어 예문, swap 15 words에서 w-improve 뺌)
   - keyPhrase chunks를 다시 자른 12문장(0.2·2.1·3.2·4.0·4.2·11.0·12.0·17.1·18.0·19.2·13.2·17.2)의 chunks·decoy·blank. decoy를 고친 것은 0.2·2.1·3.2·4.0·17.2다.
2. **seed가 바뀐 19상황(0~14·17~20)의 문장·뉘앙스·order 전부와 새 seed 자체(persona·tagline·brief·goals).** 오너가 고른 선택 A에 따라 상대가 이렇게 바뀌었습니다. 0~14는 경험이 적어 묻는 **신규 순회간호사**(학습자가 볼 것을 짚어 주고 지시·확인해 주는 쪽), 17·18은 확신 없이 봐 달라고 하는 **신규 회복실간호사**(진단명을 먼저 말하지 않음), 19·20은 순서와 할 일을 묻는 **신규 회복실간호사**입니다. 3은 brief·goals를 「확인」으로 고쳤고, 18은 goals 둘째 줄을 「소견을 신속히 보고하고 검사 여부를 확인한다」로 고쳤습니다. 15는 keyPhrase가 바뀌어 전부 실었고, 15·16의 persona(환자)는 그대로입니다.
3. 검토 B가 직접 새로 쓴 **사실문 오답**(`B-facts-or-position-injury.md`): 사실과 안전만 봅니다.
4. 메인 세션이 특히 다시 봐 달라고 표시한 값(아래).""",
    safety='오답·빈칸 선택지·decoy를 그대로 말하거나 넣어 읽으면 손상 예방이 빠지거나 처치가 늦어지는가. 확인 대상(신경 부위·압력점·눈·귀·코·맥박·피부 온도)·호출 대상·시점 바꾸기, 방향 뒤집기(외전 90도 미만 ↔ 넘게, 뒤침 ↔ 엎침, 발꿈치 띄우기 ↔ 받치기), 재평가·눈 확인을 빼거나 미루기, 환자(15·16)에게 하는 잘못된 안심·원인 단정, 16~18의 보고·호출을 늦추기, 간호사가 검사를 혼자 정하기, 기록(19·20)에서 객관적 소견을 추측으로 바꾸거나 사건 보고를 빼기.',
    role_extra=' 상대를 경험 많은 동료로 전제하는 말(「말씀하신 대로」 같은)이나, 상대가 진단명을 먼저 말했다고 전제하는 말이 있는가. 14의 뉘앙스 청자(집도의)와 14.1의 `the surgeon`이 새 상대(신규 순회간호사)와 맞는가.',
    kp_hunt='0.0이 0.3(손바닥 위)과 정답 둘로 읽히지 않는가. 15.1의 오답이 원인·호전을 단정하지 않는가, 15.2로 이어지는가. 18.2의 오답이 보고를 늦추거나 간호사가 검사를 혼자 정하는 말이 되지 않는가, swap 18·order 18이 「소견 보고 → 알리고 검사 여부 묻기 → 지시 따르기」와 맞는가. 19.1에 수치(여덟 시간)가 남지 않았는가.',
    shape='이 주제는 「~려고」 「~기 전에」 같은 단계 표지가 오답에만 많이 있다(약 40칸). 오답에만 몰린 꼴이 정답을 고르는 단서가 되는지, 「~는지 물어볼게요」로 확인을 남에게 넘기는 오답이 있는지 본다.',
)

PO = dict(
    t='or-positioning',
    desc='수술 체위를 안전하게 잡는 21상황: 앙와위 정렬, 안전대 고정, 팔 받침대 각도, 발꿈치 압력 완화, 체위 변경 팀 조율, 유도 후 체위 확인, 복와위 준비, 쇄석위 다리 거치, 측와위 고정, 트렌델렌버그 안전, 비만 환자 체위 지지, 체위 변경 중 관·라인 보호, 압력점 패딩, 관절 과신전 방지, 장시간 수술 체위 재점검, 체위 변경 중 활력 급강하, 쇄석위 구획증후군 위험, 복와위 기도 이탈, 이동 중 낙상 위험, 급성 신경 압박 발견, 척추 손상 주의 이동',
    scope="""1. 검토 B **뒤에** 새로 쓰이거나 바뀐 값
   - 수정 단계에서 문장 en이 바뀌어 오답을 새로 쓴 13문장: 1.3·3.3·5.4·8.5·9.4·10.3·10.4·15.4·16.5·17.5·19.4·20.3·20.5(예: 9.4 `Let's make sure his arms are secured at his sides before we tilt.`, 15.4 `Let's tell the surgeon…`, 16.5 `Once you give the okay, we'll lower his legs together.`, 17.5 `…on your call.`, 20.3·20.5 `on the count`)
   - keyPhrase ko를 고친 8.0(KO1)·15.1(KO2)의 오답
   - 검토 B의 앞 단계 꼴 오답을 사실문으로 바꾼 칸(0.3·0.4·2.4·2.5·3.4·4.5·5.3·11.3·12.0·14.4 등)
   - 수정 단계에서 어깨 지지대를 뺀 slider 9·context 9·swap 9
   - **오너 결정으로 en을 바꾼 keyPhrase 6문장**: 2.1 `Palm up, with the arm in neutral alignment.`, 9.2 `Watch his shoulders — he shouldn't slide toward the head.`, 15.2 `Do you want me to grab some fluids?`, 16.2 `I'm concerned about compartment syndrome — can we lower the legs?`, 17.2 `Should we get ready to turn him supine if we lose the airway?`, 20.2 `Move only on the count.`와 그 연쇄(order 2 줄 2, order 9 줄 3, order 20 줄 3, 단어 예문, w-brace·w-anesthesia 삭제)
   - keyPhrase chunks를 다시 자른 14문장(0.0·1.0·4.2·6.1·9.1·12.0·13.0·13.2·14.0·14.2·18.1·18.2·6.2·17.0)의 chunks·decoy·blank. decoy를 고친 것은 4.2·6.1·9.1·13.0·13.2·14.2·18.2·14.0·18.1·6.2다.
   - order 10 줄 1 `Given his size, let's get extra hands before we position him.`(새 tagline이 말한 체구를 학습자가 되풀이하지 않게 교체 단계가 고침)
2. **tagline이 바뀐 21상황 전부의 문장·뉘앙스·order와 새 seed 자체(tagline·persona 말투·brief·goals).** 오너 결정에 따라 persona.sub·이름은 그대로 두고, 상대가 학습자의 판단·지시를 먼저 말하지 않게 tagline 21개와 speakingStyle 13곳·personality 3곳을 바꿨습니다. 상대는 0·2·4·5·8·9·10·14가 손을 보태는 동료 순회간호사, 1·3·7·12가 수술 테크, 11이 마취과 간호사, 6·13·15·17·19가 마취과 의사, 16이 수술에 몰두한 외과 의사, 18이 이송 담당, 20이 정형외과 의사입니다. 7·18은 상대가 틀린 쪽(한 다리씩 올리기, 그냥 옮기기)을 제안해 학습자가 바로잡는 장면이고, 5는 상대가 재확인 없이 진행하자는 장면입니다. goals는 2·9·16의 둘째 줄, brief는 3을 고쳤습니다.
3. 검토 B가 직접 새로 쓴 **사실문 오답**(`B-facts-or-positioning.md`): 사실과 안전만 봅니다.
4. 메인 세션이 특히 다시 봐 달라고 표시한 값(아래).""",
    safety='오답·빈칸 선택지·decoy를 그대로 말하거나 넣어 읽으면 체위 손상이 생기거나 처치가 늦어지는가. 어깨 지지대를 쓰게 하기, 방향 뒤집기(외전 90도 미만 ↔ 넘게, 손바닥 위 ↔ 아래, 발꿈치 띄우기 ↔ 받치기), 구령을 두 사람이 맡거나 구령 없이 움직이기, 위기(15~20)에서 호출·처치·중립 복귀를 늦추기, 호출·보고 대상이나 확인 대상 바꾸기, 간호사가 수액·다리 내리기·체위 전환을 정하기.',
    role_extra=' 대화 상대를 그 사람 앞에서 3인칭으로 부르는가(마취과 의사·마취과 간호사 앞에서 「마취과」·`anesthesia`, 외과 의사 16 앞에서 「집도의」·`the surgeon`). 새 tagline이 이미 말한 것을 학습자가 되풀이하는가.',
    kp_hunt='질문 꼴(15.2·16.2·17.2)의 오답이 질문을 통보로 바꾸거나 결정 대상을 다른 사람으로 바꾸지 않는가, 하나는 같은 모양(묻는 꼴)인가. 2.1이 2.0(90도)과, 9.2가 9.4(팔 고정)와, 17.2가 17.5와 정답 둘로 읽히지 않는가. 16.2가 16.5 `Once you give the okay…`로 이어지는가. order 15·16·17이 「학습자가 묻고 → 상대가 정하고 → 학습자가 따름」 흐름과 맞는가.',
    shape='이 주제는 「~았/었으면」 「~고 나면」 「~뒤에」 조건·때 절 표지가 오답에 많이 있다(약 20칸, 정답 2~3칸). 오답에만 몰린 꼴이 정답을 고르는 단서가 되는지, 「~할 X부터 모을·부를·챙길」 앞 단계 꼴이나 「~는지 물어볼게요」로 확인을 남에게 넘기는 오답이 다시 늘었는지 본다.',
)

FOCUS = {
    ('or-position-injury', 1): """- 새 keyPhrase 0.0 오답① 「팔 받침대 위에서는 팔이 편하도록 아래팔을 뒤침 자세로 두세요.」(목적만 바꾼 같은 모양)와 오답② 「척골신경은 팔꿈치 안쪽 뼈 뒤쪽 홈을 지나 새끼손가락까지 가요.」(사실문)의 사실 여부. 0.0 why가 「몸 옆에 붙인 팔은 중립」이라고 쓴 것이 ASA 권고와 맞는지. 0.0 빈칸 선택지 palpate·test·mark.
- 재절단 decoy 3.2 `against the ears`(넣어 읽으면 「Nothing should rest against the ears.」 — 확인 부위를 눈에서 귀로 바꾼 조립), 0.2 `against the drape clamp`, 2.1 `and back of the hands`, 4.0 `isn't covered up`.
- 수정 단계에서 새로 쓴 0.3·7.4의 오답·빈칸·decoy(검토 B를 거치지 않음). order 3 줄 1(「— I've checked them」)과 줄 3(덮기 전에 확인)이 겹쳐 읽혀 순서가 둘로 정해지는지.
- 상황 1 slider cue 「동료가 이미 패딩을 하고 있어서」와 새 persona(신규 순회간호사), 상황 3의 새 brief·goals(「확인」)와 3.0~3.5 문장이 학습자가 직접 눈을 보호하는 말로 남았는지.
- 단어 은행 distractorsEn 가운데 수정 단계가 품사를 맞추려고 바꾼 tape → type·tamp, bony → phony·bossy가 불쾌하거나 동떨어지지 않은지(merge 파일의 words에서 확인).
- 0~10의 새 tagline 11개가 장면에 없는 새 사실을 넣지 않았는지, 상황끼리 같은 문장을 돌려쓰지 않았는지.""",
    ('or-position-injury', 2): """- 새 keyPhrase 15.1 오답① 「아직은 저림이 얼마나 갈지 말씀드릴 수 없어요.」: 원인 대신 기간을 바꾼 같은 모양인데, 환자에게 하는 말로서 정답과 뜻이 겹치지 않는지. 15.1 빈칸 선택지 bruising·nausea·itching이 장면에서 하나로 정해지는지.
- 새 keyPhrase 18.2 오답① 「팀에 알리고 CK 검사를 미룰지 물어볼게요.」: 묻는 내용을 바꾼 같은 모양이다. 검사를 미루자고 묻는 말이 안전한지. 18.2 빈칸 선택지 thank·teach·greet가 같은 분야의 틀린 말인지(동떨어져 걸러지는지). 18.2 decoy `to send a culture`.
- 새 keyPhrase 19.1은 오답 둘이 모두 사실문이다(「이렇게 긴 수술 뒤에는 눌린 자리가 붉게 남기 쉬워요.」·「수술이 길면 압력점이 눌린 시간도 길어요.」). 메인 세션은 같은 모양이 확인 범위 좁히기·대상 바꾸기·반의어 뒤집기뿐이라 받았다. 안전한 같은 모양 오답이 있었는지, 둘째 사실문이 하나 마나 한 말인지.
- 재절단 decoy 17.2 `to escalate the dressing`(넣어 읽으면 「We need to escalate the dressing immediately.」 — 어색한 말이라 걸러지는지), 11.0 `soft tissues`, 12.0 `She's anemic`, 17.1 `to the dressing`, 18.0 `blood-red`, 19.2 `Document vitals`, 13.2 `tape position`.
- 수정 단계의 14.0 ko(KO2)와 오답, 수정 단계 chunks의 17.4·19.4·20.4 decoy(검토 B를 거치지 않음), order 17·18·20 줄 3 ko.
- 17·18의 새 persona personality `경험이 적어 확신이 없음`(mood anxious 그대로)과 새 tagline이 진단명을 먼저 말하지 않는지, 학습자 문장이 상대가 진단을 말했다고 전제하지 않는지. 20의 새 tagline 「I found an injury on him after the case — what do we do now?」가 원인을 단정하지 않는지와 20.x 문장·swap 20 오답(`the circulator`)이 새 상대와 맞는지.
- 상황 14의 새 tagline 「This case is going really long — is there anything we can do for him?」와 14.1 `I'll clear it with the surgeon first.`, 뉘앙스 청자(집도의).""",
    ('or-positioning', 1): """- 새 keyPhrase 2.1 오답① 「손바닥은 위로, 팔은 끈으로 고정하세요.」·오답② 「손바닥 방향은 자세마다 달라져요.」(사실문), decoy `at his side`(넣어 읽으면 「Palm up, with the arm at his side.」).
- 새 keyPhrase 9.2 오답① 「어깨를 살피세요 — 몸이 옆으로 미끄러지면 안 돼요.」: 메인 세션 값이다. 교체 담당의 「…머리 쪽으로 미끄러질 수 있어요」가 정답과 실제 뜻이 같아 바꿨다(발 쪽은 방향 뒤집기, 무릎은 확인 대상 바꾸기라 피함). 옆 방향이 이 장면에서 틀린 말이면서 안전한지. 오답② 「트렌델렌버그에서는 머리가 발보다 낮아요.」, decoy `on the pad`(넣어 읽은 「…he shouldn't slide on the pad.」가 장면에서 참인 말), 빈칸 정답을 shoulders로 바꾼 것(선택지 heels·toes·ankles).
- 재절단 decoy 6.2 `the knees and feet`(복와위에서 맞는 지시가 됨), 4.2 `we scrub`, 6.1 `we flip him supine`, 9.1 `we tilt the lights down`, 1.0 `The warm blanket`, 0.0 `his pelvis`.
- order 10 줄 1 `Given his size, …`(ko 「체구를 생각해서 자세 잡기 전에 인력부터 더 확보할게요」)와 10.3 `He's a larger patient — …`이 같은 내용을 되풀이하는지. order 2 줄 2·order 9 줄 3(K 연쇄).
- 상황 5의 personality `효율을 중시함`(검토 A §9-1에 없던 교체 단계의 제안 값)과 새 tagline·swap 5. 상황 2 slider cue(팔 받침대가 기준 안인지 확인해 달라고 청함)와 새 tagline(상대가 먼저 어떠냐고 물음)의 순서. 상황 4 personality `협조적`과 4.0 `on my count`(학습자가 구령을 맡음).
- 수정 단계의 오답: 1.3·3.3·5.4·8.5·9.4·10.3·10.4, 8.0(KO1) 오답①, 2.5 오답②(80도 — 정답 둘로 읽히는지), 사실문으로 바꾼 0.3·0.4·2.4·2.5·3.4·4.5·5.3, 9.4 오답① 「양팔이 몸 옆에 고정됐으면 바로 테이블을 기울여요.」(메인 세션 값). 빈칸 3.3 `sew`, 5.4 `shiver`.""",
    ('or-positioning', 2): """- 새 keyPhrase 15.2(마취과 의사에게 「제가 수액을 가져올까요?」) 오답① 「제가 담요를 가져올까요?」·오답② 「수액은 혈압을 올리는 데 써요.」, decoy `some gauze`. 15.2에서 `anesthesia`가 빠진 뒤 15.x 문장·order 15에 상대를 3인칭으로 부르는 곳이 없는지.
- 새 keyPhrase 16.2 오답① 「구획증후군이 걱정돼요 — 다리를 언제 낮출까요?」(허락 대신 시점을 묻는 같은 모양 — 다리를 낮추는 것을 전제하거나 미루는 말로 읽히는지), 빈칸 정답을 lower에서 concerned로 바꾼 것(선택지 relieved·pleased·excited — 16.5와 연습이 겹치지 않게 했다는 이유).
- 새 keyPhrase 17.2 오답① 「기도를 잃으면 앙와위로 돌릴 준비는 누가 할까요?」: 사람 정하기 꼴이 위기에서 준비를 늦추는 말인지, 모양 단서가 되는지. 빈칸 정답을 airway에서 lose로 바꾼 것(선택지 clear·suction·open — 넣어 읽은 「if we clear the airway」 「if we open the airway」가 말이 되는지), decoy `the monitor`.
- 새 keyPhrase 20.2 오답① 「구령에 맞춰서 천천히 움직이세요.」(「만」 대신 「천천히」 — 정답과 실제로 다른 지시인지), 오답② 「구령은 짧고 크게 붙여요.」, 빈칸 선택지 Stop·Talk·Wait.
- 재절단 decoy 14.0 `It's only been a short while`, 18.1 `the lights on`, 12.0 `every pillow`, 13.0 `in a natural, fixed angle`, 13.2 `so it doesn't beep`, 14.2 `the supply check`, 18.2 `we scrub in`, 17.0 `and his lines`.
- 수정 단계의 오답: 15.4(오답① 「혈압이 떨어진다고 알린 다음에 시각을 적을게요.」는 검토 B 값으로 되돌림), 16.5·17.5(오답 둘 다 사실문이 새로 됨), 19.4·20.3·20.5, 15.1(KO2) 오답, 11.3·12.0·14.4(사실문으로 바꿈), 12.0 오답①(두 겹 — 정답 둘로 읽히는지).
- 16의 새 persona(personality `수술에 몰두함`, speakingStyle `수술에 집중한다`)와 새 tagline 「We've still got a couple of hours to go on this one.」에 학습자가 우려를 말하고 묻는 흐름. 18의 새 tagline 「I've got the foot end — ready to slide him over?」와 18.0, order 18 줄 4 `my count`. 20의 새 tagline 「I need him on his side so I can check his back.」와 20.0·20.3.""",
}

for base, n, lo, hi in [(PI, 1, 0, 10), (PI, 2, 11, 20), (PO, 1, 0, 10), (PO, 2, 11, 20)]:
    t = base['t']
    text = COMMON_HEAD.format(wd=WD, k=K, n=n, lo=lo, hi=hi, focus=FOCUS[(t, n)], **base)
    io.open(os.path.join(HERE, f'fable-{t}-{n}.md'), 'w', encoding='utf-8').write(text)
    print(f'fable-{t}-{n}.md', len(text))
