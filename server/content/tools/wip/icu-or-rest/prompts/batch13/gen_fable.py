# -*- coding: utf-8 -*-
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

ESU = dict(
    t='or-esu-grounding',
    desc='전기소작기(ESU)와 접지 패드로 생기는 위해를 막고 대처하는 21상황: 접지 패드 부착, 소작기 출력 설정, 패드 피부 밀착 확인, 소작기 작동 점검, 활성 전극 보관, 연기 배출 확인, 접지 패드 부위 선택, 금속 이식물 우회, 소작 연기 흡입 저감, 소아 접지 패드 크기, 습기·소독액 화상 예방, 단극·양극 선택, 오류 알람 대응, 부착면 피부 준비, 이동 후 접촉 재확인, 접지 부위 화상 발견, 심박동기 소작 간섭, 소작기 오작동 화재 위험, 접지 실패 응급 대응, ICD 방전 위험, 전기 손상 광범위 발견',
    scope="""1. 검토 B **뒤에** 새로 쓰이거나 바뀐 값
   - 수정 단계에서 en이 바뀐 비keyPhrase 10문장의 v46 필드: 1.3 `Let's confirm your cut and coag settings before we start.`(상대가 집도의), 1.4 `The lowest setting that still works is the safest.`, 5.4 `The nozzle should sit right where the smoke rises.`, 11.3 `For this delicate tissue, the surgeon wants bipolar set up instead of monopolar.`, 11.5 `Let's ask the surgeon to choose the mode that fits this tissue.`, 15.4 `Let's document this and ask the surgeon about wound care.`, 16.4 `Let's alert the surgeon now, before we start.`(상대가 마취과 의사), 17.5 `Keep saline within reach; I'll keep the extinguisher close.`, 19.3 `She has an ICD — should we disable therapy before we use cautery?`, 19.5 `I'll keep the magnet ready in case you need it.`
   - ko만 바뀐 문장(0.3·13.3, keyPhrase 4.0·13.2·14.2·17.0·18.1·20.2)의 새 오답 둘. holster를 `홀스터`로 통일하며 바뀐 4.x 오답
   - chunks만 바뀐 3.4·4.3·7.3·13.4·13.5·20.4의 decoy·blank
   - 검토 B의 관형절 오답 20칸을 사실문이나 앞 단계 꼴로 바꾼 값(2.3·4.0·4.5·5.0·5.4·6.2·7.0·7.2·8.5·9.2·10.1·10.2·13.5·14.4·14.5 등). 이 때문에 때 절 오답 칸이 4에서 12로 늘었다(정답 11).
   - 분야 밖 빈칸 보기를 다시 고른 16문장(6.1·9.2·9.4·9.5·10.4·11.0·13.1·14.4·15.0·15.1·15.2·16.0·18.1·18.2·18.4·19.0)
   - 상황 1의 3인칭 정리(1.1 오답②, 1.2 decoy), slider 1 words, slider 6 정답 칸, order 16·19(검토 A §10)
   - **오너 결정으로 en을 바꾼 keyPhrase 6문장**: 8.1 `I'll bump up the suction so we capture the plume.`, 9.0 `An adult pad that doesn't fit a child can concentrate the current.`, 16.1 `Can we switch to bipolar or use short bursts?`, 17.1 `I'll ask anesthesia to turn down the oxygen — remove the fuel source.`, 17.2 `Have saline ready — I'll grab the fire extinguisher.`, 19.1 `Should we suspend ICD therapy with a magnet or programming?`와 그 연쇄(order 8 줄 4, 16 줄 4, 17 줄 2·3, 19 줄 2와 why, 단어 예문 14, 새로 태그한 w-fit·w-anesthesia·w-grab·w-therapy)
   - keyPhrase chunks를 다시 자른 13문장(0.0·1.1·3.2·5.2·7.0·7.1·8.0·9.2·12.1·14.2·15.2·19.0·19.2)의 chunks·decoy·blank. decoy를 고친 것은 0.0·1.1·5.2·7.1·8.0·12.1·15.2·19.0이다.
   - 교체 단계가 새 tagline과 대조해 고친 곳: 9.5 빈칸 보기 store, order 12 줄 1, order 14 줄 1, 15.3 en과 v46 필드 전부(`There's a burn at the pad site, let's stop right now.` — 상대가 이미 뗀 패드를 `under the grounding pad`로 말하던 것)와 order 15 줄 1
   - 메인 세션 값: 1.3 오답② 「시작 전에 선생님 절개·응고 설정을 같이 바꾸시죠.」, 13.2 빈칸 보기 gloves, 20.2 빈칸 보기 reprint, 17.2 오답① 「식염수를 준비해 두세요 — 소화기는 안전핀을 뽑고 써요.」
2. **seed가 바뀐 21상황 전부의 문장·뉘앙스·order와 새 seed 자체(persona·tagline·brief·goals).** 오너 결정에 따라 상황 1은 상대를 집도의로 바꾸고(sub `집도의`, personality `바쁨`, speakingStyle `값을 짧게 말한다`), 나머지 20상황은 sub·이름을 그대로 둔 채 상대가 학습자의 판단·지시를 먼저 말하지 않게 tagline 21개와 speakingStyle 17곳·personality 2곳(4·8)을 바꿨습니다. 상대는 0이 신규 순회간호사, 1이 집도의, 2·5·7·10·13·14·18이 순회간호사, 3·12가 학습자가 부른 생체의공 담당자, 4·8·11·17이 스크럽테크, 6·15·20이 선임 순회간호사, 9가 소아 순회간호사, 16·19가 마취과 의사입니다. 4·6·18은 상대가 틀린 쪽(전극봉을 수술포 위에 두기, 엉덩뼈 위에 패드 붙이기, 출력 올리기)을 제안해 학습자가 바로잡는 장면입니다. brief는 11, goals는 11[0]·15[1]·17[1]을 고쳤습니다. 교체 단계가 §9-1에 없던 값으로 personality 5 `진행에 집중함`, 7 `협조적`, 11 `평소 방식대로 함`, 14 `진행을 서두름`을 제안했습니다. 뉘앙스 1의 청자 `순회간호사`는 오너 결정대로 그대로입니다.
3. 검토 B가 직접 새로 쓴 **사실문 오답**(`B-facts-or-esu-grounding.md`)과 교체 단계가 새로 쓴 사실문 오답(8.1②, 9.0 둘, 16.1②, 17.1 둘, 17.2②, 19.1②): 사실과 안전만 봅니다.
4. 메인 세션이 특히 다시 봐 달라고 표시한 값(아래).""",
    safety='오답·빈칸 선택지·decoy를 그대로 말하거나 넣어 읽으면 화상·화재·장치 간섭이 생기거나 처치가 늦어지는가. 패드를 뼈·흉터·털·이식물 위나 먼 곳으로 옮기기, 피부를 젖은 채 두기, 들뜬 패드를 눌러 붙이기, 경보를 끄거나 원인을 찾기 전에 다시 작동하기, 효과가 약하다고 출력 올리기, 발화 위험(17)에서 소작을 계속하기, 위기(15~20)에서 멈추기·알리기·도움 요청을 늦추거나 준비·확인·기록으로 바꾸기, 간호사가 자석·재프로그래밍·산소·양극 전환을 혼자 정하기, 스크럽테크에게 멸균 필드 밖 일(본체·소화기)을 맡기기, 성인 패드를 소아에게 써도 된다고 읽히기.',
    role_extra=' 대화 상대를 그 사람 앞에서 3인칭으로 부르는가(상황 1의 집도의 앞에서 「집도의」·`the surgeon`, 마취과 의사 16·19 앞에서 「마취과」·`anesthesia`, 생체의공 담당자 3·12, 스크럽테크 4·8·11·17). 위기에서 직함으로 부르는 호격(`Anesthesia,`·`Doctor,`)은 괜찮다. 3·12는 학습자가 부른 생체의공 담당자가 와서 묻는 장면이고, 15·20은 상대가 이미 패드를 뗀 장면이다(15.0 `…was seated`·15.1 `Stop cautery`와 시점이 맞는가).',
    kp_hunt='질문 꼴(16.1·19.1)의 오답이 질문을 통보로 바꾸거나 결정 대상을 다른 사람으로 바꾸지 않는가, 하나는 같은 모양(묻는 꼴)인가(16.1① 「…출력을 낮춰 쓸 수 있을까요?」, 19.1① 「…정지는 누가 할까요?」 — 위기에서 사람 정하기가 정지를 늦추는 말인지). 8.1이 8.0(흡인구 위치)과, 9.0이 9.1(체중·나이 기준)과 정답 둘로 읽히지 않는가. 17.1은 오답 둘이 모두 사실문(「산소는 스스로 타지 않고…」·「인화물에는 수술포와 알코올 소독제도…」)인데 교체 담당은 안전한 같은 모양이 없다고 했다. 정말 없는지. 17.2와 17.5가 같은 연습을 되풀이하는가. 새 6문장의 빈칸 보기(8.1 volume·light·heat, 9.0 delay·eliminate·record, 16.1 manual·backup·battery, 17.1 music·light·radio, 17.2 poster·inspector·drill, 19.1 battery·pager·cable)와 decoy(8.1 `so we measure`, 9.0 `a cart`, 16.1 `to standby`, 17.1 `the fuel gauge`, 17.2 `the step stool`, 19.1 `or a battery`).',
    shape='교체 단계 기준 오답 칸 수는 조건·때 절 12(정답 11), 다음 단계 4, 관형절 + 「부터」 1, 「~기 전에」 18(정답 15), 「~도록」 7(정답 6)이다. 오답에만 몰린 꼴이 정답을 고르는 단서가 되는지, 이 주제에 섞인 해요체·합쇼체가 문장마다 정답 어미와 맞는지, 「~는지 물어볼게요」로 확인을 남에게 넘기는 오답이 있는지 본다.',
)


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
    ('or-esu-grounding', 1): """- 상황 1(상대가 집도의, 새 tagline `I'm ready to start — is the cautery set up?`): 1.3 오답 둘 가운데 메인 세션 값 ② 「시작 전에 선생님 절개·응고 설정을 같이 바꾸시죠.」(바꾼 자리가 en에서 들리는지, 집도의에게 설정을 바꾸자는 말이 안전한지), 1.4 오답 둘(「…연기가 가장 적습니다」·「…열이 가장 적게 납니다」 — 참인 말이라 정답 둘로 읽히는지), 1.1 오답②·1.2 decoy, 재절단 1.1 decoy `show it back`, order 1(1.2·1.4가 복창 뒤인지). 뉘앙스 1의 청자 `순회간호사`는 오너 결정이라 그대로다. 새 상대와 어긋나 보이면 적기만 하세요.
- 새 K1 8.1과 order 8 줄 4 `With the nozzle there, I'll bump up the suction to capture the rest.`, 8.1 오답① 「연기를 잡도록 필터를 새로 끼울게요.」, 빈칸 보기 volume·light·heat.
- 새 K2 9.0의 why(확인하지 못한 기전을 단정하지 않고 제조사 체중 범위 쪽인지), 오답① 「…피부에서 쉽게 떨어질 수 있습니다.」(참인 말이라 정답 둘인지). 9.2 빈칸 보기 thin·warm·early(warm을 넣어도 말이 되는지)와 오답② 「작은 부위일수록 크기가 작아야 해요.」(하나 마나 한 말인지), 9.5 빈칸 보기 store.
- 4·6은 상대가 틀린 쪽을 제안하는 tagline이다. 4.0·6.0과 order 첫 줄이 바로잡는 말로 이어지는지. 4.0 오답② 「홀스터는 시작 전에 드레이프에 고정해 둬요.」(정답 둘 의심), 4.x 오답의 `홀스터` 표기.
- 검토 B의 관형절 오답을 바꾼 사실문의 사실 여부: 5.0 「연기 배출기에는 필터가 달렸어요.」, 6.2 「접지 패드는 한 번 쓰고 버립니다.」, 7.0 「이식물은 수술 부위 근처에 있을 수 있습니다.」, 7.2 「돌아오는 전류는 패드를 통해 기계로 들어갑니다.」, 8.5 「수술 연기에는 눈에 보이지 않는 입자도 들어 있습니다.」, 10.1 「드레이프 아래의 소독제는 잘 마르지 않습니다.」. 앞 단계 꼴로 바꾼 2.3·4.0·4.5·9.2·10.2가 새 모양 단서가 되는지.
- 5.4 새 문장(`should sit`)의 오답. 3은 학습자가 부른 생체의공 담당자가 와서 묻는 장면(`You called about the ESU tone sounding off?`)이다. 3.0~3.2와 그대로 둔 3.2 decoy `we're good to go`(조립 「Everything reads normal, we're good to wait.」).
- 재절단 decoy 0.0 `with good circulation,`, 5.2 `a real noise hazard`, 7.1 `and cool tissue`, 8.0 `right at the wall`, 그대로 둔 7.0 `the implant`(조립 「Place the pad so current avoids the table.」)·9.2 `on the label`.
- 분야 밖에서 다시 고른 빈칸 보기(6.1·9.4·9.5·10.4)가 같은 분야의 틀린 말인지, 넣어도 말이 되는 것이 없는지.
- §9-1에 없던 교체 단계 제안 값 personality 5 `진행에 집중함`, 7 `협조적`.""",
    ('or-esu-grounding', 2): """- 새 K3 16.1과 order 16 줄 4 `Either way, can we switch to bipolar or use short bursts?`(BRIEF의 `Until then`이 아니라 수정 단계 줄 위에서 바꿈). 16.4 `Let's alert the surgeon now, before we start.`(상대가 마취과 의사)의 오답 둘(「알린 내용은 차트에 함께 적읍시다.」 — 관형절 꼴, 「단극은 시작하자마자 간섭할 수 있습니다.」).
- 새 K4·K5 17.1·17.2: 17.2 메인 세션 값 오답① 「…소화기는 안전핀을 뽑고 써요.」(교체 담당의 「소화기는 대개 이산화탄소용이에요」를 확인하지 않은 일반화라 바꿈), 17.1 사실문 둘, order 17 줄 2·3, 17.2와 17.5의 되풀이. goals 17[1]이 「마취과에 산소 조절을 요청하고 인화물을 치운다」로 바뀐 뒤 17.2·17.5(식염수·소화기)의 goal 번호 2가 맞지 않는 것(옛 goals에서도 어긋났다. 적기만 하세요).
- 새 K6 19.1과 19.3 `She has an ICD — should we disable therapy before we use cautery?`이 같은 질문을 되풀이하는지. 교체 담당은 「고쳐도 되지만 꼭은 아님」으로 보고 제안 값 `She has an ICD — has therapy been disabled?`를 냈다. 판정하고, 고친다면 v46 필드 전부를 제안하세요. 19.3 오답①, 19.5 오답② 「자석은 ICD의 감지 기능을 잠시 멈춥니다.」의 사실 여부(빈맥 감지·치료를 멈추고 서맥 조율에는 영향이 없다 — 「감지 기능」이 정확한지), 19.1 오답① 「…정지는 누가 할까요?」.
- 15(상대가 옛 패드를 뗌): 교체 단계가 고친 15.3의 v46 필드 전부와 order 15 줄 1, 15.0 `…was seated`·15.1과 새 tagline의 시점, 15.4 새 문장(`ask the surgeon about wound care`)의 오답, 새 goals[1].
- 11(상대가 평소처럼 단극을 준비): 새 brief·goals[0], 11.3 `the surgeon wants bipolar set up…`·11.5의 오답과 빈칸 보기 heals·hurts·stains, personality `평소 방식대로 함`(교체 단계 제안).
- 12: order 12 줄 1 `It's still throwing the pad contact alarm.`, 12.3 `The unit's throwing a pad contact alarm, let's find the fault.`이 새 tagline `Got your page about a pad alarm — what's the unit doing?`에 답하는 말인지 되풀이인지, 재절단 12.1 decoy `a spare cable`.
- 13.2 메인 세션 값 gloves(동떨어진 말인지)와 남은 보기 leaks·noise(decoy `and no leaks`와 겹침). 13.3 ko만 바뀐 오답.
- 14: order 14 줄 1, 14.3 `We repositioned him, …`이 새 tagline `He's turned and secured — what do you want to do next?`을 되풀이하는지, personality `진행을 서두름`(교체 단계 제안), 그대로 둔 14.2 decoy `If it shifted,` 자리의 `If it's sealed,`.
- 18(상대가 출력 올리기를 제안): 18.x 오답과 다시 고른 빈칸 보기(18.1 cold, 18.2 Rinse·Tilt·Pack, 18.4 ordinary·empty·idle).
- 20: 20.2 메인 세션 값 reprint와 남은 보기 recount·refill(decoy `a refill`과 겹침). 새 tagline `The pad's off — can you check her skin there before we move her?`이 15의 tagline과 같은 장면을 되풀이하는지, 20.x와 맞는지.
- 재절단 decoy 15.2 `and an incident invoice`, 19.0 `an inappropriate ICD alarm`(조립 「Cautery could trigger an inappropriate ICD alarm.」이 참인 말인지), 그대로 둔 19.2 `on and ready` 자리의 `and clean`.
- 검토 B 값 그대로 남은 관형절 오답(15.1·15.2·15.5·16.4·17.4·18.1·18.2·18.4·19.2·20.1)이 위기 장면에서 모양 단서가 되는지.""",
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
