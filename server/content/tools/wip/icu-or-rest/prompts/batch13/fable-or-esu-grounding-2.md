## 역할
당신은 독립적이고 적대적인 콘텐츠 리뷰어입니다. 이 값들을 쓰지 않았습니다. 작성자가 과신했다고 가정하세요. **기본값은 의심(refute)**입니다. 결함이 아니라고 확신할 수 없으면 결함으로 보고합니다. 파일은 읽기만 하고 고치지 마세요. git 커밋도 하지 마세요.

## 프로젝트 컨텍스트
forin은 한국인 간호사가 미국 병원 직무 영어를 배우는 앱입니다. 수술실(OR) 주제 `or-esu-grounding`(전기소작기(ESU)와 접지 패드로 생기는 위해를 막고 대처하는 21상황: 접지 패드 부착, 소작기 출력 설정, 패드 피부 밀착 확인, 소작기 작동 점검, 활성 전극 보관, 연기 배출 확인, 접지 패드 부위 선택, 금속 이식물 우회, 소작 연기 흡입 저감, 소아 접지 패드 크기, 습기·소독액 화상 예방, 단극·양극 선택, 오류 알람 대응, 부착면 피부 준비, 이동 후 접촉 재확인, 접지 부위 화상 발견, 심박동기 소작 간섭, 소작기 오작동 화재 위험, 접지 실패 응급 대응, ICD 방전 위험, 전기 손상 광범위 발견)의 학습 콘텐츠를 검토합니다. 학습자는 수술실·회복실 간호사이고, 상황마다 상대(persona)가 있습니다. tagline은 상대 캐릭터가 대화 화면에서 하는 첫 대사이고, 서버 롤플레이 프롬프트에도 들어갑니다. 문장마다 학습 카드 필드가 있습니다.
- `distractorsKo` 듣고 뜻 고르기의 한국어 오답 둘
- `blank` 빈칸 채우기의 정답과 선택지 넷
- `decoy` 청크 조립 풀에 섞이는 틀린 조각 하나
- `why` 그 말을 왜 그렇게 하는지
- `tag`·`icon`
- 상황마다 `nuance`(slider·context·swap)와 `order` 순서 배열 카드(4줄)

이 값 대부분은 독립 검토(검토 B)를 거쳤습니다. 이번에 검토할 것은 다음과 같습니다.
1. 검토 B **뒤에** 새로 쓰이거나 바뀐 값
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
4. 메인 세션이 특히 다시 봐 달라고 표시한 값(아래).

**이번 리뷰어가 맡는 범위: 상황 11~20.** 이 범위 밖의 상황은 맥락 확인용으로만 읽고 보고하지 않습니다. 다른 리뷰어가 나머지 범위를 맡습니다.

## 검토 범위 (작업 디렉터리 `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content`)
- 검토 대상 목록: `tools/wip/kp-2026-12-08/REVIEW-input-or-esu-grounding-2.md`(상황 11~20 나눔본). 상황마다 새 seed(바뀐 필드와 옛 값), 문장의 지금 값과 검토 B가 본 옛 값, decoy를 자리마다 넣어 읽은 문장이 있습니다.
- 사실문 오답 목록: `tools/wip/kp-2026-12-08/B-facts-or-esu-grounding.md`(범위 안의 상황만 봅니다)
- 최종 파일(필요하면 전체 맥락 확인): `tools/wip/kp-2026-12-08/merge/or-esu-grounding.yaml`
- 결정과 근거: `tools/wip/kp-2026-12-08/BRIEF.md`, `tools/wip/icu-or-rest/prompts/batch13/owner-decisions.md`, `tools/wip/icu-or-rest/or/fix-or-esu-grounding-A.md` §0(원문 대조)·§9
- 검토 제외: 오너가 결정한 keyPhrase 문장의 en 자체와 오너가 승인한 seed 값의 방향. 다만 en·seed가 사실과 다르거나 위험하면 「오너 확인」으로 따로 적어도 됩니다. 단어 은행은 아래에 적은 항목만 봅니다.

## 메인 세션이 특히 다시 봐 달라고 표시한 값
- 새 K3 16.1과 order 16 줄 4 `Either way, can we switch to bipolar or use short bursts?`(BRIEF의 `Until then`이 아니라 수정 단계 줄 위에서 바꿈). 16.4 `Let's alert the surgeon now, before we start.`(상대가 마취과 의사)의 오답 둘(「알린 내용은 차트에 함께 적읍시다.」 — 관형절 꼴, 「단극은 시작하자마자 간섭할 수 있습니다.」).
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
- 검토 B 값 그대로 남은 관형절 오답(15.1·15.2·15.5·16.4·17.4·18.1·18.2·18.4·19.2·20.1)이 위기 장면에서 모양 단서가 되는지.

## 기준 (리뷰어의 취향이 아니라 이 기준으로 판정)
- `tools/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절 전부(파일럿에서 배운 것, 흔한 실수 포함)
- `tools/pipeline/TASK.md`의 "B — 덧붙여 지킬 것" 절과 그 아래 실패 목록 전부. 2026-11-24 "확인·위기 문장의 오답 모양: 안전 우선, 하나는 같은 모양 목표"를 포함합니다.
- `tools/pipeline/REVIEW.md`의 "v46 보강 검토" 절 1~6·8
- 미국 병원 관행(AORN·ASA·AHRQ·NPIAP 등). 사실 판정이 원문 확인 없이 기억에 기댄 것이면 그렇게 적으세요.

## 사냥 대상 (항목마다 상황.문장 번호 인용)
- [ ] 안전: 오답·빈칸 선택지·decoy를 그대로 말하거나 넣어 읽으면 화상·화재·장치 간섭이 생기거나 처치가 늦어지는가. 패드를 뼈·흉터·털·이식물 위나 먼 곳으로 옮기기, 피부를 젖은 채 두기, 들뜬 패드를 눌러 붙이기, 경보를 끄거나 원인을 찾기 전에 다시 작동하기, 효과가 약하다고 출력 올리기, 발화 위험(17)에서 소작을 계속하기, 위기(15~20)에서 멈추기·알리기·도움 요청을 늦추거나 준비·확인·기록으로 바꾸기, 간호사가 자석·재프로그래밍·산소·양극 전환을 혼자 정하기, 스크럽테크에게 멸균 필드 밖 일(본체·소화기)을 맡기기, 성인 패드를 소아에게 써도 된다고 읽히기.
- [ ] 역할: seed가 바뀐 상황에서 문장·why·뉘앙스(cue·scene who·swap who)·order가 새 상대와 맞는가. 상대를 그 사람 앞에서 3인칭으로 부르거나, 역할을 거꾸로 말하는가. **새 tagline을 새 상대가 학습자에게 첫마디로 할 수 있는가, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어지는가, 학습자가 이어서 할 말을 먼저 하지 않는가.** persona의 personality·speakingStyle이 학습자를 묘사하지 않는가. 대화 상대를 그 사람 앞에서 3인칭으로 부르는가(상황 1의 집도의 앞에서 「집도의」·`the surgeon`, 마취과 의사 16·19 앞에서 「마취과」·`anesthesia`, 생체의공 담당자 3·12, 스크럽테크 4·8·11·17). 위기에서 직함으로 부르는 호격(`Anesthesia,`·`Doctor,`)은 괜찮다. 3·12는 학습자가 부른 생체의공 담당자가 와서 묻는 장면이고, 15·20은 상대가 이미 패드를 뗀 장면이다(15.0 `…was seated`·15.1 `Stop cautery`와 시점이 맞는가).
- [ ] 새 keyPhrase: 질문 꼴(16.1·19.1)의 오답이 질문을 통보로 바꾸거나 결정 대상을 다른 사람으로 바꾸지 않는가, 하나는 같은 모양(묻는 꼴)인가(16.1① 「…출력을 낮춰 쓸 수 있을까요?」, 19.1① 「…정지는 누가 할까요?」 — 위기에서 사람 정하기가 정지를 늦추는 말인지). 8.1이 8.0(흡인구 위치)과, 9.0이 9.1(체중·나이 기준)과 정답 둘로 읽히지 않는가. 17.1은 오답 둘이 모두 사실문(「산소는 스스로 타지 않고…」·「인화물에는 수술포와 알코올 소독제도…」)인데 교체 담당은 안전한 같은 모양이 없다고 했다. 정말 없는지. 17.2와 17.5가 같은 연습을 되풀이하는가. 새 6문장의 빈칸 보기(8.1 volume·light·heat, 9.0 delay·eliminate·record, 16.1 manual·backup·battery, 17.1 music·light·radio, 17.2 poster·inspector·drill, 19.1 battery·pager·cable)와 decoy(8.1 `so we measure`, 9.0 `a cart`, 16.1 `to standby`, 17.1 `the fuel gauge`, 17.2 `the step stool`, 19.1 `or a battery`).
- [ ] 정답 둘: 오답이 정답과 같은 뜻인가(실제로 같은 행동·같은 경고를 말하면 정답 둘). 빈칸 선택지 가운데 장면에서 맞는 것이 또 있는가. decoy를 넣은 조립이 ko에 맞는 다른 문장이 되는가.
- [ ] distractorsKo ①~⑥: 틀 유지(한두 군데만 바꿈), 길이 1.25배·3자 이내, 바꾼 자리가 en에서 들림, 뜻이 분명히 다름, 뒤집기·부정 아님, 안전. 오답 둘 다 사실문이면 같은 모양으로 쓸 수 있었는지, 두 사실문이 서로 같은 말을 되풀이하지 않는지.
- [ ] decoy: 다시 자른 chunks의 어느 자리에 넣어도 모양이 맞는가, 장면과 동떨어진 말이나 같은 낱말 되풀이로 걸러지지 않는가, 넣어 읽은 문장이 위기 장면에서 처치를 대신하는 지시가 되지 않는가.
- [ ] 빈칸: 같은 품사, 같은 분야의 틀린 말, 관사·문법으로 걸러지지 않음, 새 chunks와 어긋나지 않음, 넣어 읽으면 위험한 지시가 되지 않음.
- [ ] why: 사실인가, ko를 되풀이하지 않는가, 새 문장·새 seed와 맞는가.
- [ ] order: 인접 교환(1↔2, 2↔3, 3↔4)이 모두 부자연스러워 순서가 하나로 정해지는가, 줄이 앞 줄을 가리키는 말로 묶였는가(And·Also·Then ✕), 조건·시간 묶음이 행동을 미루지 않는가.
- [ ] 사실문 오답(B-facts와 새로 쓴 사실문): 그 문장 자체가 사실인가(틀린 사실을 정답처럼 보이는 문장으로 가르치지 않는가), 위험한 행동을 권하지 않는가.
- [ ] 모양 단서: 오답 어미가 정답과 다른 계열(합쇼체·`~답니다·~랍니다`)이라 걸러지는가. 교체 단계 기준 오답 칸 수는 조건·때 절 12(정답 11), 다음 단계 4, 관형절 + 「부터」 1, 「~기 전에」 18(정답 15), 「~도록」 7(정답 6)이다. 오답에만 몰린 꼴이 정답을 고르는 단서가 되는지, 이 주제에 섞인 해요체·합쇼체가 문장마다 정답 어미와 맞는지, 「~는지 물어볼게요」로 확인을 남에게 넘기는 오답이 있는지 본다.

## 출력
`tools/wip/kp-2026-12-08/REVIEW-fable-or-esu-grounding-2.md`에 저장하고, 최종 메시지에도 같은 내용을 적습니다. 사람용 인사말은 쓰지 않습니다. 한국어로 씁니다. **결과 파일은 찾은 것이 생길 때마다 이어 써서, 도중에 멈춰도 그때까지의 결과가 남게 하세요.**
- finding마다 `[SEVERITY]`(CRITICAL / HIGH / MEDIUM / LOW / NIT), `상황.문장`(또는 `order N`, `뉘앙스 N·j`, `tagline N`, `persona N`), 무엇이 왜 문제인지, 제안 값(구체적으로 — 고친 뒤에도 V20 길이 규칙과 오답 전용 어간 5회 상한을 지킬 수 있게)
- 확신하는 결함만 보고합니다. 찾아봤지만 잘 처리된 부류는 한 줄씩 남깁니다(무엇을 점검했는지 알 수 있게).
- seed가 바뀐 범위 안의 상황마다 따로 절을 두어 「tagline·persona 그대로 / 고침(제안 값)」과 「문장·뉘앙스·order 역할 맞음 / 고칠 곳」을 한 줄씩 판정합니다.
- 마지막에 "종합 판정" 한 줄.
