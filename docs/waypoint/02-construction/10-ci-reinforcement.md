---
id: 2-10
phase: 02-construction
stage: 10-ci-reinforcement
---

# [Stage 2-10] CI 보강

## 검토 요약

- **중간 PR이다.** 스테이지의 첫 PR(#55)만 검토한다. 관문 워크플로와 `ci-ok`는 둘째 PR에서 만들고, 그 PR은 오너가 머지한다.
- 이번 결과: 로컬 검사 명령 `scripts/check` 추가(서버·생성물·모바일 10단계), 스테이지 문서(계획과 테스트 기록) 추가
- 테스트: `scripts/check` → 10단계 통과. 스크립트의 마지막 커밋은 `2e29ddb4`이고 그 뒤 커밋은 문서만 바꿨다. 일부러 깨뜨린 17건은 모두 맞는 단계에서 실패했고, 두 worktree에서 동시에 돌려도 통과했다(§7).
- 독립 리뷰: 결함 19건 가운데 수정 14건, 반박 5건. 남은 CRITICAL·HIGH는 없다.
- **정해야 할 것:** 없다. 이 PR을 머지해도 되는지만 판단하면 된다. `server/**`와 `.github/**`를 바꾸지 않아 머지해도 배포가 돌지 않는다.
- **알아 둘 것:** 이 PR에는 CI 검사가 보고되지 않는다(옛 경로 필터 밖). `scripts/check`는 worktree에서 돌려야 하며, `.claude/worktrees/`가 있는 메인 체크아웃에서는 기존 테스트 때문에 실패한다(사본으로 재현, §2 「쓸 때 알 것」).
- 근거: §2(단계와 규칙), §7(테스트 기록), 「독립 리뷰」, [DECISIONS](../DECISIONS.md) 2026-12-22

## 목적

모든 PR에 `ci-ok`가 보고되게 하고 로컬 검사 명령 `scripts/check`를 두어, 자동 진행이 이 레포의 결과를 같은 기준으로 확인하고 머지할 수 있게 한다.

## 입력 (Inputs)

- 선행 스테이지: [2-8 통합·E2E](08-integration-e2e.md)(MERGED)
- 배포·CI 워크플로를 만든 스테이지: [3-1 Deployment](../03-operations/01-deployment.md)
- `.github/workflows/`의 여덟 파일, `server/Makefile`, `mobile/package.json`
- 표준: waypoint 플러그인의 `waypoint:ci`(「약속」, 「블록 감지」, 「단계 판정」, 「PR 두 개」)와 `blocks.md`
- 자동 진행 기준: [AUTO.md](../AUTO.md)

## 체크리스트

계획
- [x] 약속 위반 확인, 블록 감지, 단계 판정
- [x] 표준과의 차이 실측(포맷, 린트, 비밀 정보, 취약점, 건너뛰는 테스트)
- [x] 계획 승인

첫 PR (`ci/2-10-check`)
- [x] `scripts/check` 작성, 실행 권한
- [x] 새 worktree에서 1회, 두 worktree에서 동시 실행
- [x] 단계마다 일부러 깨뜨려 실패하는지 확인
- [x] 독립 리뷰
- [x] 결과 검토(2026-12-24 오너 승인)
- [x] 중간 PR 머지(2026-12-24, `36b33175`)

둘째 PR (`ci/2-10-gate`, 오너 머지)
- [ ] `ci.yml` 작성(`changes`·`rebase`·`secrets`·`deps-vuln`·블록 잡·`ci-ok`), 옛 워크플로 세 개 제거
- [ ] 첫 PR에서 알게 된 것 반영: `go test -count=1`, 라우트 타입 생성이 `tsconfig.json`을 고치면 실패, 새로 생긴 sqlc 파일도 잡기(`git diff`는 추적되지 않은 파일을 보지 않는다)
- [ ] `periodic.yml`(주간 취약점 스캔)
- [ ] `content-verify`에 필요한 Python 의존성(PyYAML)을 버전을 고정해 설치
- [ ] 3-1 문서 §3에 2-10을 가리키는 한 줄
- [ ] `scripts/check`에 golangci-lint 단계 추가
- [ ] actionlint, 경로 판정과 `ci-ok` 판정의 로컬 시험, PR에서 실패·성공 확인
- [ ] 시간 예산 측정
- [ ] PR 브랜치에 base merge 커밋 없음
- [ ] 독립 리뷰, 결과 검토, 오너 머지

## AI 제안 (AI Proposal)

> ⚠️ 이 섹션은 AI가 작성합니다. 사람이 직접 수정하지 마세요.

### 1. 지금 상태 (2026-12-22 확인)

#### 1.1 약속과의 차이

| 약속 | 지금 | 판정 |
|---|---|---|
| 1. 늘 도는 집계 잡 | 세 워크플로가 모두 워크플로 단위 `paths:`로 돌고 `ci-ok`가 없다. 문서만 바꾼 PR에는 검사가 하나도 보고되지 않는다. | 위반 |
| 2. 시간 예산(중앙값 600초, 최대 900초 이하) | 최근 PR 10회 중앙값/최대: server 163/194초, mobile 124/143초, contract 44/51초 | 지킴 |
| 3. 관문이 아닌 검사는 실패로 끝나지 않음 | 해당하는 검사가 없다. | 지킴 |
| 4. `scripts/check` | 없다. | 위반 |
| 5. 기본 브랜치 검사 상태 | 관문 워크플로가 없어 판정할 대상이 없다. | 둘째 PR로 생김 |
| 배포 트리거 | 운영(`promote.yml`)·시드·OTA·앱 빌드는 `workflow_dispatch` 전용이다. staging만 master push로 배포된다. | 지킴 |

워크플로 위생도 모자란다. 세 워크플로에 `timeout-minutes`와 PR 동시성 취소가 없고, 최상단 `permissions`도 없다.

#### 1.2 블록: `mobile,server,content,contract`

| 블록 | 신호 |
|---|---|
| `mobile` | `mobile/app.json`의 `expo`, `mobile/package.json`의 `react-native` |
| `server` | `server/go.mod`와 `cmd/api`, `server/Dockerfile`, `server/db/migrations/` |
| `content` | `server/content/`(서버 시드와 모바일 아이콘 테스트가 읽는다) |
| `contract` | `packages/contract/openapi.yaml`과 `types.ts`(서버가 만들고 모바일이 쓴다) |

`infra/terraform/`은 표준의 어느 블록에도 해당하지 않고 지금도 CI 검사가 없다. 이번 범위에 넣지 않는다.

#### 1.3 단계: 성장

| 방향 | 사실 |
|---|---|
| 성장 | iOS는 TestFlight 내부 테스터 2명에게만 배포했다(3-1 §12.7). Android EAS 빌드는 없다. 릴리스와 태그가 없다. 스토어에 정식 출시하지 않았다. |
| 성숙 | 운영 Cloud Run이 돌고 있고 `promote.yml` 성공이 36회다. 운영 채널 OTA도 나갔다. 테스터가 소셜 로그인을 쓴다. |

앱을 받을 수 있는 사람은 오너가 고른 테스터뿐이다. 신호가 엇갈리면 낮은 단계를 제안한다는 규칙대로 `성장`으로 둔다. `성숙`으로 정하면 Go `-race`, 서드파티 액션의 SHA 고정, CodeQL, 계약 하위 호환 검사가 더해진다. 스토어에 정식 출시하면 다시 판정한다.

테스트 수준은 AUTO.md에서 `맡김`이므로 `기본`을 쓴다. 커버리지는 재서 보여 주기만 하고 막지 않는다.

### 2. 첫 PR: `scripts/check`

템플릿의 뼈대(`step`, 0단계면 실패, 마지막 줄 형식)를 그대로 쓴다. 아래 순서로 돌고, 빠른 것부터 둔다.

| # | 단계 | 명령 | 로컬 실측 |
|---|---|---|---|
| 1 | 서버 포맷 | `origin/master`와의 merge-base 뒤에 바뀐 `.go` 파일만 `gofmt -l` | 1초 미만 |
| 2 | 서버 vet | `go vet ./...` | 2초 |
| 3 | 서버 빌드 | `go build` (`cmd/` 전체) | 1초 |
| 4 | sqlc 생성물 | `make -C server sqlc` 뒤 실행 전과 비교 | 첫 실행 18초 |
| 5 | 계약 생성물 | `make -C server contract` 뒤 실행 전과 비교 | 4초 |
| 6 | 모바일 의존성 | `node_modules`가 없으면 `npm ci`. 있으면 `package.json`·잠금 파일·설치된 버전을 비교하고, 다르면 고치는 법을 알리며 실패 | 없을 때 5~84초(npm 캐시에 따라) |
| 7 | 라우트 타입 | `router.d.ts`를 지우고 `npx expo customize tsconfig.json`, 파일이 생겼고 `tsconfig.json`이 그대로인지 확인 | 2초 |
| 8 | 모바일 타입 | `npx tsc --noEmit` | 5초 |
| 9 | 서버 테스트 | `go test -count=1 ./...` | 16초 |
| 10 | 모바일 테스트 | `npm test -- --maxWorkers=50%` | 10초 |

규칙:
- **R1 서비스에 기대지 않는다.** 서버 테스트는 `TEST_DATABASE_URL`을 지우고 `REDIS_URL`을 닿지 않는 주소로 두고 돌린다. 그래야 로컬 DB나 Redis가 떠 있는지에 따라 결과가 달라지지 않는다. 이때 Postgres 테스트 54개와 Redis 테스트 2개는 건너뛴다. 이 테스트는 관문이 맡는다. `cmd/gencontent`의 테스트 1개는 코드에서 꺼져 있어 어디서나 건너뛴다.
- **R2 포트를 열지 않는다.** 관문의 라우트 타입 단계는 포트 8090에 `expo start`를 띄우고 `pkill`로 끝낸다. 같은 Mac에서 둘이 돌면 서로의 프로세스를 죽인다. 그래서 여기서는 `expo customize`를 쓴다.
- **R3 커밋하지 않은 변경에 속지 않는다.** `make sqlc-diff`는 `git diff`로 비교하므로, 생성물을 맞게 고쳤어도 커밋 전이면 실패한다. 여기서는 실행 전 파일과 비교한다. 다르면 새로 만든 파일을 남기고 실패하므로 그대로 커밋하면 된다.
- **R4 도구 버전을 고정한다.** swag는 임시 폴더에 `v2.0.0-rc5`를 설치해 쓰고, 끝나면 지운다. 오너의 PATH에 있는 swag를 쓰거나 바꾸지 않는다.
- **R5 `set -e`를 믿지 않는다.** 함수가 `if` 안에서 불리면 `set -e`가 꺼진다. 단계로 쓰는 함수는 실패를 직접 돌려준다.
- **R6 테스트 캐시를 쓰지 않는다.** Go의 테스트 캐시는 모듈 밖 파일의 변화를 보지 않는다. `avatar_keys_test.go`가 읽는 `mobile/src/data/nbAvatar.ts`를 틀리게 바꿨더니 `(cached)`로 통과했고, `-count=1`을 붙이면 실패했다. 관문의 `go test`에도 `-count=1`을 붙인다.
- **R7 부르는 쪽의 환경을 물려받지 않는다.** `GOFLAGS=-run=X`나 `MAKEFLAGS=n`이 있으면 검사가 아무 일도 하지 않고 통과한다. 이런 변수를 지우고 시작한다.
- **R8 jest 워커를 절반으로 줄인다.** 기본값은 코어마다 하나라서 둘이 동시에 돌면 5초 제한을 넘긴다. 코어 12개에서 둘을 돌리면 기본값은 각각 7건이 실패했고, 50%에서는 실패가 없었다.
- **R9 `tsconfig.json`을 바꾼 채 끝나지 않는다.** Expo가 도는 동안 실패하거나 중단돼도 원본으로 되돌린다.

**쓸 때 알 것**
- 네트워크가 필요하다. 버전을 고정한 도구도 실행할 때마다 버전을 조회한다.
- worktree에서 돌린다. `.claude/worktrees/`가 있는 체크아웃(메인 체크아웃)에서는 `deployConfig.test.ts`가 그 사본까지 훑어 실패한다. worktree 안에 사본을 두고 재현했고, 메인 체크아웃에서는 돌려 보지 않았다. 이 테스트는 이 PR 전부터 있었다. 고치려면 검사 범위를 줄여야 하므로 오너의 승인이 필요하다.
- 마지막 줄 바로 앞에 검사한 커밋과, 커밋하지 않은 변경이 섞였는지를 찍는다. 검수자는 이 줄을 PR의 head와 대조한다.
- sqlc가 더는 만들지 않는 옛 파일은 잡지 못한다. 관문의 `sqlc-diff`도 같다.

**`expo customize`에 대한 실측:** 3-1 §12.2는 이 명령이 `.expo/types`를 만들지 않는다고 적었다. 지금 버전(expo CLI 56.1.16, macOS, Node 24)에서는 네 번 모두 만들었고, `expo start`가 만든 파일과 바이트까지 같았다. 이 파일이 있는 상태에서 `/review`를 `/typoo`로 바꾸면 `tsc`가 `TS2345`로 실패하는 것도 확인했다. Linux와 Node 20에서는 확인하지 않았으므로 관문은 지금의 `expo start` 방식을 그대로 옮긴다.

**넣지 않는 것:** 콘텐츠 검사기 `verify_lesson_content.py`(전체 92초)는 관문에만 둔다. 2-9 작업은 이미 부서 단위로 이 검사기를 돌린다. `scripts/check`에 넣은 검사는 나중에 오너 없이 뺄 수 없으므로 느린 것은 처음부터 넣지 않는다.

이 PR은 `server/**`를 바꾸지 않는다. `deploy.yml`이 master push의 `server/**`에 걸려 있어, 바꾸면 머지할 때 staging 배포가 돌기 때문이다. 바뀌는 경로가 옛 필터에 없어서 이 PR에는 CI 검사가 하나도 보고되지 않는다. 결과 검토에서는 `scripts/check`를 돌린 결과를 테스트 기록으로 쓴다.

### 3. 둘째 PR: 관문 워크플로

#### 3.1 잡 구성

`.github/workflows/ci.yml`을 템플릿으로 만들고 `server.yml`·`contract.yml`·`mobile.yml`을 지운다. 트리거는 `pull_request`와 master `push`이고 `paths:`를 쓰지 않는다. push 실행은 모든 블록 잡을 돌린다.

| 잡 | 하는 일 | 도는 때 |
|---|---|---|
| `changes` | 바뀐 경로로 돌 잡을 정한다 | 늘 |
| `rebase` | PR에 머지 커밋이 없는지 본다. 최근 콘텐츠 PR 8개(#45~#52)에는 머지 커밋이 없다. | PR |
| `secrets` | gitleaks로 이 PR의 커밋을 스캔한다(§5 ①) | PR |
| `deps-vuln` | 이 PR이 들여온 의존성 취약점만 막는다 | 잠금 파일이 바뀐 PR |
| `server-test` | 옛 `server.yml` 전체, Redis 서비스, 커버리지 표시, 건너뛴 테스트 확인 | server |
| `server-lint` | 바뀐 `.go` 파일의 gofmt. golangci-lint와 govulncheck는 새로 생긴 지적만 막는다 | server인 PR |
| `server-image` | `docker build`. 올리지 않는다 | server |
| `contract-drift` | 옛 `contract.yml` 전체 | contract |
| `mobile-test` | 옛 `mobile.yml` 전체, 커버리지 표시 | mobile |
| `content-verify` | `verify_lesson_content.py --selftest`와 전체 검사. 새 관문이다. 지금 master에서 둘 다 종료 코드 0이다(위반 0, 경고 566) | content |
| `ci-ok` | 위 잡이 모두 `success`나 `skipped`인지 단언한다 | 늘 |

- 잡마다 `timeout-minutes`를 두고, 최상단은 `permissions: contents: read`다. PR의 앞선 실행은 취소한다.
- golangci-lint 설정은 `.github/golangci.yml`에 둔다. 보호 경로라서 일반 PR이 기준을 낮출 수 없고, `server/**`가 아니라서 staging 배포도 일으키지 않는다.
- **건너뛴 테스트 확인:** `go test -json`의 결과에서 `adapters/postgres`와 `adapters/redis`의 건너뜀이 0이 아니면 실패한다. 통과·건너뜀 수는 잡 요약에 적는다. Redis 테스트 2개는 지금까지 CI에서 돈 적이 없다. 로컬 `redis:7-alpine`에서는 통과했다.
- `.github/workflows/periodic.yml`은 템플릿의 주간 취약점 스캔만 켠다. 지금 알려진 취약점이 npm 126건, Go 6건이므로 첫 실행에서 이슈가 하나 열린다. 야간 잡은 성숙 단계의 자리이므로 꺼 둔다.
- 템플릿의 `release-guard.yml`은 넣지 않는다. 부르는 워크플로가 없으면 쓰이지 않는 파일이다(§5 ②).

#### 3.2 옮기는 검사

| 지금 | 옮긴 곳 | 바뀌는 것 |
|---|---|---|
| `server.yml` `make sqlc-diff` | `server-test` | 없음 |
| `server.yml` `go vet ./...` | `server-test` | 없음 |
| `server.yml` 빈 DB에 `cmd/migrate up` | `server-test` | 없음 |
| `server.yml` `go test ./...`(Postgres 16) | `server-test` | Redis 추가, 커버리지와 건너뜀 확인 추가 |
| `server.yml` `go build ./cmd/api` | `server-test` | 없음 |
| `contract.yml` 계약 재생성과 `git diff` | `contract-drift` | 없음 |
| `mobile.yml` `npm ci`, 라우트 타입 생성, `tsc`, `npm test` | `mobile-test` | 커버리지 추가 |
| 세 워크플로의 master push 실행 | `ci.yml`의 push 실행 | 경로와 상관없이 모두 돈다 |

관문에서 머지 뒤나 야간으로 내리는 검사는 없다.

#### 3.3 경로 판정

옛 `paths:`를 그대로 옮기면 모자란다. 테스트가 다른 블록의 파일을 읽기 때문이다.

| 읽는 테스트 | 읽는 것 | 옛 필터에 있었나 |
|---|---|---|
| 서버 `avatar_keys_test.go` | `mobile/src/data/nbAvatar.ts` | 없음 |
| 모바일 `contentIcons.test.ts` | `server/content/`, `server/cmd/gencontent/main.go` | `main.go`는 없음 |
| 모바일 `ficons.test.ts`, `nbMotion.test.tsx` | `docs/waypoint/inputs/`의 핸드오프 v25·v46·v49 | 없음 |
| 콘텐츠 검사기 `verify_lesson_content.py` | `mobile/src/components/nb/NbIcon.tsx` | CI에서 돌지 않았음 |
| 모바일 `deployConfig.test.ts` | 레포 전체의 `.js`·`.ts`·`.sh`·`.yml`·`.json` 등과 `build.yml` | 없음 |

| 출력 | 정규식 |
|---|---|
| `server` | `^server/\|^mobile/src/data/nbAvatar\.ts$` |
| `contract` | `^(server\|packages/contract)/` |
| `mobile` | `^(mobile\|packages\|server/content\|server/cmd/gencontent\|docs/waypoint/inputs)/\|\.(mjs\|cjs\|js\|ts\|tsx\|sh\|ya?ml\|json)$` |
| `content` | `^server/(content\|internal/domain/content)/\|^mobile/src/components/nb/NbIcon\.tsx$` |

`.github/`가 바뀌면 모두 돈다. 정규식이 새로 생긴 교차 읽기를 놓쳐도 master push 실행이 모든 잡을 돌려 잡아낸다.

#### 3.4 예상 시간과 전환

- 잡이 병렬로 돌므로 가장 긴 잡(`server-test`, 지금 3분 안팎)과 앞뒤 잡을 더해 5분 안팎으로 예상한다. 머지 전에 이 PR의 실행으로 재고, 10회가 쌓이면 다시 잰다.
- 머지할 때 열려 있는 PR은 옛 검사만 보고된 상태다. rebase해서 push하면 `ci-ok`가 붙는다.
- `deploy.yml`·`ota.yml`·`build.yml`과 `server/Makefile`의 주석이 지워진 파일 이름을 가리킨 채 남는다. `deploy.yml`과 `server/**`는 고치면 staging 배포가 돌므로 이번에는 두고, 다음에 그 파일을 고칠 때 함께 바꾼다. 옮긴 곳은 `ci.yml` 머리 주석에 적는다.
- 3-1 문서 §3의 「PR 게이트(경로 필터 유지)」가 낡게 되므로, 둘째 PR에서 이 문서를 가리키는 한 줄을 그 절에 덧붙인다.

### 4. 표준과의 차이 가운데 이번에 넣지 않는 것

| 항목 | 실측 | 이유 |
|---|---|---|
| eslint | 설치되어 있지 않다. `eslint-config-expo` 56으로 재면 오류 304건, 경고 467건이고 오류의 253건이 `react-hooks/refs`다. | 화면 코드를 고쳐야 통과한다. |
| prettier | 설정이 없다. 100자, 작은따옴표 기준으로 `mobile/src`의 416개 파일이 바뀐다. | 진행 중인 작업과 크게 충돌한다. |
| Android 릴리스 빌드, iOS 빌드 | Android는 EAS 빌드 기록이 없다(3-1 §12.9). CI에서 되는지 모른다. | 머지 뒤 검사로 두면 첫날부터 기본 브랜치가 실패 상태가 되어 자동 머지가 모두 멈출 수 있다. |

추천은 이 셋을 뒤 스테이지 후보로 두는 것이다. 다른 선택지는 이번 스테이지에 세 번째 PR로 더하는 것이다. 약속 위반을 고치는 두 PR은 늦어지지 않지만, 화면 코드 수정까지 이 스테이지가 떠안는다.

golangci-lint 지적 50건과 gofmt가 필요한 파일 6개는 그대로 둔다. 새로 생긴 것만 막고, 그 파일을 고칠 때 정리한다.

### 5. 오너에게만 묻는 것

아래는 「늘 오너를 기다리는 일」에 닿는다. 답이 없어도 두 PR은 진행할 수 있다.

**① 비밀 정보 스캔을 전체 이력으로 넓힐지**
- 전체 이력을 스캔하면 16건이 걸린다. 모두 `generic-api-key` 규칙이다. 걸린 줄의 값을 하나씩 확인했다: 테스트와 계획 문서의 서명 키 6건은 숫자를 차례로 늘어놓은 자리 표시이고, 앱 코드 5건은 읽을 수 있는 이름 상수(번역 키, 저장소 키)이고, 2건은 값이 비어 있다(보관 브랜치의 `server/.env`는 `.env.example`과 같은 파일이다). 나머지 3건은 카카오 네이티브 앱 키로, 앱에 그대로 들어가는 공개 식별자다.
- 가: 이 PR의 커밋만 스캔한다. 허용 목록이 필요 없다. **계획의 기본값이다.**
- 나: 전체 이력을 스캔하고 16건의 지문을 `.gitleaksignore`에 적는다. 표준에 맞지만 검사를 억누르는 설정이라 오너의 승인이 필요하다.
- 어느 쪽이든 새 오탐은 PR을 막는다. 위 앱 코드 5건 같은 이름 상수에서 가끔 생길 수 있다. GitHub의 비밀 정보 스캔과 push 차단은 이미 켜져 있다.

**② `release-guard`를 배포 워크플로에 연결할지**
- 표준은 운영 배포의 첫 잡에서 그 커밋의 `ci-ok`를 확인하게 한다. `ota.yml`·`build.yml`·`promote.yml`의 동작이 바뀌므로 이번 계획에서 뺐다.
- 추천: 둘째 PR이 머지되어 master에 `ci-ok`가 생긴 뒤 별도 PR로 연결한다. 먼저 연결하면 확인할 `ci-ok`가 없어 출시가 막힌다.
- `promote.yml`은 실행한 커밋이 아니라 입력한 SHA를 승격한다. 템플릿은 실행한 커밋만 보므로 SHA를 입력으로 받게 고쳐야 한다.
- `deploy.yml`의 `verify`는 Postgres 없이 테스트해 DB 테스트 54개를 건너뛴다. PR 관문이 이미 잡으므로 그대로 두기를 추천한다.

그 밖에 오너가 원하면 켤 수 있는 설정: Dependabot 알림(지금 꺼져 있다). 주간 스캔이 같은 일을 하므로 필수는 아니다.

### 6. 검증 계획

| PR | 확인할 것 |
|---|---|
| 첫 PR | `node_modules`가 없는 새 worktree에서 통과한다 |
| 첫 PR | worktree 둘에서 동시에 돌려도 둘 다 통과한다 |
| 첫 PR | 단계마다 일부러 깨뜨리면 그 이름으로 실패하고 종료 코드가 1이다 |
| 첫 PR | `TEST_DATABASE_URL`이 있거나 Redis가 떠 있거나 PATH에 swag가 없어도 결과가 같다 |
| 첫 PR | 통과한 뒤 `git status`가 깨끗하다. shellcheck 지적이 없다 |
| 둘째 PR | actionlint 지적이 없다 |
| 둘째 PR | 경로 판정 스크립트를 로컬에서 돌려 문서만, 콘텐츠만, `nbAvatar.ts`만, 핸드오프만 바뀐 경우를 확인한다 |
| 둘째 PR | `ci-ok` 판정에 `failure`, `cancelled`, `skipped`, 빈 목록을 넣어 본다 |
| 둘째 PR | PR에 일부러 깨진 커밋을 올려 `ci-ok`가 실패하는지 본 뒤 그 커밋을 없앤다 |
| 둘째 PR | `gh pr checks`에서 `ci-ok`가 통과하고 Postgres·Redis 테스트의 건너뜀이 0이다 |

**Build Spec:** `minimal`로 이 문서에 넣었다(규칙은 §2 R1~R9와 §3.1, 흐름은 §3.3). 새 데이터 구조와 화면이 없으므로 domain-entities와 frontend-components는 N/A다.

### 7. 첫 PR의 테스트 기록 (2026-12-22, macOS, 코어 12개, Node 24)

이 PR에는 CI 검사가 보고되지 않으므로 이 절이 테스트 기록이다. 통과한 실행 뒤의 `git status`는 깨끗했다. 커밋 번호는 이 PR을 rebase하기 전의 것이다. rebase한 뒤에는 커밋 제목으로 찾는다.

| 시험 | 커밋 | 결과 |
|---|---|---|
| `scripts/check` | `2e29ddb4` | `scripts/check: 10단계 통과`, 종료 코드 0, 30초 |
| 새 worktree(`node_modules` 없음)에서 `scripts/check` | `780bfdd8` | 10단계 통과, 53초 |
| 두 worktree에서 동시에 반복 | `4c382e2f` | 한쪽 6회(20:53:57~20:57:51), 다른 쪽 5회(20:54:07~20:57:24) 모두 10단계 통과, 회당 35~42초 |
| 나쁜 환경을 한꺼번에: `dash`, `node_modules`와 swag 없음, `TEST_DATABASE_URL`은 닿지 않는 DB, `REDIS_URL`은 떠 있는 Redis, `NODE_ENV=production`, `GOFLAGS=-run=NOPE`, `MAKEFLAGS=n` | `8f9f3fae` | 10단계 통과, 36초. Redis에 남은 키 0개. `GOFLAGS`와 `MAKEFLAGS`는 새어 들어와도 통과하므로, 막았다는 근거는 아래 14~16번이다 |
| `CDPATH`를 준 채 실행 | `4c382e2f` | 10단계 통과 |
| Expo가 `tsconfig.json`을 고친 뒤 HUP·INT·QUIT·TERM(`sh`와 `dash`) | `2e29ddb4` | 종료 코드 129·130·131·143. 여덟 경우 모두 커밋하지 않은 수정까지 원래대로 돌아오고 임시 폴더가 남지 않음 |
| `tsconfig.json` 사본을 쓰다가 `cp`가 실패 | `d6a1dbf9` | 원본 그대로. 고치기 전(`852bf305`)에는 32줄이 잘렸다 |
| `shellcheck scripts/check` | `2e29ddb4` | 지적 없음 |

`4c382e2f` 뒤의 변경은 지우는 환경변수 추가, 중단될 때의 정리, 커밋 표시뿐이라 동시 실행은 다시 재지 않았다.

일부러 깨뜨린 시험(`2e29ddb4`). 모두 종료 코드 1이고, 마지막 줄이 `scripts/check: <단계> 실패 (<N>단계 통과 뒤)`였다.

| # | 깨뜨린 것 | 실패한 단계 | N |
|---|---|---|---|
| 1 | 기존 `.go` 파일의 포맷 | 서버 포맷 | 0 |
| 2 | 추적되지 않은 새 `.go` 파일의 포맷 | 서버 포맷 | 0 |
| 3 | `Printf` 인자 형식 | 서버 vet | 1 |
| 4 | vet이 못 잡는 링크 오류 | 서버 빌드 | 2 |
| 5 | SQL 쿼리만 고치고 다시 만들지 않음 | sqlc 생성물 | 3 |
| 6 | 핸들러의 문서 주석만 고침 | 계약 생성물 | 4 |
| 7 | 잠금 파일과 설치된 버전이 다름 | 모바일 의존성 | 5 |
| 8 | 설치가 중간에 끊긴 `node_modules` | 모바일 의존성 | 5 |
| 9 | `package.json`만 고침 | 모바일 의존성 | 5 |
| 10 | `typedRoutes`를 끔 | 라우트 타입 | 6 |
| 11 | `tsconfig.json`의 `include` 두 줄 삭제 | 라우트 타입 | 6 |
| 12 | 라우트 오타 `/typoo` | 모바일 타입 | 7 |
| 13 | 서버의 아바타 키 목록만 바꿈 | 서버 테스트 | 8 |
| 14 | 13번에 환경변수 `GOFLAGS=-run=NOPE` | 서버 테스트 | 8 |
| 15 | 13번에 `go env -w`로 저장한 같은 값 | 서버 테스트 | 8 |
| 16 | 6번에 환경변수 `MAKEFLAGS=n` | 계약 생성물 | 4 |
| 17 | OTA 보호 장치를 우회하는 스크립트 추가 | 모바일 테스트 | 9 |

생성물을 맞게 다시 만들고 커밋하지 않은 상태에서는 `make sqlc-diff`가 실패하고 `scripts/check`는 통과한다(R3).

확인하지 않은 것: Linux, 셋 이상 동시 실행, 부하가 큰 상태(1분 평균 13 초과)에서 고친 스크립트의 동시 실행.

## 독립 리뷰

| 회차(head) | # | 심각도 | 지적 | 처리(수정·반박) | 근거·커밋 |
|-----------|---|--------|------|----------------|-----------|
| 1 (`780bfdd8`) | 1 | HIGH | 둘이 동시에 돌면 모바일 테스트가 시간 초과로 실패 | 수정 | 재현함(각각 7건 실패). 워커 50%로 줄여 `4c382e2f` |
| 1 | 2 | HIGH | `package.json`과 잠금 파일이 어긋나도 통과 | 수정 | 목록 비교 추가, 깨뜨린 시험 9번. `4c382e2f` |
| 1 | 3 | MEDIUM | `.claude/worktrees/`가 있는 체크아웃에서는 늘 실패 | 반박 | 이 PR 전부터 있던 테스트의 동작이고, 고치면 검사 범위가 줄어 오너의 승인이 필요하다. 주석과 §2에 적음. 2회차에서 이 근거를 리뷰어에게 보내 동의를 받음 |
| 1 | 4 | MEDIUM | `GOFLAGS`·`MAKEFLAGS`·`NODE_ENV`에 따라 거짓 통과·거짓 실패 | 수정 | 변수를 지우고 시작, 깨뜨린 시험 14~16번. `4c382e2f` |
| 1 | 5 | MEDIUM | Expo가 `tsconfig.json`을 조용히 고쳐 퇴행을 가림 | 수정 | 달라지면 실패하고 원본 복원, 깨뜨린 시험 11번. `4c382e2f` |
| 1 | 6 | MEDIUM | 오프라인에서 통과하지 못함 | 반박 | 거짓 통과가 아니고 원인이 출력에 드러난다. 네트워크가 필요하다고 주석과 §2에 적음. 2회차에서 이 근거를 리뷰어에게 보내 동의를 받음 |
| 1 | 7 | LOW | 통과 결과가 커밋이 아니라 작업 트리 기준 | 수정 | 마지막 줄 앞에 커밋과 변경 여부를 출력. `4c382e2f` |
| 1 | 8 | LOW | `CDPATH`가 있으면 다른 체크아웃을 검사할 수 있음 | 수정 | `unset`. `4c382e2f` |
| 1 | 9 | LOW | 더는 만들지 않는 옛 생성 파일을 못 잡음 | 반박 | 지금 관문의 `sqlc-diff`도 같아 뒤처지지 않는다. §2에 한계로 적음 |
| 1 | 10 | NIT | 체크아웃 밖에 쓰지 않는다는 주석이 틀림(캐시) | 수정 | `4c382e2f` |
| 1 | 11 | NIT | `gencontent`의 건너뛰는 테스트가 문서에 없음 | 수정 | `24175789` |
| 2 (`4c382e2f`) | 12 | LOW | `overrides`의 불일치는 비교하지 않음 | 반박 | 지금 `overrides`가 없고 관문의 `npm ci`가 잡는다. 주석에 한계로 적음 `852bf305` |
| 2 | 13 | LOW | 추적되지 않은 파일을 숨기는 git 설정이면 깨끗하다고 나옴 | 수정 | `--untracked-files=normal`. `852bf305` |
| 2 | 14 | LOW | Expo가 실패하거나 중단되면 `tsconfig.json`을 되돌리지 않음 | 수정 | 정리 함수에서 복원. `852bf305` |
| 2 | 15 | LOW | 문서 §2가 스크립트보다 낡음 | 수정 | `24175789` |
| 2 | 16 | NIT | `GOOS` 등이 새어 들어오면 서버 테스트 실패 | 수정 | `unset`에 추가. `852bf305` |
| 2 | 17 | NIT | `GOENV=off`가 저장된 `GOPROXY` 등도 무시 | 반박 | 저장된 `GOFLAGS`로 생기는 거짓 통과(깨뜨린 시험 15번)를 막는 쪽이 더 중요하다 |
| 3 (`d6a1dbf9`) | 18 | NIT | HUP(dash)과 QUIT에서는 정리 함수가 돌지 않음 | 수정 | 두 신호도 받음. `2e29ddb4` |
| 3 | 19 | NIT | 복원이 실패하면 사본의 위치를 알리지 않음 | 수정 | 위치를 출력. `2e29ddb4` |

리뷰어는 서브에이전트(Sonnet)이고 세 회차 모두 같은 리뷰어다. 3회차 판정은 「머지 가능」이다. 3회차 뒤의 변경(`2e29ddb4`)은 18·19번 수정뿐이고, 리뷰어가 다시 보지는 않았다. 리뷰와 별도로 작성자가 찾아 고친 것이 하나 있다: 잘린 사본으로 `tsconfig.json`을 덮어쓸 수 있던 문제(`d6a1dbf9`).

## 검토 게이트 (Human Gate)

- [ ] 단계 판정 `성장`이 맞는가?
- [ ] 이번에 넣지 않는 것(§4)을 뒤 스테이지로 미뤄도 되는가?
- [ ] 옮기는 검사 표(§3.2)에 빠진 것이 없는가?
- [ ] (오너) 비밀 정보 스캔 범위와 `release-guard` 연결을 어떻게 할 것인가?

### 승인 결과

#### 계획 승인 (2026-12-22, 중재자(자동))

| # | 답변 |
|---|------|
| 단계 판정 | `성장`으로 한다(추천안). |
| 이번에 넣지 않는 것(§4) | eslint·prettier·Android와 iOS 빌드 검사는 뒤 스테이지 후보로 둔다(추천안). |
| 테스트 수준 | `기본`으로 한다(AUTO.md `맡김`). |
| 오너 질문 ①②(§5) | STATUS 「오너 할 일」에 올렸다. 답이 오기 전에는 계획의 기본값대로 PR의 커밋만 스캔하고, `release-guard`는 연결하지 않는다. |

#### 결과 승인: 첫 PR(#55)만 (2026-12-24, 오너)

중간 PR 하나의 승인이다. 스테이지 전체의 결과 승인은 둘째 PR(관문 워크플로)에서 따로 받는다.

| # | 답변 |
|---|------|
| 첫 PR의 결과(head `a717b38a`) | 「승인·머지」 |
| 검수에서 나온 「표와 요약의 수가 다름」 | 검토 요약의 19·14·5건은 세 회차의 합계다. 마지막 회차만 세면 지적 2건, 수정 2건이다. |

## 다음 단계

둘째 PR(`ci/2-10-gate`)이 이 스테이지의 마지막 PR이다. 독립 리뷰와 CI 통과까지 확인한 뒤 결과 검토를 받고, 오너가 머지한다.

## 진행 기록

- 2026-12-22 가정: 테스트 수준이 `맡김`일 때의 기준 → `waypoint:ci`대로 `기본`(커버리지는 표시만)
- 2026-12-22 가정: 비밀 정보 스캔의 범위 → 오너의 답이 없으면 이 PR의 커밋만 스캔
- 2026-12-22 약속 위반 확인, 블록·단계 판정, 표준과의 차이 실측, 계획 작성 (eb4fc95d) / 다음: 계획 승인 뒤 첫 PR의 `scripts/check` 구현
- 2026-12-22 스캔 오탐 16건의 값과 콘텐츠 검사기의 종료 코드·읽는 경로를 확인해 계획에 반영 (26ec215e) / 다음: 계획 승인 뒤 첫 PR의 `scripts/check` 구현
- 2026-12-22 계획 승인 기록, `scripts/check` 작성 (780bfdd8) / 다음: 새 worktree·동시 실행·깨뜨리기 시험과 독립 리뷰
- 2026-12-22 독립 리뷰의 지적을 고치고 시험을 다시 돌림 (2e29ddb4) / 다음: 첫 PR의 결과 검토
- 2026-12-22 중간 PR #55가 합치는 것: 로컬 검사 명령 `scripts/check`와 이 스테이지 문서. 관문 워크플로와 `ci-ok`는 들어 있지 않다. 둘째 PR은 `ci/2-10-gate`에서 한다.
- 2026-12-24 첫 PR(#55)의 결과 승인 기록, 머지 준비. 승인 뒤 `scripts/check`는 바꾸지 않았다 / 다음: 중재자가 #55를 머지하고, 둘째 PR의 시작은 오너가 정한다
- 2026-12-24 첫 PR(#55) 머지됨(`36b33175`). 둘째 PR을 시작할지 묻는 질문에 오너가 「시작」이라고 답함. `origin/master`(65b19e68)에서 `ci/2-10-gate`를 만들고 시작 / 다음: `ci.yml`과 `periodic.yml` 작성, 옛 워크플로와 대조
