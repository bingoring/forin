# forin — waypoint 현황

[PRD](prd.md) · [결정 로그](DECISIONS.md) · [지난 기록](HISTORY.md) · [최신 핸드오프](inputs/design-handoff_v49/README.md)

## 스테이지

| ID | 스테이지 | 상태 | 줄기 | 지금 | 기다림 | 링크 |
|---|---|---|---|---|---|---|
| 1-1 | Context Synthesis | MERGED | | | | [문서](01-inception/01-context-synthesis.md) |
| 1-2 | Domain Model | MERGED | | | | [문서](01-inception/02-domain-model.md) |
| 1-3 | Architecture Decision ⚠️ | MERGED | | | | [문서](01-inception/03-architecture-decision.md) |
| 2-1 | 서버 기반 | MERGED | | | | [문서](02-construction/01-server-foundation.md) |
| 2-2 | 도메인·콘텐츠 API + 계약 | MERGED | | | | [문서](02-construction/02-domain-content-api.md) |
| 2-3 | AI 레이어 | MERGED | | | | [문서](02-construction/03-ai-layer.md) |
| 2-4 | 모바일 기반 | MERGED | | | | [문서](02-construction/04-mobile-foundation.md) |
| 2-5 | 맵/탐험 엔진 | MERGED | | | | [문서](02-construction/05-map-engine.md) |
| 2-6 | 화면·플로우 | MERGED | | | | [문서](02-construction/06-screens-flows.md) |
| 2-7 | 성장·경제·복습·이벤트 전달 | MERGED | | | | [문서](02-construction/07-growth-economy-review.md) |
| 2-8 | 통합·E2E | MERGED | | | | [문서](02-construction/08-integration-e2e.md) |
| 2-9 | 상황 학습 4단계 | IN_PROGRESS | 콘텐츠 | 구현: OR 묶음 15 저작·핵심 문장 결정·검토 A까지 끝내고 멈춤, 재개는 오너가 정함 | 오너 할 일 | [#50](https://github.com/bingoring/forin/pull/50) · [#51](https://github.com/bingoring/forin/pull/51) · [#52](https://github.com/bingoring/forin/pull/52) · [#54](https://github.com/bingoring/forin/pull/54) · [문서](02-construction/09-lesson-four-steps.md) |
| 2-10 | CI 보강 | AI_PROPOSED | 출시 | 결과 검토: 중간 PR(scripts/check), 검수 「확인 필요」, 둘째 PR은 오너가 머지 | 오너 할 일 | [#55](https://github.com/bingoring/forin/pull/55) |
| R-1 | 독립 코드 리뷰: 맵 엔진 🔍 | MERGED | | | | [문서](0R-review/01-independent-review.md) |
| R-2 | 독립 코드 리뷰: 런타임·성장 🔍 | MERGED | | | | [문서](0R-review/02-independent-review.md) |
| 3-1 | Deployment | IN_PROGRESS | 출시 | 구현: iOS TestFlight 내부 배포, Android 미착수 | 오너 할 일 | [문서](03-operations/01-deployment.md) |
| 3-2 | Monitoring | PENDING | 출시 | | 오너 할 일 | |

## 오너 할 일

- [ ] Google Play 개발자 계정 신원확인 (막음: 3-1)
- [ ] Google Play 서비스 계정 키 발급 (막음: 3-1)
- [ ] 3-2 자동 대기: Monitoring(Operations) 시작 여부 (막음: 3-2)
- [ ] 2-10 자동 대기: 첫 PR(#55, scripts/check) 머지 여부 (막음: 2-10)
- [ ] 2-10 질문: 비밀 정보 스캔을 전체 이력으로 넓힐지(기본값은 PR의 커밋만)
- [ ] 2-10 질문: 운영 배포 워크플로에 출시 확인(release-guard)을 연결할지
- [ ] 2-10 질문: deployConfig 테스트의 검사 대상에서 `.claude`를 뺄지(지금은 메인 체크아웃에서 실패)
- [ ] 2-9 OR 묶음 15 재개 지시 (막음: 2-9)
- [ ] 2-9 질문: 척추마취 5.1·5.4의 한국어를 19.2처럼 「뽑다」로 맞출지
- [ ] 콘텐츠 배포 묶음(ICU 4~9·OR 1~14) staging 시드→승격→prod 시드 승인
- [ ] 검수 회고: 2026-12-01부터 결과 검토 10건 또는 3주 뒤
