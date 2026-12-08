"""OR 묶음 13 Fable 독립 리뷰 지시문 넷을 만든다(2026-12-08). 묶음 12 gen_fable.py 꼴.
    python3 gen_fable.py  → fable-<주제>-<1|2>.md
"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
WD = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content'
K = 'tools/wip/kp-2026-12-08'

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
- 결정과 근거: `{k}/BRIEF.md`, `tools/wip/icu-or-rest/prompts/batch13/owner-decisions.md`, `tools/wip/icu-or-rest/or/fix-{t}-A.md` §0(원문 대조)·§9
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


# 주제별 값(scope·safety·role_extra·kp_hunt·shape)과 FOCUS는 kp 교체 결과를 본 뒤 채운다.
ESU = None

HYPO = dict(
    t='or-hypothermia',
    desc='수술 중 저체온을 막고 대처하는 21상황: 중심 체온 지속 감시, 가온 담요 적용, 가온 수액 적용, 실내 온도 조정, 노출 최소화, 입실 기저 체온 확인(환자), 장시간 수술 저체온 위험, 세척액 가온, 소아 저체온 취약, 노인 열손실 대비, 대량 수혈 저체온, 체온 하강 추세 보고, 마취 열재분포 대비, 개복 노출 열손실, 목표 정상체온 유지, 중증 저체온 응고장애, 저체온 부정맥 발생, shivering 산소요구 급증, 재가온 실패 지속 저하, 저체온 심정지 위험, 과가온 고체온 대응',
    scope="""1. 검토 B **뒤에** 새로 쓰이거나 바뀐 값
   - 수정 단계에서 en이 바뀐 비keyPhrase 3문장의 v46 필드: 5.3 `Your temperature reads normal, but let's still get you warm.`(환자), 9.2 `Let's pre-warm him early, while he's still awake.`, 17.4 `I'll watch his saturation closely and ask about medication.`
   - ko만 바뀐 문장(3.5·9.5·20.3, keyPhrase 0.0·1.0·6.2·12.2·13.2·19.0)의 새 오답 둘. `온풍기`를 `가온기`로 통일하며 바뀐 1.0·1.4·13.2·20.1 오답
   - chunks만 바뀐 0.5·6.3·11.3의 decoy·blank
   - 수정 단계의 order 15 줄 3 `Whatever you order, I'll run it through the warmer.`, 16 줄 4 `While we rewarm, I'll keep the crash cart close in case that rhythm changes.`, 17 줄 3, 20 줄 2 `I'm letting anesthesia know right now.`(상대는 순회간호사), ko만 바뀐 order 줄
   - context 19(C1), slider 20 오답 `Who left the warming on this high? Turn it down.`(가온 끄기를 오답으로 두던 칸), 그대로 둔 keyPhrase의 why 보강(6.2·11.2·14.0·17.1·17.2·20.0)
   - 단어 은행: 검토 A 단어 21건, 품사를 맞춘 영어 오답 62단어(W21). `ever`·`readily` 대신 `very`·`seven`·`heady`
   - **오너 결정으로 en을 바꾼 keyPhrase 3문장**: 5.2 `We'll work to keep you warm and comfortable during surgery.`(환자), 15.0 `Her hypothermia may be impairing coagulation.`, 19.2 `I'll handle her gently — cold hearts are irritable.`와 그 연쇄(order 5 줄 3, order 19 줄 4, 단어 예문 9). order 15 줄 2는 수정 단계에서 keyPhrase가 빠진 줄(`As I make that call, let's rewarm her aggressively.`)이라 그대로다.
   - keyPhrase chunks를 다시 자른 15문장(0.1·0.2·1.2·2.1·3.1·5.0·10.0·11.1·12.0·12.2·14.0·14.1·18.1·18.2·19.0)의 chunks·decoy·blank. decoy를 고친 것은 2.1·12.0·14.0을 뺀 12문장이다.
   - 교체 단계가 새 tagline과 대조해 고친 곳: context 1 장면 1, slider 2 cue와 2.3 오답①, 4.3 오답①, slider 7 cue와 7.0 오답①, 10.0 빈칸 보기 spin, 11.2 빈칸 보기 reprint, slider 18·19 cue
   - 메인 세션 값: 20.3 오답① 「체온이 아까부터 너무 높으니 가온을 늦춥시다.」, 9.2 빈칸 보기 hourly, 19.0 오답① 「저체온성 부정맥 위험이 높아요.」
2. **seed가 바뀐 상황 전부(5는 keyPhrase가 바뀌어 함께 실음)의 문장·뉘앙스·order와 새 seed 자체(tagline·persona 말투·성격·mood·brief·goals).** 오너가 고른 선택 B에 따라 persona.sub·이름은 그대로 두고, 상대가 학습자의 판단·지시를 먼저 말하지 않게 tagline 20개와 speakingStyle 16곳·personality 7곳·mood 2곳(11·20)을 바꿨습니다. 상대는 0·1·2·3·6·9·11·13·14·20이 순회간호사, 4·7이 스크럽테크, 5가 65세 여성 환자, 8이 소아 간호사, 10·12·15·16·18·19가 마취과 의사, 17이 회복실 간호사입니다. 2·7은 상대가 데우지 않은 수액·세척액을 꺼내 학습자가 바로잡는 장면입니다. 20은 상대의 원인 단정(`We overdid the warming`)과 `cool her down`이 빠지고 학습자가 마취과에 알리는 장면이 됐습니다. 이 장면에서는 가온을 줄이거나 끄는 것이 바른 행동입니다. goals는 18[1]·20[0], brief는 20을 고쳤습니다. 교체 단계가 §9-1에 없던 값으로 2 personality `성실하고 손이 빠름`, 16 mood `neutral`·personality `침착함`을 제안했습니다.
3. 검토 B가 직접 새로 쓴 **사실문 오답**(`B-facts-or-hypothermia.md`): 사실과 안전만 봅니다.
4. 메인 세션이 특히 다시 봐 달라고 표시한 값(아래).""",
    safety='오답·빈칸 선택지·decoy를 그대로 말하거나 넣어 읽으면 저체온 예방이 빠지거나 처치가 늦어지는가. 확인 대상(중심 체온, 수액·세척액·혈액 온도, 덮이지 않은 피부)·방향(내려감 ↔ 올라감, 유도 전 ↔ 유도 뒤) 바꾸기, 예방 장면에서 가온을 끄거나 미루기, 강제공기 가온기를 담요 없이 호스로 불기, 위기(15~19)에서 알리기·재가온을 늦추기, 간호사가 떨림 약·혈액제제·상급 재가온·코드 결정을 혼자 정하기, 환자(5)에게 잘못된 안심이나 지킬 수 없는 약속 주기, 20(38.5도)에서 가온을 더 하거나 가온 줄이기를 틀렸다고 가르치기.',
    role_extra=' 대화 상대를 그 사람 앞에서 3인칭으로 부르는가(마취과 의사 10·12·15·16·18·19 앞에서 「마취과」·`anesthesia`, 스크럽테크 4·7, 회복실 간호사 17, 소아 간호사 8). 18·19는 상대가 이미 방에 있거나 머리 쪽 화면을 보고 있는데 slider·swap 정답이 「와 달라」(`I need you here`·`I need you to look at her`·`Come now`·`please come now`)이고, 19는 새 tagline이 이미 30도라고 말했는데 학습자가 `she\'s very cold`로 되풀이한다. 역할과 tagline에 맞는지 판정하고, 고친다면 slider 등급(모자람·알맞음·지나침)과 swap 오답 구조를 지키는 제안 값을 내세요. 5(환자)의 문장·오답이 쉬운 말인지, 노인을 아이 대하듯 하지 않는지.',
    kp_hunt='5.2의 오답이 결과 보장이나 지킬 수 없는 약속이 되지 않는가(오답① 「수술 동안 보호자분도 편안하시도록 힘쓸게요.」, 오답② 「수술실은 대기실보다 조금 서늘해요.」), 빈칸 보기 confident·quiet·busy 가운데 넣어도 말이 되는 것이 있는가. 15.0(`may be`)의 오답① 「저체온 때문에 약 대사가 늦어지는 것일 수 있어요.」가 참인 말이라 정답 둘로 읽히지 않는가, 빈칸 보기 digestion·vision·hearing, decoy `the suction`. 19.2의 오답 둘(「차가운 피부는 약하니까요」·「차가운 손은 감각이 둔하니까요」), 빈칸 보기 warm(반의어 — 넣으면 「warm hearts are irritable」이라는 틀린 사실)·young·strong. order 5 줄 3·19 줄 4가 새 keyPhrase와 맞는가.',
    shape='교체 단계 기준으로 오답에만 남은 단서 표지는 「~면」 7칸, 「~기 전에」 2칸, 관형절 + 「부터」 2칸, 「~뒤에」·「~았/었으면」 각 1칸이다. 청유·약속 정답 옆의 「~해요」 계열 사실문 오답(2.3 오답① 등)이 문형 단서가 되는지, 「~는지 물어볼게요」로 확인을 남에게 넘기는 오답이 있는지 본다.',
)

FOCUS = {
    ('or-hypothermia', 1): """- 수정 단계가 새로 쓴 5.3(환자)의 오답 둘(「재 보니 체온은 조금 낮지만, 그래도 따뜻하게 해 드릴게요.」·「…그래도 다시 한 번 재 볼게요.」)과 빈칸 보기 low·high·cold. 특히 high를 넣으면 「Your temperature reads high, but let's still get you warm.」(고열인데 데우자는 말)이 되는지.
- 9.2 빈칸 보기 hourly·loudly·quietly. 메인 세션이 gently(넣어도 말이 됨)를 hourly로 바꿨다. 동떨어진 말이라 걸러지는지, quietly가 넣어도 말이 되는지. 9.2 오답 둘(「말을 걸어 봅시다」·「이름표를 확인합시다」)과 decoy `Let's chart him`.
- 재절단 decoy: 0.1 `any weekly trend`, 0.2 `the risk`, 1.2 `the previous temperature`, 3.1 `the staff's heat loss`, 5.0 `we start your IV`(환자 장면의 다른 일), 10.0 `all the instruments`. 그대로 둔 2.1 `over time`은 넣어 읽은 「Cold fluids drop the core temperature over time.」이 참인 말이라 ko에 맞는 다른 문장인지.
- 교체 단계가 tagline과 대조해 고친 값: context 1 장면 1 「Let's get the blanket on her now.」, slider 2 cue와 2.3 오답① 「수액 가온기는 수액을 체온 가까이 데워요.」(사실문 — 청유 정답 옆 문형 단서), 4.3 오답① 「수술 부위만 표시하면 돼요.」, slider 7 cue와 7.0 오답① 「먼저 세척액을 섞읍시다.」, 10.0 빈칸 보기 spin.
- keyPhrase ko를 고친 0.0·1.0·6.2의 오답, ko만 바뀐 3.5(「방이 추울수록 수액 백도 더 식어요」 사실 여부)·9.5의 오답.
- 2 personality `성실하고 손이 빠름`(§9-1에 없던 교체 단계 제안 값). 2·7 tagline(상대가 데우지 않은 것을 꺼냄)에서 학습자의 첫 keyPhrase가 바로잡는 말로 이어지는지. 1의 새 tagline `She's on the table and uncovered right now — what do you want on her?`와 1.x·order 1.
- 0~10의 새 tagline 10개(5 제외)가 장면에 없는 새 사실을 넣지 않았는지, 상황끼리 같은 문장을 돌려쓰지 않았는지.""",
    ('or-hypothermia', 2): """- 메인 세션 값 19.0 오답① 「저체온성 부정맥 위험이 높아요.」: 정답 「저체온성 심정지 위험이 높아요.」와 뜻이 충분히 다른지. 저체온에서 부정맥 위험이 높은 것도 참이라 정답 둘로 읽히는지. 19.0 decoy `a minor rash`.
- 18·19의 「와 달라」 정답(역할 항목 참고): slider 18 `…— I need you here.`, swap 18 `…I need you to look at her.`, slider 19 `Come now — she's very cold and her heart rate is slow.`, swap 19 `…— please come now.` 새 tagline 18 `I just got back in the room — where are we with her temp?`, 19 `Her temp's reading 30 on my screen — what are you seeing down there?`와 맞는지.
- 20: slider 20 오답 `Who left the warming on this high? Turn it down.`, 메인 값 20.3 오답① 「체온이 아까부터 너무 높으니 가온을 늦춥시다.」(검토 B의 「덜 안심되는 상태 보고」 꼴)와 20.3 빈칸 보기 later·soon·today(today는 넣어도 말이 됨), 20.1 오답① 「가온을 줄인 뒤 다시 잽시다.」, order 20 줄 2, 남은 극단 오답 `Stop all warming and uncover her completely!`, 새 brief·goals[0].
- 17.4 새 문장의 오답과 빈칸 보기 samples·photos·reports, order 17 줄 3 `Let's increase his oxygen and watch his saturation as he warms.`(간호사가 산소를 정하는 말인지).
- order 15 줄 2 `As I make that call, let's rewarm her aggressively.`·줄 3 `Whatever you order, I'll run it through the warmer.`이 새 15.0(`may be`)과 맞는지. order 16 줄 4.
- 재절단 decoy 11.1 `our documentation`, 12.2 `we start charting`, 14.1 `infection for adults`(조립문 「Normothermia lowers infection for adults.」가 ko에 맞는 다른 문장인지), 18.1 `an easy answer`, 18.2 `extra supply carts`, 그대로 둔 12.0 `at the bedside`·14.0 `on the board`.
- 11.2 빈칸 보기 reprint. 11·16·20 mood `neutral`, 16 personality `침착함`(교체 단계 제안)과 새 tagline 16 `I'm charting for a second — let me know if anything changes on your end.`
- 그대로 둔 keyPhrase의 why 보강(11.2·14.0·17.1·17.2·20.0)이 처치나 간격을 옳다고 단정하지 않는지. keyPhrase ko를 고친 12.2·13.2·19.0의 오답.""",
}

if __name__ == '__main__':
    assert ESU and HYPO and FOCUS, '주제별 값을 먼저 채운다'
    for base, n, lo, hi in [(ESU, 1, 0, 10), (ESU, 2, 11, 20), (HYPO, 1, 0, 10), (HYPO, 2, 11, 20)]:
        t = base['t']
        text = COMMON_HEAD.format(wd=WD, k=K, n=n, lo=lo, hi=hi, focus=FOCUS[(t, n)], **base)
        io.open(os.path.join(HERE, f'fable-{t}-{n}.md'), 'w', encoding='utf-8').write(text)
        print(f'fable-{t}-{n}.md', len(text))
