# 05. toy-project · upkeep · troubleshooting 구조 및 파일 역할 맵

- **작성일**: `2026-11-22`
- **상위 인덱스**: [`../README.md`](../README.md)
- **대상 저장소 (100% Read-Only)**:
  1. [`toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws)
  2. [`upkeep`](file:///Users/coralstay/githubs/upkeep)
  3. [`troubleshooting`](file:///Users/coralstay/githubs/troubleshooting)
- **전수 조사 범위 및 제외 기준**:
  - 모든 3개 저장소의 **Git 추적 소스·설정·Terraform·k8s·스크립트·런북·테스트·문서·백로그 말단 파일 100% 전수**와, `upkeep`의 로컬 전용 민감 패턴 정의 파일([`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh), 내용은 보안상 마스킹하고 인터페이스·입출력만 기술)을 포함해 **총 152개 디렉터리, 822개 말단 파일**을 최하단까지 누락 없이 매핑했습니다.
  - 빌드·캐시·생성 산출물만 제외했습니다: `.git/`, `node_modules/`, `.next/`, `out/`, `coverage/`, `build/`, `.gradle/`, `.terraform/`, 모듈 로컬 `.terraform.lock.hcl`, `.opensource/`, `.ruff_cache/`, `__pycache__/`, `frontend/.scannerwork/`, `frontend/e2e/artifacts/`, `frontend/next-env.d.ts`, `frontend/tsconfig.tsbuildinfo`, `.todo/`, `backlog.log`.

---

## 0. 3개 저장소 한눈에 보기

| # | 저장소 | 경로 (Read-Only) | 브랜치 / 최신 커밋 | 성격 및 핵심 역할 | 핵심 기술 스택 | 디렉터리 / 매핑 파일 수 | 특이사항 |
| :-: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | `react-next-spring-postgresql-terraform-aws` | [`toy-project/react-next-spring-postgresql-terraform-aws`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws) | `task/TASK-68`<br>`0257997` (`2026-11-21`) | 7종 인증(LOCAL·소셜 4종·Cognito·휴대폰 OTP)·게시판·이미지 첨부·관리자·보안·관측·비용·품질 게이트까지 갖춘 풀스택 모노레포 + AWS(레거시 `main` + 신규 `platform`) Terraform IaC + Rocky VM/k3d/SonarQube 운영 자동화 | Java 25, Spring Boot 4.1.1, PostgreSQL 18, Flyway, Next.js 16.4.3, React 19, TypeScript, Tailwind/shadcn, Vitest, Playwright, Terraform ≥1.10, AWS, k3d/k3s, Podman, Infracost, SonarQube, Graphviz | 137 / 759 *(추적 759, 미추적 0)* | `TASK-68`(source-header 적용) 진행 중, `TASK-66`(Infracost) 진행 중; AWS 배포 스택이 레거시 `infra/main`에서 관리형 미사용 단일 스팟 k3s 노드 `infra/platform`으로 전환 설계됨(`decision-11`) |
| 2 | `upkeep` | [`upkeep`](file:///Users/coralstay/githubs/upkeep) | `task/TASK-8`<br>`9b1f6ac` (`2026-11-22`) | `~/githubs` 전 저장소 운영·유지보수 허브(Private 전용): Secure Enclave 신원·키 적용, 보관 조직(`coralstay-archive`) 이전·재초기화 스크립트, Claude 설정 아카이브, Secretive 쇼트 리드 런북, 운영 마찰(`friction`) 백로그 | POSIX sh, Python 3, C(재조립 데모), `gh` CLI, OpenSSH/Secretive, gitleaks, pytest | 12 / 52 *(추적 51 + gitignored `local/patterns.sh` 1)* | **Private 전용(공개 금지)**; `TASK-8`(미병합 `task/TASK-1` 병합 및 카드 정리) PR 완료 상태, `TASK-2·3·4`는 사람 서명 `Manual-Verified` 게이트 대기; `local/patterns.sh`에 민감 패턴 정규식 분리 보관 |
| 3 | `troubleshooting` | [`troubleshooting`](file:///Users/coralstay/githubs/troubleshooting) | `main`<br>`d6b01cb` (`2026-11-12`) | 실전 장애의 근본 원인 추적·재현·검증 아카이브(`troubleshooting-N.md` + `troubleshooting-N/` 코드 쌍). 현재 1호 사건: Secretive 4.0.0 SSH 에이전트 `SOCK_STREAM` 쇼트 리드 결함 분석 및 C 프레임 재조립 릴레이 검증 | Markdown(Mermaid), Python 3 stdlib, C(POSIX `AF_UNIX`/`pthread`), OpenSSH `ssh-keygen`/`ssh-agent` | 3 / 11 *(추적 11, 미추적 0)* | 워킹 트리에 `troubleshooting-1.md` 1줄 미커밋 수정 존재(`written` → `drafted ... (not posted)`); `upkeep/runbooks/secretive-short-read/`의 심화·정제판이며 `source-header` 헤더+본문 노트 표식 적용 완료(`TASK-1`) |

### 저장소 간 연계 관계
- **`upkeep` ↔ `troubleshooting`**: `upkeep/runbooks/secretive-short-read/`에서 발견·분석한 Secretive 4.0.0 쇼트 리드 결함(`DRAFT-17`)을 독립 리포트와 C 재조립 릴레이 내장 재현기로 정제한 저장소가 `troubleshooting`(`troubleshooting-1.md`, `troubleshooting-1/`)입니다.
- **`upkeep` ↔ `toy-project`**: `upkeep/scripts/reinit.sh`의 재초기화 대상 목록에 `toy-project/react-next-spring-postgresql-terraform-aws`가 포함되며, `upkeep/backlog/drafts/draft-14`에서 발견된 `scripts/_vm.sh`의 `UseKeychain` 소실·무암호 키 생성 문제가 `toy-project`의 `DRAFT-24` → `TASK-69 AC #5`로 흡수 해결되었습니다.

---

## 1. `toy-project/react-next-spring-postgresql-terraform-aws`

### 1.1 개요
- **목적**: 실제 운영 수준의 예외 처리·보안·동시성·배포 자동화·비용/품질 게이트를 End-to-End로 구현한 게시판 풀스택 모노레포.
- **애플리케이션 계층**:
  - **백엔드** ([`backend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend)): Java 25 + Spring Boot 4.1.1 + PostgreSQL 18 + Flyway(V1~V16). 컨텍스트 경로 `/api` 아래 단일 `SecurityFilterChain`에서 `Authorization: Bearer`(HS256 자체 서명 JWT)와 Spring Session JDBC 쿠키(`SESSION` + `XSRF-TOKEN` CSRF)를 분기 처리합니다(`decision-5`). 7종 로그인 수단(`LOCAL`, `GOOGLE`, `GITHUB`, `NAVER`, `KAKAO`, `COGNITO`, `PHONE` OTP)을 `users` 1:N `user_identities`로 통합하고(`decision-4`), 재활용 번호 보호를 위한 제한 세션(`stepUpRequired`), DB 슬라이딩 창 레이트리밋, S3/MinIO presigned PUT 이미지 업로드, ShedLock 분산 스케줄러, 관리자 감사 로그를 제공합니다.
  - **프론트엔드** ([`frontend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend)): Next.js 16.4.3 정적 export(`output: 'export'`, `trailingSlash: true`) + React 19 + TanStack Query v5 + Tailwind v4 + shadcn/Base UI. 동적 라우트 대신 쿼리 파라미터(`/posts/view/?id=…`, `/posts/edit/?id=…`)를 쓰며(`decision-10`), `next dev`에서만 `/api/*`를 백엔드로 프록시합니다. 세션 만료 시 `sessionStorage` 초안 자동 보존, 낙관적 좋아요 롤백, 오프라인/35초 쓰기 타임아웃 처리, 오픈 리다이렉트 방어(`safeNext`), Vitest(MSW) + Playwright E2E를 완비합니다.
- **인프라·로컬 플랫폼·운영 계층**:
  - **Terraform** ([`infra/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra)): `bootstrap`(S3 state + native lockfile), `main`(레거시: EC2 `t4g.small` Compose + EBS/DLM + CloudFront 단일 오리진 + S3 web/uploads + Cognito + OIDC CI), `platform`(신규 `decision-11`: 관리형 미사용, Rocky 9.8 `t4g.large` 스팟 k3s 단일 노드 + gp3 데이터 볼륨 + 선택 HAProxy LB + AWS Budgets).
  - **로컬 실행 및 검증** ([`deploy/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy), [`scripts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts), [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile)): macOS에서 Docker를 제거하고 UTM Rocky 9.8 VM(`board-rocky9.8`) + Podman으로 통일(`TASK-64`, `TASK-69`). 8GB 머신 메모리 규율(`deploy/k8s/budgets.txt`)에 따라 k3d·Testcontainers·SonarQube의 동시 기동을 스크립트 사전 검사로 차단합니다.

### 1.2 전체 디렉터리 트리 (137개 디렉터리 · 759개 말단 파일 전수)

```text
react-next-spring-postgresql-terraform-aws/
├── .claude-code-agile-hooks.json
├── .github/
│   └── workflows/
│       ├── ci.yml
│       ├── cost.yml
│       ├── deploy.yml
│       └── sonar.yml
├── .gitignore
├── .gitleaksignore
├── .sonarlint/
│   ├── connectedMode.json
│   └── frontend.json
├── .tool-versions
├── LICENSE
├── Makefile
├── README.md
├── backend/
│   ├── .dockerignore
│   ├── .gitattributes
│   ├── Dockerfile
│   ├── build.gradle.kts
│   ├── gradle/
│   │   └── wrapper/
│   │       ├── gradle-wrapper.jar
│   │       └── gradle-wrapper.properties
│   ├── gradlew
│   ├── gradlew.bat
│   ├── settings.gradle.kts
│   └── src/
│       ├── main/
│       │   ├── java/
│       │   │   └── com/
│       │   │       └── example/
│       │   │           └── board/
│       │   │               ├── BoardApplication.java
│       │   │               ├── admin/
│       │   │               │   ├── AdminAction.java
│       │   │               │   ├── AdminActionController.java
│       │   │               │   ├── AdminActionRepository.java
│       │   │               │   ├── AdminAudit.java
│       │   │               │   ├── AdminCategoryController.java
│       │   │               │   ├── AdminCategoryRequests.java
│       │   │               │   ├── AdminCategoryService.java
│       │   │               │   ├── AdminPostController.java
│       │   │               │   ├── AdminPostService.java
│       │   │               │   ├── AdminRequests.java
│       │   │               │   ├── AdminUserController.java
│       │   │               │   └── AdminUserService.java
│       │   │               ├── attachment/
│       │   │               │   ├── Attachment.java
│       │   │               │   ├── AttachmentController.java
│       │   │               │   ├── AttachmentRepository.java
│       │   │               │   ├── AttachmentRequests.java
│       │   │               │   ├── AttachmentResponses.java
│       │   │               │   ├── AttachmentService.java
│       │   │               │   ├── AttachmentStatus.java
│       │   │               │   ├── CleanupBudget.java
│       │   │               │   ├── DisabledUploadStorage.java
│       │   │               │   ├── ImageTypes.java
│       │   │               │   ├── OrphanAttachmentCleanup.java
│       │   │               │   ├── PendingAttachmentCleanup.java
│       │   │               │   ├── S3UploadStorage.java
│       │   │               │   ├── StorageUnavailableException.java
│       │   │               │   ├── UploadConfiguration.java
│       │   │               │   ├── UploadProperties.java
│       │   │               │   └── UploadStorage.java
│       │   │               ├── auth/
│       │   │               │   ├── AuthController.java
│       │   │               │   ├── AuthErrors.java
│       │   │               │   ├── AuthRateLimits.java
│       │   │               │   ├── AuthUser.java
│       │   │               │   ├── AuthUserAuthentication.java
│       │   │               │   ├── CsrfController.java
│       │   │               │   ├── SessionLogin.java
│       │   │               │   ├── StepUpController.java
│       │   │               │   ├── StepUpLocalRequest.java
│       │   │               │   ├── UserSessions.java
│       │   │               │   ├── UserSummary.java
│       │   │               │   ├── identity/
│       │   │               │   │   ├── IdentityController.java
│       │   │               │   │   ├── IdentityInUseException.java
│       │   │               │   │   ├── IdentityResolver.java
│       │   │               │   │   ├── IdentityResponse.java
│       │   │               │   │   ├── IdentityService.java
│       │   │               │   │   └── Nicknames.java
│       │   │               │   ├── jwt/
│       │   │               │   │   ├── JwtProperties.java
│       │   │               │   │   └── JwtTokenService.java
│       │   │               │   ├── local/
│       │   │               │   │   ├── AdminBootstrap.java
│       │   │               │   │   ├── Emails.java
│       │   │               │   │   ├── LocalAccountService.java
│       │   │               │   │   ├── LocalCredential.java
│       │   │               │   │   ├── LocalCredentialRepository.java
│       │   │               │   │   ├── LoginRequest.java
│       │   │               │   │   ├── PasswordPolicy.java
│       │   │               │   │   └── SignupRequest.java
│       │   │               │   ├── oauth/
│       │   │               │   │   ├── CognitoUserInfoMapper.java
│       │   │               │   │   ├── GitHubUserInfoMapper.java
│       │   │               │   │   ├── GoogleUserInfoMapper.java
│       │   │               │   │   ├── KakaoUserInfoMapper.java
│       │   │               │   │   ├── LinkAwareAuthorizationRequestResolver.java
│       │   │               │   │   ├── LinkIntent.java
│       │   │               │   │   ├── NaverUserInfoMapper.java
│       │   │               │   │   ├── OAuth2ClientRegistrations.java
│       │   │               │   │   ├── OAuth2HttpClients.java
│       │   │               │   │   ├── OAuth2HttpProperties.java
│       │   │               │   │   ├── OAuth2LoginConfig.java
│       │   │               │   │   ├── OAuth2LoginCustomizer.java
│       │   │               │   │   ├── OAuth2LoginFailureHandler.java
│       │   │               │   │   ├── OAuth2LoginSuccessHandler.java
│       │   │               │   │   ├── OAuth2Logs.java
│       │   │               │   │   ├── OAuth2Properties.java
│       │   │               │   │   ├── OAuth2Redirects.java
│       │   │               │   │   ├── OAuth2UserInfo.java
│       │   │               │   │   ├── OAuth2UserInfoMapper.java
│       │   │               │   │   └── PublicUrls.java
│       │   │               │   ├── phone/
│       │   │               │   │   ├── OtpChallenge.java
│       │   │               │   │   ├── OtpChallengeRepository.java
│       │   │               │   │   ├── OtpChallengeResponse.java
│       │   │               │   │   ├── OtpCodes.java
│       │   │               │   │   ├── OtpProperties.java
│       │   │               │   │   ├── OtpRateLimiter.java
│       │   │               │   │   ├── PhoneAuthController.java
│       │   │               │   │   ├── PhoneIdentityService.java
│       │   │               │   │   ├── PhoneOtpRequest.java
│       │   │               │   │   ├── PhoneOtpService.java
│       │   │               │   │   └── PhoneVerifyRequest.java
│       │   │               │   └── token/
│       │   │               │       ├── RefreshRequest.java
│       │   │               │       ├── RefreshToken.java
│       │   │               │       ├── RefreshTokenRepository.java
│       │   │               │       ├── TokenResponse.java
│       │   │               │       └── TokenService.java
│       │   │               ├── category/
│       │   │               │   ├── Category.java
│       │   │               │   ├── CategoryController.java
│       │   │               │   └── CategoryRepository.java
│       │   │               ├── comment/
│       │   │               │   ├── Comment.java
│       │   │               │   ├── CommentController.java
│       │   │               │   ├── CommentRepository.java
│       │   │               │   ├── CommentRequest.java
│       │   │               │   ├── CommentResponse.java
│       │   │               │   └── CommentService.java
│       │   │               ├── common/
│       │   │               │   ├── ApiErrorController.java
│       │   │               │   ├── ApiErrors.java
│       │   │               │   ├── ApiException.java
│       │   │               │   ├── ApiExceptionHandler.java
│       │   │               │   ├── ClockConfiguration.java
│       │   │               │   ├── ClockEntityListener.java
│       │   │               │   ├── ControlCharacters.java
│       │   │               │   ├── DbErrors.java
│       │   │               │   ├── DbFailureFilter.java
│       │   │               │   ├── DbSessionTimeoutOverride.java
│       │   │               │   ├── FilterConfiguration.java
│       │   │               │   ├── InputIntegrityConfiguration.java
│       │   │               │   ├── MigrationDataSourceConfiguration.java
│       │   │               │   ├── MigrationJob.java
│       │   │               │   ├── PageResponse.java
│       │   │               │   ├── Paging.java
│       │   │               │   ├── ParameterConfiguration.java
│       │   │               │   ├── PgTrgmFailureAnalyzer.java
│       │   │               │   ├── RateLimitProperties.java
│       │   │               │   ├── RateLimitedException.java
│       │   │               │   ├── RateLimiter.java
│       │   │               │   ├── RequestBodyLimitFilter.java
│       │   │               │   ├── SchedulingConfiguration.java
│       │   │               │   ├── SqlErrors.java
│       │   │               │   └── Timestamped.java
│       │   │               ├── post/
│       │   │               │   ├── Post.java
│       │   │               │   ├── PostController.java
│       │   │               │   ├── PostLikeController.java
│       │   │               │   ├── PostLikeService.java
│       │   │               │   ├── PostQuery.java
│       │   │               │   ├── PostRepository.java
│       │   │               │   ├── PostRequests.java
│       │   │               │   ├── PostResponses.java
│       │   │               │   ├── PostSearchDocument.java
│       │   │               │   ├── PostService.java
│       │   │               │   ├── PostSort.java
│       │   │               │   ├── PostSpecifications.java
│       │   │               │   ├── PostViewService.java
│       │   │               │   ├── SearchFunctions.java
│       │   │               │   └── ViewerKeys.java
│       │   │               ├── retention/
│       │   │               │   ├── RetentionCleanup.java
│       │   │               │   └── RetentionProperties.java
│       │   │               ├── security/
│       │   │               │   ├── BearerRequests.java
│       │   │               │   ├── ClientIpResolver.java
│       │   │               │   ├── CorruptSessionFilter.java
│       │   │               │   ├── CurrentUserFilter.java
│       │   │               │   ├── JsonSecurityErrorHandler.java
│       │   │               │   ├── LenientBearerTokenResolver.java
│       │   │               │   ├── OwnedResource.java
│       │   │               │   ├── OwnershipChecker.java
│       │   │               │   ├── ProductionMode.java
│       │   │               │   ├── ProductionSafetyCheck.java
│       │   │               │   ├── SecurityConfig.java
│       │   │               │   ├── SessionLoginRecheckFilter.java
│       │   │               │   ├── SessionUnlessBearerSecurityContextRepository.java
│       │   │               │   ├── StepUpRequiredException.java
│       │   │               │   ├── StepUpRequiredWriteFilter.java
│       │   │               │   ├── SuspendedUserException.java
│       │   │               │   └── SuspendedUserWriteFilter.java
│       │   │               ├── sms/
│       │   │               │   ├── ConsoleSmsSender.java
│       │   │               │   ├── EndUserMessagingSmsSender.java
│       │   │               │   ├── InMemorySmsSender.java
│       │   │               │   ├── PhoneNumbers.java
│       │   │               │   ├── SmsConfiguration.java
│       │   │               │   ├── SmsDeliveryException.java
│       │   │               │   ├── SmsProperties.java
│       │   │               │   └── SmsSender.java
│       │   │               ├── tag/
│       │   │               │   ├── Tag.java
│       │   │               │   ├── TagController.java
│       │   │               │   ├── TagNames.java
│       │   │               │   ├── TagRepository.java
│       │   │               │   └── TagService.java
│       │   │               └── user/
│       │   │                   ├── AuthProvider.java
│       │   │                   ├── Role.java
│       │   │                   ├── User.java
│       │   │                   ├── UserIdentity.java
│       │   │                   ├── UserIdentityRepository.java
│       │   │                   ├── UserRepository.java
│       │   │                   └── UserStatus.java
│       │   └── resources/
│       │       ├── META-INF/
│       │       │   ├── services/
│       │       │   │   └── org.hibernate.boot.model.FunctionContributor
│       │       │   └── spring.factories
│       │       ├── application-k8s.properties
│       │       ├── application.properties
│       │       └── db/
│       │           └── migration/
│       │               ├── V10__admin_actions.sql
│       │               ├── V11__rate_limit_events.sql
│       │               ├── V12__post_version.sql
│       │               ├── V13__attachment_orphan_cleanup.sql
│       │               ├── V14__shedlock.sql
│       │               ├── V15__attachment_cleanup_start.sql
│       │               ├── V16__retention_cleanup_indexes.sql
│       │               ├── V1__baseline.sql
│       │               ├── V2__accounts_and_sessions.sql
│       │               ├── V3__otp_challenges.sql
│       │               ├── V4__refresh_token_step_up.sql
│       │               ├── V5__board.sql
│       │               ├── V6__comments_likes_views.sql
│       │               ├── V7__post_search.sql
│       │               ├── V8__post_search_trgm.sql
│       │               └── V9__attachments.sql
│       └── test/
│           └── java/
│               └── com/
│                   └── example/
│                       └── board/
│                           ├── BoardApplicationScaffoldTest.java
│                           ├── HealthEndpointTest.java
│                           ├── TestBoardApplication.java
│                           ├── TestcontainersConfiguration.java
│                           ├── admin/
│                           │   ├── AdminCategoryApiTest.java
│                           │   ├── AdminCategoryIntegrityTest.java
│                           │   ├── AdminCategorySortOrderTest.java
│                           │   ├── AdminPostApiTest.java
│                           │   ├── AdminRevokeSessionsTest.java
│                           │   ├── AdminSecurityMatrixTest.java
│                           │   ├── AdminSuspendSessionFailureTest.java
│                           │   └── AdminUserApiTest.java
│                           ├── attachment/
│                           │   ├── AttachmentCleanupMigrationTest.java
│                           │   ├── AttachmentConfirmTest.java
│                           │   ├── AttachmentExpiryRaceTest.java
│                           │   ├── AttachmentFlowTest.java
│                           │   ├── AttachmentPresignTest.java
│                           │   ├── AttachmentStorageFailureTest.java
│                           │   ├── CleanupBudgets.java
│                           │   ├── OrphanAttachmentCleanupRaceTest.java
│                           │   ├── OrphanAttachmentCleanupTest.java
│                           │   ├── PendingAttachmentCleanupTest.java
│                           │   ├── PostAttachmentTest.java
│                           │   ├── PresignQuotaTest.java
│                           │   ├── PresignTransactionTest.java
│                           │   ├── S3ClientTimeoutTest.java
│                           │   ├── StorageProbe.java
│                           │   └── UploadConfigurationTest.java
│                           ├── auth/
│                           │   ├── AdminBootstrapTest.java
│                           │   ├── AuthRateLimitTest.java
│                           │   ├── AuthRateLimitsTest.java
│                           │   ├── ExpiredBearerTest.java
│                           │   ├── LoginSuspensionRaceTest.java
│                           │   ├── LoginTest.java
│                           │   ├── LogoutTest.java
│                           │   ├── MeTest.java
│                           │   ├── RefreshTest.java
│                           │   ├── SignupTest.java
│                           │   ├── SuspendedSessionLoginFamilyTest.java
│                           │   ├── identity/
│                           │   │   ├── IdentitiesApiTest.java
│                           │   │   ├── IdentityLinkTest.java
│                           │   │   ├── IdentityResolverTest.java
│                           │   │   ├── KakaoAccountCreationTest.java
│                           │   │   └── NicknamesTest.java
│                           │   ├── jwt/
│                           │   │   └── JwtTokenServiceTest.java
│                           │   ├── local/
│                           │   │   └── LocalAccountServiceTest.java
│                           │   ├── oauth/
│                           │   │   ├── CognitoLoginTest.java
│                           │   │   ├── CognitoUserInfoMapperTest.java
│                           │   │   ├── KakaoUserInfoMapperTest.java
│                           │   │   ├── LinkIntentTest.java
│                           │   │   ├── NaverKakaoLoginTest.java
│                           │   │   ├── NaverUserInfoMapperTest.java
│                           │   │   ├── OAuth2CallbackFailureTest.java
│                           │   │   ├── OAuth2ClientRegistrationsTest.java
│                           │   │   ├── OAuth2FailureLogTest.java
│                           │   │   ├── OAuth2HttpClientsTest.java
│                           │   │   ├── OAuth2LoginSuccessHandlerFailureTest.java
│                           │   │   ├── OAuth2LoginTest.java
│                           │   │   ├── OAuth2ProviderFailureTest.java
│                           │   │   ├── OAuth2ProviderTimeoutTest.java
│                           │   │   └── OAuth2UserInfoMapperTest.java
│                           │   └── phone/
│                           │       ├── OtpChallengeLifecycleTest.java
│                           │       ├── OtpPropertiesTest.java
│                           │       ├── PhoneOtpRateLimitTest.java
│                           │       ├── PhoneOtpSendTest.java
│                           │       ├── PhoneSendRegionTest.java
│                           │       ├── PhoneStepUpTest.java
│                           │       ├── PhoneVerifyAttemptsTest.java
│                           │       ├── PhoneVerifyRecoveryTest.java
│                           │       ├── PhoneVerifySessionOrderTest.java
│                           │       └── PhoneVerifyTest.java
│                           ├── comment/
│                           │   └── CommentApiTest.java
│                           ├── common/
│                           │   ├── CaseInsensitiveEnumConverterTest.java
│                           │   ├── ClockBeanTest.java
│                           │   ├── ClockConfigurationTest.java
│                           │   ├── ClockUsageTest.java
│                           │   ├── DbErrorsTest.java
│                           │   ├── DbFailureTest.java
│                           │   ├── DbTimeoutDefaultsTest.java
│                           │   ├── ErrorContractTest.java
│                           │   ├── InputIntegrityTest.java
│                           │   ├── MigrationJobTest.java
│                           │   ├── PagingLimitTest.java
│                           │   ├── ParameterErrorTest.java
│                           │   ├── PgTrgmFailureAnalyzerTest.java
│                           │   ├── RequestBodyLimitTest.java
│                           │   ├── RequestBodyStrictnessTest.java
│                           │   ├── SchedulerLockTest.java
│                           │   ├── SqlErrorLogPrivacyTest.java
│                           │   └── ValidationMessageTest.java
│                           ├── post/
│                           │   ├── BoardSchemaTest.java
│                           │   ├── CategoryTagApiTest.java
│                           │   ├── PostConcurrentModificationTest.java
│                           │   ├── PostLikeTest.java
│                           │   ├── PostLikeVisibilityLockTest.java
│                           │   ├── PostPopularSortTest.java
│                           │   ├── PostReadTest.java
│                           │   ├── PostSearchSchemaTest.java
│                           │   ├── PostSearchTest.java
│                           │   ├── PostViewFailureTest.java
│                           │   ├── PostViewTest.java
│                           │   ├── PostWriteTest.java
│                           │   └── WriteRateLimitTest.java
│                           ├── retention/
│                           │   ├── RetentionCleanupTest.java
│                           │   ├── RetentionPropertiesTest.java
│                           │   └── TagCleanupRaceTest.java
│                           ├── security/
│                           │   ├── AuthorizationTest.java
│                           │   ├── BoardSecurityMatrixTest.java
│                           │   ├── ClientIpResolverTest.java
│                           │   ├── CorruptSessionTest.java
│                           │   ├── CsrfTest.java
│                           │   ├── InteractionSecurityMatrixTest.java
│                           │   ├── ProductionSafetyCheckTest.java
│                           │   ├── RoleFreshnessTest.java
│                           │   ├── SecurityChainTest.java
│                           │   ├── SecurityMatrixTest.java
│                           │   └── SessionLoginRecheckFilterTest.java
│                           ├── sms/
│                           │   ├── PhoneNumbersTest.java
│                           │   ├── SmsClientTimeoutTest.java
│                           │   └── SmsSenderTest.java
│                           ├── support/
│                           │   ├── Api.java
│                           │   ├── AuthClient.java
│                           │   ├── AuthFixtures.java
│                           │   ├── BoardFixtures.java
│                           │   ├── ErrorContractTestController.java
│                           │   ├── FailingDelete.java
│                           │   ├── FailingInsert.java
│                           │   ├── IntegrationTest.java
│                           │   ├── IntegrationTestSupportTest.java
│                           │   ├── MutableClock.java
│                           │   ├── OAuthFlow.java
│                           │   ├── OAuthProviderStub.java
│                           │   ├── Parallel.java
│                           │   ├── PhoneClient.java
│                           │   ├── ProtectedResourceTestController.java
│                           │   ├── RowLock.java
│                           │   ├── TestFixturesConfiguration.java
│                           │   └── UploadClient.java
│                           ├── tag/
│                           │   └── TagNamesTest.java
│                           └── user/
│                               └── AccountSchemaTest.java
├── backlog/
│   ├── archive/
│   │   ├── drafts/
│   │   │   ├── draft-17 - AWS-데이터-보호-볼륨·마운트·백업·복원.md
│   │   │   ├── draft-18 - AWS-배포-스크립트-견고성.md
│   │   │   ├── draft-19 - AWS-호스트-런타임-안정성.md
│   │   │   ├── draft-20 - AWS-모니터링·알림·로그.md
│   │   │   ├── draft-21 - AWS-CI-CD-견고성.md
│   │   │   ├── draft-22 - AWS-Terraform-운영-문서와-destroy-안전.md
│   │   │   ├── draft-24 - _vm.sh-ssh-설정-재생성-시-UseKeychain-유지-VM-키를-암호-없이-만들지-않기.md
│   │   │   └── draft-24 - npm-audit-남은-취약점-정리shadcn·zod·undici·body-parser·fast-uri·ip-address.md
│   │   └── tasks/
│   │       └── task-59 - 검진센터-장애-주입-연습.md
│   ├── config.yml
│   ├── decisions/
│   │   ├── decision-1 - 백엔드-호스팅-EC2-1대-Docker-Compose-us-east-1.md
│   │   ├── decision-10 - 프론트-Next-static-export-Tailwind-shadcn-쿼리-파라미터-라우팅.md
│   │   ├── decision-11 - 실배포-인프라-관리형-미사용-·-스팟-노드-1대-·-LB·CloudFront-없음.md
│   │   ├── decision-2 - DB-EC2-내-PostgreSQL-컨테이너-별도-EBS-DLM-스냅샷.md
│   │   ├── decision-3 - 단일-오리진-CloudFront가-api-는-EC2-나머지는-S3로-라우팅.md
│   │   ├── decision-4 - 계정-모델-통합-계정-1개-로그인-수단-N개-user_identities.md
│   │   ├── decision-5 - 자격-발급-같은-엔드포인트에서-Bearer-헤더로-세션-JWT-분기.md
│   │   ├── decision-6 - Cognito는-OIDC-제공자-중-하나로-취급.md
│   │   ├── decision-7 - 휴대폰-OTP는-비밀번호-없는-로그인-수단.md
│   │   ├── decision-8 - 계정-연결은-로그인-상태에서만-명시적으로-자동-병합-금지.md
│   │   └── decision-9 - 도메인-우선-cloudfront.net-Route53ACM은-변수로-토글.md
│   ├── docs/
│   │   ├── doc-1-architecture-plan.md
│   │   ├── doc-2 - 예외-상황-전수-목록.md
│   │   ├── doc-3 - 보안-현황-조사-2026-10-24.md
│   │   └── doc-4 - 플랫폼-전환-결정-기록-2026-10-24.md
│   ├── drafts/
│   │   └── draft-23 - 시각-응답-정책-DB-확정-시각-반환-작성-응답에-시각-미포함-좋아요-최근-시각-표시.md
│   ├── tasks/
│   │   ├── task-1 - 리포-골격-로컬-개발환경.md
│   │   ├── task-10 - 게시판-검색.md
│   │   ├── task-11 - 첨부-S3-presigned-이미지-업로드.md
│   │   ├── task-12 - 관리자-API.md
│   │   ├── task-13 - 프론트-기반-인증-화면.md
│   │   ├── task-14 - 프론트-게시판-화면.md
│   │   ├── task-15 - 프론트-관리자-화면.md
│   │   ├── task-16 - Terraform-인프라.md
│   │   ├── task-17 - 배포-스크립트-GitHub-Actions.md
│   │   ├── task-18 - 첫-배포-외부-설정-문서.md
│   │   ├── task-19 - CI-녹색화-구버전-shellcheck-경고-수정-반영.md
│   │   ├── task-2 - 백엔드-기반-통합-계정-스키마-단일-보안-체인-인가-공통.md
│   │   ├── task-20 - 백엔드-오류-응답-계약-통일.md
│   │   ├── task-21 - 백엔드-운영-설정-fail-fast-보안-기본값.md
│   │   ├── task-22 - 백엔드-레이트리밋-확대.md
│   │   ├── task-23 - 백엔드-DB-타임아웃·잠금·동시성.md
│   │   ├── task-24 - 백엔드-인증-경계-정리.md
│   │   ├── task-25 - 백엔드-외부-호출-견고성OAuth·SMS·OTP.md
│   │   ├── task-26 - 백엔드-첨부-정합성.md
│   │   ├── task-27 - 백엔드-정리-작업과-관리·조회-견고성.md
│   │   ├── task-28 - 프론트-오픈-리다이렉트와-오류-메시지-매핑.md
│   │   ├── task-29 - 프론트-세션-만료·정지-시-입력-보존과-캐시-리셋.md
│   │   ├── task-3 - 인증-LOCAL-가입·로그인·로그아웃·me-JWT.md
│   │   ├── task-30 - 프론트-네트워크·오프라인·타임아웃.md
│   │   ├── task-31 - 프론트-편집기·업로드-견고성-PRG.md
│   │   ├── task-32 - 프론트-step-up·계정-화면-일관성.md
│   │   ├── task-33 - 프론트-목록·관리자-엣지-케이스와-좋아요-롤백.md
│   │   ├── task-34 - 프론트-오류-경계·404·접근성.md
│   │   ├── task-35 - 로컬-도구-정리테스트·E2E·Makefile.md
│   │   ├── task-36 - 플랫폼-k3d-로컬-플랫폼-부트스트랩.md
│   │   ├── task-37 - 플랫폼-프론트-Next-서버-분리.md
│   │   ├── task-38 - 보안-백엔드-하드닝-CORS·헤더·인증·세션·로그.md
│   │   ├── task-39 - 보안-프론트-하드닝-CSP·헤더·SSR-방어.md
│   │   ├── task-4 - 인증-OAuth2-Google·GitHub-계정-연결-해제.md
│   │   ├── task-40 - 보안-공급망·CI-보안.md
│   │   ├── task-41 - 플랫폼-GitOps-매니페스트-Argo-CD-core.md
│   │   ├── task-42 - 플랫폼-CI-CD-파이프라인.md
│   │   ├── task-43 - 플랫폼-관측성-Prometheus.md
│   │   ├── task-44 - 배포-카나리-Argo-Rollouts-Traefik.md
│   │   ├── task-45 - 배포-섀도우-Traefik-미러링.md
│   │   ├── task-46 - 프로토콜-이벤트-백본-outbox-Kafka.md
│   │   ├── task-47 - 프로토콜-gRPC-ConnectgRPC-Web.md
│   │   ├── task-48 - 프로토콜-GraphQL-JSON-RPC.md
│   │   ├── task-49 - 프로토콜-WebSocketSTOMP-SSE.md
│   │   ├── task-5 - 인증-Naver·Kakao-비표준-매퍼.md
│   │   ├── task-50 - 프로토콜-Webhook-MQTT.md
│   │   ├── task-51 - 보안-전체-보안-점검.md
│   │   ├── task-52 - AWS-k3s·자체-LB-배포와-CloudWatch나중-단계.md
│   │   ├── task-53 - 관측-eBPF-에이전트-기반-pod별-네트워크-건강-모니터.md
│   │   ├── task-54 - 관측-eBPF-런타임-보안-감시-모듈.md
│   │   ├── task-55 - 관측-eBPF-지연-프로파일러-모듈.md
│   │   ├── task-56 - 검진센터-기반-서비스-종합-건강-점검.md
│   │   ├── task-57 - 검진센터-자동-진단-스냅샷.md
│   │   ├── task-58 - 검진센터-인시던트-관리-런북.md
│   │   ├── task-6 - 인증-Cognito-OIDC.md
│   │   ├── task-60 - 운영-백업·복구·무중단.md
│   │   ├── task-61 - 운영-SLO·알림·런북.md
│   │   ├── task-62 - 운영-배포-안전장치.md
│   │   ├── task-63 - 운영-개인정보·법규.md
│   │   ├── task-64 - 플랫폼-Rocky-개발-VMUTM-Podman.md
│   │   ├── task-65 - AWS-플랫폼-Terraform-얼개-infra-platform.md
│   │   ├── task-66 - 비용-Infracost-로컬·CI.md
│   │   ├── task-67 - 품질-SonarQube·SonarQube-for-IDE-로컬·CI.md
│   │   ├── task-68 - source-header-적용-toy-project-react-next-spring-postgresql-terraform-aws.md
│   │   ├── task-69 - 플랫폼-개발-VM-이름에-서비스명·버전-명시-신원-검증.md
│   │   ├── task-7 - 인증-휴대폰-OTP-로그인.md
│   │   ├── task-8 - 게시판-글-CRUD-페이징-카테고리-태그.md
│   │   └── task-9 - 게시판-댓글-좋아요-조회수.md
│   └── work-order.md
├── deploy/
│   ├── dev-vm/
│   │   └── create-vm.applescript
│   ├── docker-compose.prod.yml
│   ├── k8s/
│   │   ├── base/
│   │   │   ├── kustomization.yaml
│   │   │   └── namespace.yaml
│   │   ├── budgets.txt
│   │   ├── k3d/
│   │   │   └── cluster.yaml
│   │   ├── profiles/
│   │   │   └── core/
│   │   │       ├── backend.yaml
│   │   │       ├── kustomization.yaml
│   │   │       ├── migrate-job.yaml
│   │   │       ├── minio.yaml
│   │   │       └── postgres.yaml
│   │   └── schemas/
│   │       ├── configmap-v1.json
│   │       ├── deployment-apps-v1.json
│   │       ├── ingress-networking-v1.json
│   │       ├── job-batch-v1.json
│   │       ├── namespace-v1.json
│   │       ├── service-v1.json
│   │       └── statefulset-apps-v1.json
│   ├── remote-deploy.sh
│   ├── render-env.sh
│   ├── rocky/
│   │   └── install.sh
│   ├── secrets.example.txt
│   └── sonar/
│       ├── compose.yaml
│       └── scanner/
│           └── Containerfile
├── diagrams/
│   ├── README.md
│   ├── architecture.dot
│   ├── auth-model.dot
│   ├── deploy-pipeline.dot
│   ├── platform-aws.dot
│   └── render-env.txt
├── docker-compose.yml
├── docs/
│   ├── api.md
│   ├── diagrams/
│   │   ├── architecture.svg
│   │   ├── auth-model.svg
│   │   ├── deploy-pipeline.svg
│   │   └── platform-aws.svg
│   ├── first-deploy.md
│   ├── frontend.md
│   ├── oauth-setup.md
│   ├── sms-setup.md
│   └── terraform-state.md
├── example.env
├── frontend/
│   ├── .gitignore
│   ├── AGENTS.md
│   ├── components.json
│   ├── e2e/
│   │   ├── docker-compose.e2e.yml
│   │   ├── helpers.ts
│   │   └── smoke.spec.ts
│   ├── eslint.config.mjs
│   ├── next.config.ts
│   ├── package-lock.json
│   ├── package.json
│   ├── playwright.config.ts
│   ├── sonar-project.properties
│   ├── src/
│   │   ├── app/
│   │   │   ├── account/
│   │   │   │   ├── account-view.tsx
│   │   │   │   ├── account.test.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── admin/
│   │   │   │   ├── admin-edges.test.tsx
│   │   │   │   ├── admin-guard.test.tsx
│   │   │   │   ├── admin-view.tsx
│   │   │   │   ├── admin.test.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── auth/
│   │   │   │   └── callback/
│   │   │   │       ├── callback-view.tsx
│   │   │   │       ├── callback.test.tsx
│   │   │   │       └── page.tsx
│   │   │   ├── error-pages.test.tsx
│   │   │   ├── error.tsx
│   │   │   ├── favicon.ico
│   │   │   ├── global-error.tsx
│   │   │   ├── globals.css
│   │   │   ├── layout.tsx
│   │   │   ├── login/
│   │   │   │   ├── login-view.tsx
│   │   │   │   ├── login.test.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── not-found.tsx
│   │   │   ├── page.test.tsx
│   │   │   ├── page.tsx
│   │   │   ├── post-list-edges.test.tsx
│   │   │   ├── post-list-view.tsx
│   │   │   ├── post-list.test.tsx
│   │   │   ├── posts/
│   │   │   │   ├── edit/
│   │   │   │   │   ├── page.tsx
│   │   │   │   │   └── post-edit-view.tsx
│   │   │   │   ├── editor-errors.test.tsx
│   │   │   │   ├── editor-uploads.test.tsx
│   │   │   │   ├── leave-guard.test.tsx
│   │   │   │   ├── mutation-timeout.test.tsx
│   │   │   │   ├── new/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── post-editor.test.tsx
│   │   │   │   ├── post-prg.test.tsx
│   │   │   │   ├── session-draft.test.tsx
│   │   │   │   └── view/
│   │   │   │       ├── like-rollback.test.tsx
│   │   │   │       ├── page.tsx
│   │   │   │       ├── post-detail-view.tsx
│   │   │   │       ├── post-detail.test.tsx
│   │   │   │       └── post-permissions.test.tsx
│   │   │   ├── refetch-error.test.tsx
│   │   │   └── signup/
│   │   │       ├── page.tsx
│   │   │       ├── signup-session.test.tsx
│   │   │       ├── signup-view.tsx
│   │   │       └── signup.test.tsx
│   │   ├── components/
│   │   │   ├── a11y-roles.test.tsx
│   │   │   ├── account-switch.test.tsx
│   │   │   ├── admin/
│   │   │   │   ├── actions-tab.tsx
│   │   │   │   ├── categories-tab.tsx
│   │   │   │   ├── confirm-dialog.tsx
│   │   │   │   ├── pager.tsx
│   │   │   │   ├── posts-tab.tsx
│   │   │   │   └── users-tab.tsx
│   │   │   ├── auth/
│   │   │   │   ├── form-error.tsx
│   │   │   │   ├── login-form.tsx
│   │   │   │   ├── phone-otp-form.tsx
│   │   │   │   └── social-buttons.tsx
│   │   │   ├── auth-shell.test.tsx
│   │   │   ├── board/
│   │   │   │   ├── api-error-alert.tsx
│   │   │   │   ├── comment-section.tsx
│   │   │   │   ├── comment-session.test.tsx
│   │   │   │   ├── post-actions.tsx
│   │   │   │   ├── post-editor.tsx
│   │   │   │   └── post-flags.tsx
│   │   │   ├── guards.tsx
│   │   │   ├── logout.test.tsx
│   │   │   ├── me-error.test.tsx
│   │   │   ├── offline-banner.tsx
│   │   │   ├── offline.test.tsx
│   │   │   ├── providers.tsx
│   │   │   ├── session-expired-banner.tsx
│   │   │   ├── session-expiry.test.tsx
│   │   │   ├── site-header.tsx
│   │   │   ├── step-up-banner.tsx
│   │   │   ├── step-up-notice.tsx
│   │   │   ├── step-up.test.tsx
│   │   │   └── ui/
│   │   │       ├── alert-dialog.tsx
│   │   │       ├── alert.tsx
│   │   │       ├── badge.tsx
│   │   │       ├── button.tsx
│   │   │       ├── card.tsx
│   │   │       ├── input.tsx
│   │   │       ├── label.tsx
│   │   │       ├── separator.tsx
│   │   │       ├── tabs.tsx
│   │   │       └── textarea.tsx
│   │   ├── hooks/
│   │   │   ├── use-countdown.ts
│   │   │   ├── use-current-path.ts
│   │   │   ├── use-draft-autosave.test.tsx
│   │   │   ├── use-draft-autosave.ts
│   │   │   └── use-leave-guard.ts
│   │   ├── lib/
│   │   │   ├── admin.ts
│   │   │   ├── api.test.ts
│   │   │   ├── api.ts
│   │   │   ├── auth.test.ts
│   │   │   ├── auth.ts
│   │   │   ├── board-query.test.ts
│   │   │   ├── board-query.ts
│   │   │   ├── board-validation.ts
│   │   │   ├── board.ts
│   │   │   ├── drafts.test.ts
│   │   │   ├── drafts.ts
│   │   │   ├── errors.test.ts
│   │   │   ├── errors.ts
│   │   │   ├── identities.ts
│   │   │   ├── providers.ts
│   │   │   ├── query.ts
│   │   │   ├── tags.test.ts
│   │   │   ├── tags.ts
│   │   │   ├── uploads.test.ts
│   │   │   ├── uploads.ts
│   │   │   ├── utils.ts
│   │   │   └── validation.ts
│   │   ├── next-config.test.ts
│   │   └── test/
│   │       ├── board.ts
│   │       ├── server.ts
│   │       ├── utils.tsx
│   │       └── xhr.ts
│   ├── tsconfig.json
│   ├── vitest.config.mts
│   └── vitest.setup.ts
├── infra/
│   ├── bootstrap/
│   │   ├── .terraform.lock.hcl
│   │   ├── README.md
│   │   ├── main.tf
│   │   ├── outputs.tf
│   │   ├── tests/
│   │   │   └── bootstrap.tftest.hcl
│   │   ├── variables.tf
│   │   └── versions.tf
│   ├── main/
│   │   ├── .terraform.lock.hcl
│   │   ├── backend.tf
│   │   ├── envs/
│   │   │   ├── prod.backend.hcl
│   │   │   └── prod.tfvars
│   │   ├── main.tf
│   │   ├── modules/
│   │   │   ├── backend_host/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── backend_host.tftest.hcl
│   │   │   │   ├── user_data.sh.tftpl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── ci_oidc/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── ci_oidc.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── cognito/
│   │   │   │   ├── README.md
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── cognito.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── dns_cert/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── dns_cert.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── frontend_cdn/
│   │   │   │   ├── functions/
│   │   │   │   │   └── index_rewrite.js
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── frontend_cdn.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   ├── network/
│   │   │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── network.tftest.hcl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   └── uploads/
│   │   │       ├── README.md
│   │   │       ├── main.tf
│   │   │       ├── outputs.tf
│   │   │       ├── tests/
│   │   │       │   └── uploads.tftest.hcl
│   │   │       ├── variables.tf
│   │   │       └── versions.tf
│   │   ├── outputs.tf
│   │   ├── providers.tf
│   │   ├── tests/
│   │   │   └── main.tftest.hcl
│   │   ├── variables.tf
│   │   └── versions.tf
│   └── platform/
│       ├── .terraform.lock.hcl
│       ├── backend.tf
│       ├── budgets.tf
│       ├── envs/
│       │   ├── prod.backend.hcl
│       │   └── prod.tfvars
│       ├── main.tf
│       ├── modules/
│       │   ├── k3s_node/
│       │   │   ├── files/
│       │   │   │   ├── data-volume.sh
│       │   │   │   └── node-ready.sh
│       │   │   ├── main.tf
│   │   │   │   ├── outputs.tf
│   │   │   │   ├── tests/
│   │   │   │   │   └── k3s_node.tftest.hcl
│   │   │   │   ├── user_data.sh.tftpl
│   │   │   │   ├── variables.tf
│   │   │   │   └── versions.tf
│   │   │   └── lb_node/
│   │   │       ├── main.tf
│   │   │       ├── outputs.tf
│   │   │       ├── tests/
│   │   │       │   └── lb_node.tftest.hcl
│   │   │       ├── user_data.sh.tftpl
│   │   │       ├── variables.tf
│   │   │       └── versions.tf
│   │   ├── outputs.tf
│   │   ├── providers.tf
│   │   ├── snapshots.tf
│   │   ├── tests/
│   │   │   └── platform.tftest.hcl
│   │   ├── variables.tf
│   │   └── versions.tf
├── infracost-usage-main.yml
├── infracost-usage.yml
├── infracost.yml
└── scripts/
    ├── _k3d.sh
    ├── _lib.sh
    ├── _proc.sh
    ├── _sonar.sh
    ├── _vm.sh
    ├── build-backend.sh
    ├── build-diagrams.py
    ├── ci/
    │   └── install-infracost.sh
    ├── cost-guard.sh
    ├── cost.sh
    ├── deploy-backend.sh
    ├── deploy-frontend.sh
    ├── e2e.sh
    ├── frontend-deps.sh
    ├── k3d.sh
    ├── k8s-validate.sh
    ├── local-env.sh
    ├── put-secrets.sh
    ├── sonar.sh
    ├── test/
    │   ├── cf_function_test.mjs
    │   ├── cost_test.sh
    │   ├── deploy_test.sh
    │   ├── fixtures/
    │   │   └── infracost/
    │   │       ├── breakdown-broken.json
    │   │       ├── breakdown-exact.json
    │   │       ├── breakdown-null.json
    │   │       ├── breakdown-over.json
    │   │       ├── breakdown-two-projects.json
    │   │       ├── breakdown-under.json
    │   │       └── diff-two-projects.json
    │   ├── k8s_test.sh
    │   ├── platform_test.sh
    │   ├── repo_test.sh
    │   ├── smoke_test.sh
    │   ├── sonar_test.sh
    │   ├── tools_test.sh
    │   └── vm_test.sh
    ├── test-integration.sh
    ├── test.sh
    ├── tf-outputs.sh
    └── vm.sh
```

### 1.3 그룹별 디렉터리 · 말단 파일 역할 · 동작 · 입력 · 출력 맵

#### 1.3.1 루트 설정 · CI 워크플로 · SonarLint (18개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.claude-code-agile-hooks.json) | Agile 훅 정책 설정 | 커밋 전 `testCommand` 실행, `testFirst`(`sourceGlobs`/`testGlobs`) 강제, `humanSigners` 지정 | `claude-code-agile-hooks` 훅 실행 시 자동 로드 | 테스트 미통과·TDD 표식 누락 시 편집/커밋 차단 |
| [`.github/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github) · [`.github/workflows/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows) | GitHub Actions 워크플로 모음 | PR·브랜치 검증, 비용 추정, 코드 품질 게이트, `main` 운영 배포 파이프라인 정의 | GitHub 이벤트(`pull_request`, `push`, `workflow_dispatch`, `workflow_call`) | 체크 상태, PR 코멘트, ECR/EC2/S3/CloudFront 배포 |
| [`.github/workflows/ci.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/ci.yml) | 통합 CI 테스트 워크플로 | `ubuntu-24.04`에서 Java 25·Node 24·Terraform·도구 설치 후 `make test`(스크립트·k8s·TF·백엔드·프론트) 및 빌드 실행 | PR, 비-`main` push, `deploy.yml`의 `workflow_call` | 테스트 통과/실패 상태(취소 정책: `main` 제외 cancel-in-progress) |
| [`.github/workflows/cost.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/cost.yml) | PR 월 비용 추정·상한 게이트 | `infra/**`·`infracost*.yml` 변경 PR에서 `scripts/ci/install-infracost.sh` → `scripts/cost.sh diff` → `cost-guard.sh`($30 상한) 실행 후 PR 코멘트 게시 | `pull_request`(지정 경로 변경), secret `INFRACOST_API_KEY`(없으면 경고 후 스킵) | PR 월 비용 diff 코멘트, `$RUNNER_TEMP/cost` JSON, 상한 초과 시 실패 |
| [`.github/workflows/deploy.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/deploy.yml) | 운영 무중단 배포 파이프라인 | `ci.yml` 재사용 테스트 통과 후 `ubuntu-24.04-arm`에서 AWS OIDC(`main` 전용 trust) assume → `build-backend.sh` → `deploy-backend.sh` → `deploy-frontend.sh` 직렬 실행 | `main` push / `workflow_dispatch`, Repo Variables(`AWS_DEPLOY_ROLE_ARN`, `AWS_REGION`, `ECR_REPOSITORY_URL`, `WEB_BUCKET`, `DISTRIBUTION_ID`, `INSTANCE_ID`) | ARM64 ECR 이미지 push, SSM 원격 EC2 배포, S3 sync + CloudFront invalidation |
| [`.github/workflows/sonar.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.github/workflows/sonar.yml) | CI SonarQube 품질 게이트 | `postgres:18-alpine`·`sonarqube:26.10.0.133078-community`(다이제스트 고정) 서비스 컨테이너 기동 → `scripts/sonar.sh init` → `scan` 실행(secret 미사용, 실행마다 랜덤 암호/토큰 생성) | `pull_request` / `workflow_dispatch`, JaCoCo XML·Vitest lcov | 백엔드(`board-backend`)·프론트(`board-frontend`) 품질 게이트 통과/실패 |
| [`.gitignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.gitignore) | Git 추적 제외 규칙 | `.env*`, 인증서/키(`*.pem`, `*.jks`), Gradle/Next/Terraform/Sonar/E2E 산출물·`deploy/secrets.local.txt` 추적 차단(`gradle-wrapper.jar` 예외) | 워킹 트리 파일 경로 | Git 인덱스 제외 목록 |
| [`.gitleaksignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.gitleaksignore) | gitleaks 오탐 허용 목록 | 테스트 픽스처의 가짜 시크릿(`dev-only-insecure-*` 등) 11개 핑거프린트만 예외 등록(`TASK-68`) | `gitleaks` 스캔 시 참조 | 알려진 테스트 오탐 무시, 신규 실제 시크릿은 계속 차단 |
| [`.sonarlint/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.sonarlint) | SonarQube for IDE 연결 설정 | 로컬 IDE에서 VM SonarQube 서버(`http://localhost:9000`)와 프로젝트 바인딩 | SonarQube for IDE 플러그인 | IDE 실시간 규칙 동기화 |
| [`.sonarlint/connectedMode.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.sonarlint/connectedMode.json) | 백엔드 IDE 바인딩 | `sonarQubeUri: http://localhost:9000`, `projectKey: board-backend` 지정 | IDE(IntelliJ/VS Code) | 백엔드 서버 품질 프로파일 동기화 |
| [`.sonarlint/frontend.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.sonarlint/frontend.json) | 프론트 IDE 바인딩 | `sonarQubeUri: http://localhost:9000`, `projectKey: board-frontend` 지정 | IDE(프론트 워크스페이스) | 프론트 서버 품질 프로파일 동기화 |
| [`.tool-versions`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/.tool-versions) | 런타임·도구 버전 명세 | `java temurin-25.0.2+10.0.LTS`, `gradle 9.4.1`, `nodejs lts` 및 `@oss` 주석으로 terraform/kubeconform/k3d/infracost/podman/yq/shellcheck/actionlint 버전 고정 | asdf/mise 및 `dev-toolchain` 참조 | 일관된 로컬 도구 버전 매핑 |
| [`LICENSE`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/LICENSE) | 오픈소스 라이선스 전문 | GNU AGPL-3.0 전문 | 저장소 배포·이용자 | 법적 라이선스 조건(AGPL-3.0-only) |
| [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile) | 통합 작업 진입점(37개 타깃) | `LOCAL_ENV`(로컬 실행 타깃 한정 `.env` 로드) 규율 아래 테스트(`test`, `test-integration`, `e2e`), VM(`vm-*`), k3d(`k3d-*`), DB/스토리지(`dev-*`), 백엔드/프론트 빌드·실행, `diagrams`, `cost`/`cost-diff`, `sonar-*`, 배포(`deploy*`, `put-secrets`, `tf-outputs`, `smoke`) 오케스트레이션 | Make 타깃·명령줄 변수(`POSTGRES_PORT`, `PROFILES`, `DRY_RUN` 등)·`.env`(로컬 실행 타깃 한정) | 각 스크립트/Gradle/npm/Terraform 실행 결과 및 종료 코드 |
| [`README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/README.md) | 프로젝트 종합 가이드(833줄) | 아키텍처, 빠른 시작, Rocky VM·k3d 메모리 규율, SonarQube, 테스트·E2E, 다이어그램, 인증·인가, 인프라·비용 추정·배포·문제 해결 안내 | 독자·운영자·`build-diagrams.py`(`<!--dot:*-->` 마커) | 인라인 SVG 링크가 동기화된 최상위 문서 |
| [`docker-compose.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docker-compose.yml) | 로컬 개발 인프라 Compose | `postgres:18-alpine`(5432, `pgdata` 볼륨), Chainguard `minio`(9000/9001, CORS 허용, 다이제스트 고정), `minio-init`(버킷 `board-uploads` 생성 + `uploads/` 익명 읽기) 기동 | `POSTGRES_*`, `MINIO_ROOT_*`, 포트 환경변수 / `.env` | 로컬 PostgreSQL·S3 호환 MinIO 컨테이너 실행 |
| [`example.env`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/example.env) | 로컬 `.env` 템플릿(128줄) | PostgreSQL, DB 타임아웃, JWT/OTP 시크릿, OAuth 5종, SMS, MinIO 업로드, 레이트리밋, 보존 정리 환경변수 예시 및 기본값 문서화 | 개발자가 `.env`로 복사·수정 | `Makefile` 로컬 타깃 및 백엔드 환경변수 기준표 |
| [`infracost.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infracost.yml) | Infracost 멀티 프로젝트 설정 | `platform`(`infra/platform` + `envs/prod.tfvars` + `infracost-usage.yml`)과 비교용 레거시 `main`(`infra/main` + `infracost-usage-main.yml`) 정의 | `scripts/cost.sh`, `.github/workflows/cost.yml` | 두 스택별 월 비용 breakdown/diff 산출 |
| [`infracost-usage.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infracost-usage.yml) | `platform` 비용 사용량 가정 | `k3s_node` 스팟 보정 환산 시간(`monthly_hrs: 282`, `730 × 0.026 / 0.0672`) + `aws_data_transfer.us_east_1`(10GB/월) 정의 | Infracost CLI | 스팟 단가·아웃바운드 트래픽이 반영된 `platform` 월 비용 |
| [`infracost-usage-main.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infracost-usage-main.yml) | `main` 비용 사용량 가정 | 온디맨드 `t4g.small` 상시 가동(`monthly_hrs: 730`)만 정의(데이터 전송량 이중 계산 방지) | Infracost CLI | 레거시 `main` 스택 리소스 월 비용 |

#### 1.3.2 다이어그램 원본 및 운영 문서 (16개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`diagrams/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams) | Graphviz DOT 원본 보관 | `make diagrams`가 읽어 `docs/diagrams/*.svg`를 생성하는 원본 소스 및 렌더 환경 핀 보관 | `.dot` 편집, `build-diagrams.py` | `docs/diagrams/*.svg` 및 마크다운 `<!--dot:*-->` 치환 |
| [`diagrams/README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/README.md) | 다이어그램 작성·빌드 규칙 | DOT 원본과 SVG 생성물 분리, 센티넬 hex 색 치환, `--check` 검증 절차 설명 | 문서 편집자 | 다이어그램 유지보수 가이드 |
| [`diagrams/architecture.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/architecture.dot) | 레거시 AWS 아키텍처 DOT | 브라우저 → CloudFront(S3 web / EC2 `/api` / S3 `/uploads`) → EC2 Compose(Spring Boot + PostgreSQL) + Cognito/SMS/ECR/SSM/CloudWatch 관계 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/architecture.svg` |
| [`diagrams/auth-model.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/auth-model.dot) | 인증·계정 모델 DOT | `users` 1:N `user_identities`(7종 provider), `local_credentials`, `refresh_tokens`, 단일 보안 체인(Bearer JWT vs SESSION+CSRF) 흐름 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/auth-model.svg` |
| [`diagrams/deploy-pipeline.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/deploy-pipeline.dot) | 배포 파이프라인 DOT | 로컬 `make deploy`와 GHA `deploy.yml`의 공통 경로(ECR buildx arm64 → SSM `remote-deploy.sh` + 헬스 대기/롤백, 프론트 S3 sync + CF invalidation) 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/deploy-pipeline.svg` |
| [`diagrams/platform-aws.dot`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/platform-aws.dot) | 신규 플랫폼 AWS 설계 DOT | `decision-11` 구조(브라우저 → EIP → Rocky 9.8 `t4g.large` 스팟 k3s 노드 + Traefik 80/443 + gp3 `/data` DLM 스냅샷 + 선택 HAProxy `lb_node`) 정의 | `build-diagrams.py` + `dot` | `docs/diagrams/platform-aws.svg` |
| [`diagrams/render-env.txt`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/diagrams/render-env.txt) | SVG 바이트 비교 환경 핀 | `graphviz=16.1.0`, `os=Darwin` 기록 — 같은 환경에서는 바이트 동일 검사, 다른 환경에서는 구조·텍스트·색상 동치 검사로 자동 전환 | `build-diagrams.py --check` / `--env` | 크로스-OS false positive 없는 SVG 최신성 검증 |
| [`docs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs) | 상세 레퍼런스·런북 모음 | API/프론트 명세와 AWS 첫 배포·OAuth·SMS·Terraform state 운영 절차 문서 보관 | 개발자·운영자 | 단계별 운영 체크리스트 및 API/UI 계약 명세 |
| [`docs/api.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/api.md) | 백엔드 API 상세 레퍼런스(387줄) | 오류 계약(`{status,error,message,fields?}`), 레이트리밋, LOCAL·OTP·소셜 5종·계정 연결, 글·댓글·좋아요·조회수·검색·첨부·관리자·보존 정리 명세 | 개발자·프론트 연동 | `/api/**` 엔드포인트 요청/응답/상태코드 기준서 |
| [`docs/first-deploy.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/first-deploy.md) | AWS 첫 배포 런북(259줄) | 빈 AWS 계정(us-east-1)에서 bootstrap → tfvars → `infra/main` apply → EC2 SSM 확인 → `put-secrets` → `make deploy` → `pg_trgm` 확인 → 스모크 7단계 절차 | 운영자(AWS 자격 증명) | 검증 통과한 최초 운영 환경 |
| [`docs/frontend.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/frontend.md) | 프론트 화면·상태 규격(223줄) | 정적 export 라우트, 세션 만료·초안 보존, 네트워크/오프라인/타임아웃, 게시판·관리자 UI, step-up·오류 경계·접근성 규약 | 프론트 개발자·QA | UI 상태 전이 및 오류 처리 기준서 |
| [`docs/oauth-setup.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/oauth-setup.md) | 소셜 5종 콘솔 설정 가이드(163줄) | Google·GitHub·Naver·Kakao·Cognito 콜백 URL 등록, client id/secret 발급 및 `deploy/secrets.local.txt` → SSM 입력 체크리스트 | 운영자(외부 IdP 콘솔) | SSM에 저장되는 OAuth 자격 증명 |
| [`docs/sms-setup.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/sms-setup.md) | AWS End User Messaging SMS 가이드(117줄) | `pinpoint-sms-voice-v2` 샌드박스 시험, 한국(+82) 발신 경로, production access 해제, 지출 한도 설정 절차 | 운영자(AWS 콘솔/CLI) | 운영 SMS 발송 활성화(`SMS_PROVIDER=aws`) |
| [`docs/terraform-state.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/terraform-state.md) | Terraform state 운영 런북(116줄) | S3 native lockfile(`.tflock`) 고착 시 `force-unlock`, S3 버저닝 백업·복구, bootstrap 로컬 state 백업, `infra/platform` EBS 스냅샷 복원 절차 | 운영자(`terraform`, `aws`) | 안전한 state 잠금 해제 및 장애 복구 |
| [`docs/diagrams/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams) | 렌더된 SVG 아티팩트 디렉터리 | `make diagrams`가 생성한 라이트/다크 테마 대응 SVG 4종 저장 | `build-diagrams.py` | 마크다운 문서 임베딩용 정적 SVG |
| [`docs/diagrams/architecture.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/architecture.svg) | 아키텍처 SVG 생성물 | `diagrams/architecture.dot` 렌더 결과(센티넬 hex → CSS 변수 치환) | `diagrams/architecture.dot` | `README.md` 인라인 이미지 |
| [`docs/diagrams/auth-model.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/auth-model.svg) | 인증 모델 SVG 생성물 | `diagrams/auth-model.dot` 렌더 결과 | `diagrams/auth-model.dot` | 문서 인라인 이미지 |
| [`docs/diagrams/deploy-pipeline.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/deploy-pipeline.svg) | 배포 파이프라인 SVG 생성물 | `diagrams/deploy-pipeline.dot` 렌더 결과 | `diagrams/deploy-pipeline.dot` | 문서 인라인 이미지 |
| [`docs/diagrams/platform-aws.svg`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/docs/diagrams/platform-aws.svg) | 플랫폼 AWS SVG 생성물 | `diagrams/platform-aws.dot` 렌더 결과 | `diagrams/platform-aws.dot` | 문서 인라인 이미지 |

#### 1.3.3 배포 · 로컬 k8s · Rocky VM · SonarQube (`deploy/`, 24개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`deploy/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy) | 런타임·호스트·클러스터 배포 매니페스트 모음 | EC2 Compose 배포, Rocky VM 프로비저닝, 로컬 k3d/k8s 프로필, SonarQube 컨테이너 구성 보관 | 배포 스크립트(`scripts/*`), cloud-init, `kubectl` | 운영 EC2/로컬 VM/k3d/SonarQube 런타임 상태 |
| [`deploy/dev-vm/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/dev-vm) · [`deploy/dev-vm/create-vm.applescript`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/dev-vm/create-vm.applescript) | UTM AppleScript VM 생성기 | UTM Apple Virtualization 백엔드에 NAT(shared) 네트워크·raw 디스크·cloud-init `cidata` seed ISO를 복사 연결한 신규 VM 생성 | `argv`: `[vmName, memMiB, cpuCount, diskRawPath, seedIsoPath]` | 생성된 UTM VM ID(stdout) 및 UTM 앱 내 VM 등록 |
| [`deploy/docker-compose.prod.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/docker-compose.prod.yml) | 운영 EC2 Docker Compose 명세 | `db`(`postgres:18-alpine`, `log_error_verbosity=terse`, `/srv/pgdata` 바인드)와 `api`(ECR `IMAGE_TAG`, `app.env`, `awslogs` non-blocking) 구성 | 환경변수(`ECR_REPOSITORY_URL`, `IMAGE_TAG`, `AWS_REGION`, `LOG_GROUP`, `DEPLOY_DIR`, `DATA_DIR`), `app.env`, `db.env` | 운영 `db`+`api` 컨테이너 실행 및 CloudWatch 로그 스트림 |
| [`deploy/remote-deploy.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/remote-deploy.sh) | EC2 원격 배포·헬스체크·롤백 스크립트 | `render-env.sh` 실행 → ECR 로그인 → `compose pull && up -d` → `127.0.0.1:8080/api/actuator/health` `UP` 대기(240초) → 성공 시 `current_tag` 갱신·구 이미지 정리, 실패 시 로그 출력 후 `prev_tag`로 롤백 | 환경변수(`ECR_REPOSITORY_URL`, `IMAGE_TAG`, `AWS_REGION`, `DEPLOY_DIR`, `SSM_PARAMETER_PATH`, `HEALTH_*`), `docker-compose.prod.yml` | 기동 완료 및 `$DEPLOY_DIR/current_tag` 갱신(실패 시 롤백 후 exit ≠ 0) |
| [`deploy/render-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/render-env.sh) | SSM → Compose env 파일 변환기 | `aws ssm get-parameters-by-path --recursive --with-decryption` 조회 후 필수 키(`DB_PASSWORD`, `JWT_SECRET`, `OTP_HASH_KEY`) 검증, 따옴표 이스케이프 및 `PRODUCTION_MODE=true` 기본 주입으로 `app.env`/`db.env` 원자적 생성(`umask 077`, 권한 600) | 인자 `<ssm-path> <out-dir>`, `AWS_REGION`, EC2 인스턴스 IAM Role | `<out-dir>/app.env`, `<out-dir>/db.env`(권한 600) |
| [`deploy/secrets.example.txt`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/secrets.example.txt) | 운영 시크릿 입력 템플릿 | `put-secrets.sh` 입력용 `KEY=VALUE` 목록(`DB_PASSWORD`, `JWT_SECRET`, `OTP_HASH_KEY`, `ADMIN_EMAIL`, OAuth 4종, `SMS_*`) 예시 | 운영자가 `deploy/secrets.local.txt`로 복사해 작성 | `scripts/put-secrets.sh` 입력 파일 |
| [`deploy/rocky/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/rocky) · [`deploy/rocky/install.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/rocky/install.sh) | Rocky Linux 9 호스트 공통 프로비저닝(330줄) | 개발 VM(`--profile dev`)과 AWS EC2(`--profile server`) 공용 멱등 설치 스크립트. SELinux enforcing 강제 확인, Podman rootless 소켓+linger, 고정 버전+SHA-256 바이너리(kubectl/kubeconform/yq/Node 24/ShellCheck/actionlint/infracost/Java 25/clang·libbpf/terraform/graphviz), VirtioFS `/repo` 마운트(`container_file_t`), Sonar 커널 파라미터 설정 | CLI 플래그 `--profile server\|dev`, `--user <name>`, `--share-tag`, `--share-path` | 도구 설치 완료 상태, `/etc/fstab`·sysctl 설정, 설치 마커 파일 |
| [`deploy/k8s/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s) | 로컬 k3d/k8s 매니페스트·예산·스키마 루트 | 메모리 예산, 클러스터 구성, Kustomize `base`/`profiles/core`, 오프라인 JSON 스키마 보관 | `scripts/k3d.sh`, `scripts/k8s-validate.sh` | k3d 클러스터 및 `board` 네임스페이스 워크로드 |
| [`deploy/k8s/budgets.txt`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/budgets.txt) | 메모리 예산 단일 진실 원천(MiB) | `docker-min 4608`, `vm-min 4500`, `mac-free-min 512`, `sonar 2600`, `sonar-rss 2000`, `limit 3072`, `profile core 1600` 정의 | `_k3d.sh`, `_vm.sh`, `_sonar.sh`, `k8s_test.sh` | 사전 검사 임계치 및 프로필 한도 검증 기준 |
| [`deploy/k8s/base/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/base) · [`kustomization.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/base/kustomization.yaml) · [`namespace.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/base/namespace.yaml) | 공통 k8s 베이스(`board` 네임스페이스) | 프로필 삭제 시에도 PVC 보존을 위해 분리 적용하는 `Namespace/board`(`app.kubernetes.io/part-of: board`) Kustomization | `kubectl apply -k deploy/k8s/base` | 클러스터 내 `board` 네임스페이스 |
| [`deploy/k8s/k3d/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/k3d) · [`cluster.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/k3d/cluster.yaml) | k3d 클러스터 설정(`k3d.io/v1alpha5`) | 단일 서버(`servers:1, agents:0`), `rancher/k3s:v1.36.4-k3s1`, `127.0.0.1:80:80` LB→Traefik, 로컬 레지스트리 `registry.localhost:5001`, `--disable=metrics-server` | `k3d cluster create --config` | 로컬 k3d 클러스터 `board` + kubeconfig 컨텍스트 `k3d-board` |
| [`deploy/k8s/profiles/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles) · [`core/kustomization.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/kustomization.yaml) | `core` 프로필 Kustomization(예산 1600Mi) | 모든 리소스·Pod 템플릿에 `board.dev/profile: core` 라벨 부여, `board-backend-config` ConfigMap 생성(`PUBLIC_BASE_URL=http://board.localhost`, MinIO/SMS 설정), 4개 워크로드 조합 | `kubectl apply -k deploy/k8s/profiles/core`, Secret `board-env` | `board` 네임스페이스에 core 스택 전체 배포 |
| [`deploy/k8s/profiles/core/backend.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/backend.yaml) | 백엔드 Service·Deployment·Ingress | `Recreate` 전략(768Mi 한도, `-Xmx384m`), initContainer에서 `MigrationJob await` 대기 후 `k8s` 프로필 기동, Traefik Ingress(`board.localhost`) 노출 | 이미지 `k3d-registry.localhost:5001/board-backend:dev`, ConfigMap `board-backend-config`, Secret `board-env` | `Service/board-backend:8080`, `Deployment/board-backend`, `Ingress/board-backend` |
| [`deploy/k8s/profiles/core/migrate-job.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/migrate-job.yaml) | Flyway 마이그레이션 Job | Spring 없이 `com.example.board.common.MigrationJob migrate` 단독 실행(non-root 10001, `-Xmx128m`, `board.dev/rerun=true`) | Secret `board-env`(DB 접속 정보), 백엔드 이미지 내 `db/migration` | PostgreSQL 스키마 마이그레이션 완료 |
| [`deploy/k8s/profiles/core/minio.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/minio.yaml) | MinIO Service·StatefulSet·초기화 Job | Chainguard MinIO(256Mi, 9000/9001, PVC)와 `board-minio-init` Job(64Mi, `board-uploads` 버킷 생성 + `uploads/` 익명 읽기) 정의 | Secret `board-env`(`MINIO_ROOT_*`) | 클러스터 내 S3 호환 저장소 `http://board-minio:9000` |
| [`deploy/k8s/profiles/core/postgres.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/profiles/core/postgres.yaml) | PostgreSQL Service·StatefulSet | `postgres:18-alpine`(256Mi, `shared_buffers=64MB`, `max_connections=40`, PVC) 정의 | Secret `board-env`(`POSTGRES_*`) | 클러스터 내 DB `board-postgres:5432` |
| [`deploy/k8s/schemas/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas) (7개 JSON: [`configmap-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/configmap-v1.json), [`deployment-apps-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/deployment-apps-v1.json), [`ingress-networking-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/ingress-networking-v1.json), [`job-batch-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/job-batch-v1.json), [`namespace-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/namespace-v1.json), [`service-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/service-v1.json), [`statefulset-apps-v1.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/k8s/schemas/statefulset-apps-v1.json)) | 오프라인 k8s JSON 스키마 벤더 | `yannh/kubernetes-json-schema`(고정 SHA)에서 받은 7개 리소스 종류의 strict JSON Schema 저장 | `scripts/k8s-validate.sh` (`kubeconform -strict`) | 네트워크 없는 결정적 k8s 매니페스트 스키마 검증 결과 |
| [`deploy/sonar/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar) · [`compose.yaml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/compose.yaml) | 로컬 SonarQube Compose 명세 | `board-sonar` 프로젝트로 `postgres:18-alpine`(내부 네트워크 전용) + `sonarqube:26.10.0.133078-community`(다이제스트 고정, 힙 384m) 기동 | `scripts/sonar.sh up/down`, 볼륨 `sonar_db`/`sonarqube_data`/`sonarqube_logs` | VM 내 `http://<VM IP>:9000` SonarQube 서버 |
| [`deploy/sonar/scanner/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/scanner) · [`Containerfile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/deploy/sonar/scanner/Containerfile) | ARM64 호환 `sonar-scanner-cli` 이미지 | 멀티아키 `eclipse-temurin:21-jre-noble` + `node:24.22.1-bookworm-slim`(JS/TS 분석기용) + `sonar-scanner-cli-8.1.0.6389.jar`(SHA-256 고정) 빌드 | `podman build`/`docker build` (`ARG SCANNER_VERSION`), 런타임 `SONAR_HOST_URL`·`SONAR_TOKEN` | 프론트엔드 SonarQube 정적 분석 컨테이너 이미지 |

#### 1.3.4 자동화 · 검증 스크립트 및 픽스처 (`scripts/`, 40개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts) | 개발·테스트·VM·k3d·비용·품질·배포 스크립트 루트 | `Makefile`과 GitHub Actions가 공유하는 모든 실행·검증 스크립트 보관 | CLI 인자, 환경변수, `.env` | 빌드·테스트·배포·검증 결과 및 종료 코드 |
| [`scripts/_lib.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_lib.sh) | 배포 스크립트 공통 라이브러리 | `die`, `log`, `is_dry_run`, `quote_args`, `run`(`DRY_RUN=1` 시 `[dry-run]` 출력), `require_vars`, `resolve_image_tag`(dirty 트리 차단, `ALLOW_DIRTY=1` 예외) 제공 | `source`로 로드, `DRY_RUN`, `IMAGE_TAG`, `ALLOW_DIRTY` | 표준화된 로그·실행 래핑·이미지 태그 결정 |
| [`scripts/_proc.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_proc.sh) | 프로세스 그룹 수명주기 라이브러리 | `set -m`으로 자기 PGID에서 백그라운드 실행(`proc_start`), TERM→KILL 에스컬레이션 종료(`proc_stop`/`proc_stop_all`), `PGID\|시작시각` 파일 기록·PID 재사용 검증 후 정리(`proc_record`/`proc_stop_recorded`) | 명령·인자, 상태 파일 경로, `PROC_STOP_TIMEOUT`(10s) | `PROC_LAST`, `PROC_PIDS`, 고아 프로세스 없는 안전한 종료 |
| [`scripts/_vm.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_vm.sh) | Rocky 개발 VM 공통·프록시 라이브러리(625줄) | macOS 감지(`vm_on_mac`), UTM 상태/DHCP IP 조회, SSH 설정 생성(`~/.ssh/config.d/$VM_SSH_HOST`, `UseKeychain yes` 유지), 게스트 hostname 신원 검증(`vm_verify_identity`), 메모리 사전 검사(`vm_preflight`), macOS→VM rsync 동기화+락(`/tmp/board-repo-test.lock`)+SSH 원격 실행 프록시(`vm_proxy_if_mac`) | `VM_NAME`, `VM_SSH_HOST`, `VM_HOSTNAME`, `VM_MEMORY_MIB`, `deploy/k8s/budgets.txt`, `utmctl` | VM 신원·메모리 검증, SSH config 갱신, VM 내 명령 실행 종료 코드 전달 |
| [`scripts/_k3d.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_k3d.sh) | k3d 메모리·충돌 방어 라이브러리(133줄) | `budgets.txt` 파싱, Docker VM 메모리·Testcontainers·Sonar 충돌·프로필 합계 ≤ `limit`(3072Mi, `FORCE=1` 예외) 사전 검사(`k3d_preflight`), 테스트 시작 전 실행 중 k3d 자동 정지(`k3d_stop_if_running`), `kc`(`kubectl --context k3d-board`) 제공 | 프로필 목록, `FORCE`, `K3D_*`, `deploy/k8s/budgets.txt` | 메모리 초과·충돌 차단 또는 k3d 컨테이너 정지 |
| [`scripts/_sonar.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/_sonar.sh) | SonarQube 단독 모드·자격 관리 라이브러리(251줄) | k3s/k3d/Testcontainers/잠금/`MemAvailable < 2600Mi` 검사(`sonar_preflight`), 테스트 진입점용 차단(`sonar_refuse_if_running`), API `/api/system/status` UP 대기, 관리자 비밀번호 랜덤 교체 및 `GLOBAL_ANALYSIS_TOKEN` 발급(`~/.config/board-sonar` 권한 600 저장, CI 마스킹) | `SONAR_HOST_URL`, `SONAR_CONFIG_DIR`, `SONAR_TOKEN`, `/proc/meminfo`, `podman compose` | 안전한 로컬/CI 자격 파일 및 단독 모드 보장 |
| [`scripts/vm.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/vm.sh) | Rocky 개발 VM CLI | `create`(이미지 SHA-256·raw 변환·seed ISO·AppleScript·cloud-init 대기), `start`, `stop`(정상 종료 후 타임아웃 시 강제 종료), `status`(IP·메모리·OS/커널 버전 일치 검사), `ssh`, `ssh-config`, `preflight`, `run`, `on-mac` 제공 | 하위 명령 + 인자, `VM_*` 환경변수 | UTM VM 생성·제어·상태 보고·원격 실행 |
| [`scripts/k3d.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k3d.sh) | 로컬 k3d 플랫폼 CLI(251줄) | 모든 진입점에서 `k3d_preflight` 선행. `up`(이미지 빌드→클러스터 생성/시작→로컬 레지스트리 push→base/Secret/프로필 적용→Job/롤아웃 대기), `profile`(동적 프로필 전환·삭제), `smoke`(health UP 확인), `stop`, `down` | 하위 명령, `PROFILES`(기본 `core`), `SKIP_BUILD`, `POSTGRES_*`/`MINIO_*`/`JWT_SECRET`/`OTP_HASH_KEY` | 로컬 k8s 스택 기동·프로필 전환·스모크 검증·종료 |
| [`scripts/k8s-validate.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/k8s-validate.sh) | 오프라인 k8s 매니페스트 검증기 | `kubectl kustomize` 렌더 결과를 `deploy/k8s/schemas/` 기준 `kubeconform -strict`로 검증; `--update-schemas`로 고정 커밋 SHA에서 스키마 갱신 | 대상 디렉터리(기본 `base` + `profiles/*`) 또는 `--update-schemas` | 스키마 위반 시 exit ≠ 0, 갱신 시 `deploy/k8s/schemas/*.json` |
| [`scripts/sonar.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/sonar.sh) | SonarQube 로컬·CI 진입 CLI | `up`, `down [--purge]`, `status`, `init`(CI용 대기+암호/토큰 생성), `scan`(백엔드 `./gradlew -Pcoverage test jacocoTestReport sonar` + 프론트 vitest lcov + scanner 컨테이너, `qualitygate.wait=true`), `refuse-if-running` | 하위 명령, `SONAR_*`, `VM_SSH_HOST`(macOS 프록시) | SonarQube 기동·품질 게이트 분석 통과/실패 |
| [`scripts/local-env.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/local-env.sh) | `.env` 안전 export 변환기 | 지정된 `.env` 파일을 셸 문법으로 파싱하되 **이미 환경에 정의된 변수는 덮어쓰지 않고** 미정의 키만 `export KEY='...'` 형태로 출력(문법 오류 시 exit 1) | 파일 경로(기본 `.env`), 현재 환경변수 | `eval` 가능한 `export` 구문(stdout) |
| [`scripts/frontend-deps.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/frontend-deps.sh) | 프론트 의존성 lock 동기화기 | `package.json`+`package-lock.json` SHA-256을 `node_modules/.deps-stamp`와 대조해 불일치 시 원자적 `mkdir` 락(`.deps-lock`, stale PID 복구)을 잡고 `npm ci` 실행 후 스탬프 기록 | `FRONTEND_DIR`, `FRONTEND_DEPS_LOCK_TIMEOUT`(600s) | 최신화된 `frontend/node_modules` 및 `.deps-stamp` |
| [`scripts/build-diagrams.py`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-diagrams.py) | DOT → SVG 렌더·문서 동기화기(315줄) | `diagrams/*.dot`을 `dot -Tsvg`로 렌더하고 센티넬 hex를 CSS 라이트/다크 변수로 치환, `README.md`·`docs/*.md`의 `<!--dot:*-->` 블록 갱신; `--check`로 CI 최신성 검증(`render-env.txt` 기반 바이트/구조 비교), `--env`로 환경 출력 | CLI 플래그(`--check`, `--env`), `diagrams/*.dot`, `diagrams/render-env.txt` | `docs/diagrams/*.svg`, 문서 마커 갱신 또는 diff/exit 1 |
| [`scripts/build-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/build-backend.sh) | 백엔드 ARM64 ECR 빌드·푸시 | ECR 로그인 후 `docker buildx build --platform linux/arm64`로 `backend/Dockerfile` 빌드해 `<sha>` 및 `latest` 태그로 push | `AWS_REGION`, `ECR_REPOSITORY_URL`, 선택 `IMAGE_TAG`·`DRY_RUN`·`ALLOW_DIRTY` | ECR 이미지 `<sha>` + `latest` |
| [`scripts/deploy-backend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-backend.sh) | SSM 원격 백엔드 배포기 | `docker-compose.prod.yml`·`render-env.sh`·`remote-deploy.sh`를 base64 인라인해 `aws ssm send-command`(`AWS-RunShellScript`) 전송 후 `get-command-invocation` 폴링 | `AWS_REGION`, `ECR_REPOSITORY_URL`, `INSTANCE_ID`, 선택 `IMAGE_TAG`·`DEPLOY_DIR`·`SSM_PARAMETER_PATH`·`LOG_GROUP`·`DRY_RUN` | EC2 원격 stdout/stderr 출력 및 배포 성공/실패 코드 |
| [`scripts/deploy-frontend.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/deploy-frontend.sh) | 프론트 정적 S3/CF 배포기 | `npm ci && npm run build` → `_next/static` 먼저 sync(`max-age=31536000, immutable`, 삭제 없음) → 나머지 HTML/RSC sync(`no-cache` + `--delete`) → CloudFront `/*` invalidation | `AWS_REGION`, `WEB_BUCKET`, `DISTRIBUTION_ID`, 선택 `SKIP_BUILD`·`FRONTEND_OUT_DIR`·`DRY_RUN` | S3 객체 업로드 및 CloudFront 무효화 ID |
| [`scripts/put-secrets.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/put-secrets.sh) | SSM Parameter Store 시크릿 업로드 | `terraform output app_env` + `cognito_client_secret` + 입력 파일(`KEY=VALUE`)을 병합해 `<SSM_PARAMETER_PATH>/<KEY>`에 저장(민감 키는 SecureString, `--generate-missing` 시 필수 3키 32B hex 생성) | `[--generate-missing] [--no-terraform] <입력파일>`, `AWS_REGION`, `SSM_PARAMETER_PATH`, `TF_DIR` | SSM 파라미터 생성/갱신 및 처리 요약 |
| [`scripts/tf-outputs.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/tf-outputs.sh) | Terraform output → 배포 env 매핑기 | `infra/main`의 `terraform output -json`에서 필수 5개+선택 3개 출력을 CI 변수명(`AWS_REGION`, `ECR_REPOSITORY_URL`, `WEB_BUCKET`, `DISTRIBUTION_ID`, `INSTANCE_ID` 등)으로 export 또는 `-- <명령>` 래핑 실행 | `TF_DIR`(기본 `infra/main`), 선택 `-- <명령...>` | `export` 문 출력 또는 하위 명령 실행 결과 |
| [`scripts/cost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost.sh) | Infracost 월 비용 추정 진입점 | macOS면 VM 프록시. `breakdown [상한]`(표 출력 + `cost-guard.sh` 검사), `diff [ref]`(`git archive` 기준 ref와 diff JSON/표 생성). 키/CLI 미설치 시 경고 후 0 스킵 | `breakdown\|diff`, `INFRACOST_API_KEY`(또는 VM 설정), `COST_OUT_DIR` | 월 비용 표, `breakdown.json`/`base.json`/`diff.json`, 상한 검사 결과 |
| [`scripts/cost-guard.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/cost-guard.sh) | 월 비용 상한 검사기 | Infracost JSON의 전체 또는 `--project` 월 비용이 상한(인자 > `COST_LIMIT_USD` > 30 USD)을 초과하는지 판정 | `[--project <이름>] <JSON> [상한]` | 종료 코드 `0`(통과), `1`(상한 초과), `2`(형식/입력 오류) |
| [`scripts/e2e.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/e2e.sh) | Playwright E2E 스택 오케스트레이터(166줄) | k3d 정지 → 별도 Compose(`board-e2e`, 포트 55432/59000) 기동 → 백엔드 `bootJar` 실행(:18080, `SMS_PROVIDER=console`)·관리자 가입 후 재시작 승격 → `next dev`(:3100) 기동 → `npx playwright test` → 종료 시 `_proc.sh`로 프로세스 그룹·Compose 완전 정리(`E2E_KEEP` 지원) | `E2E_*` 포트/계정 환경변수, `frontend/e2e/smoke.spec.ts` | Playwright 테스트 결과 및 `frontend/e2e/artifacts/`(로그·리포트·스크린샷) |
| [`scripts/test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test.sh) | 통합 테스트 마스터 러너(81줄) | macOS면 VM 프록시(`VM_PROXY=0` 예외). Sonar 실행 거부 + k3d 정지 → `scripts/test/*` 9종(shellcheck·actionlint·가짜 CLI 테스트) → Terraform `fmt`/`init -backend=false`/`validate`/`test` → 백엔드 `./gradlew test` → 프론트 `vitest run` 순차 실행 | `VM_PROXY`, `REQUIRE_LINTERS`, `TF_PLUGIN_CACHE_DIR` | 전 계층 통합 테스트 합격/불합격 |
| [`scripts/test-integration.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test-integration.sh) | 백엔드 통합 테스트 러너 | macOS VM 프록시 + Sonar 차단 + k3d 정지 후 Testcontainers 기반 백엔드 통합 테스트 실행 | `VM_PROXY`, Gradle test 환경 | 통합 테스트 실행 결과 |
| [`scripts/ci/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/ci) · [`install-infracost.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/ci/install-infracost.sh) | CI용 Infracost 고정 버전 설치기 | `amd64`/`arm64`별 고정 버전·SHA-256 검증 후 지정 디렉터리에 `infracost` 바이너리 설치(동일 버전 존재 시 스킵) | `<설치 디렉터리>`, `INFRACOST_VERSION`/`INFRACOST_SHA256_*` | 검증된 `infracost` 실행 파일 |
| [`scripts/test/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test) | 셸·인프라·도구 오프라인 테스트 스위트 | 실제 AWS/Docker/UTM/Infracost API 없이 가짜 CLI·픽스처로 모든 운영 스크립트·규약을 검증 | `scripts/test.sh` 호출, `REQUIRE_LINTERS` | 스위트별 PASS/FAIL 리포트 |
| [`scripts/test/cf_function_test.mjs`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/cf_function_test.mjs) | CloudFront Function 단위 테스트 | `index_rewrite.js`를 Node에서 직접 로드해 `viewer-request`/`viewer-response` 리라이트, 404 상태 변환, `/api/*`·`/uploads/*` 패스스루, `PAGES` 배열과 `frontend/src/app/**/page.tsx` 1:1 일치 검증 | `index_rewrite.js`, `frontend/src/app` 디렉터리 트리 | Node assertion 통과/실패 |
| [`scripts/test/cost_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/cost_test.sh) | Infracost·비용 가드 오프라인 테스트(431줄) | 가짜 `curl`/`infracost`/`uname`과 `fixtures/infracost/*.json`으로 설치 SHA-256, `install.sh` 버전 동기화, 스팟 환산 시간 산식, `cost-guard.sh` 경계값, `cost.sh` breakdown/diff 동작 검증 | `fixtures/infracost/*.json`, 가짜 PATH | 비용 스크립트 검증 결과 |
| [`scripts/test/deploy_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/deploy_test.sh) | 배포 스크립트·워크플로 테스트(712줄) | `shellcheck`·`actionlint`, `DRY_RUN=1` 출력, 가짜 `aws`/`docker`/`terraform`/`curl`/`npm`으로 `build-backend`·`deploy-backend`·`remote-deploy`(롤백 포함)·`render-env`·`deploy-frontend`·`put-secrets`·`tf-outputs`·`smoke_test` 검증 | `scripts/*.sh`, `deploy/*.sh`, `.github/workflows/*.yml` | 배포 자동화 계약 검증 결과 |
| [`scripts/test/k8s_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/k8s_test.sh) | k8s 매니페스트·k3d 절차 테스트(756줄) | `k8s-validate.sh` 오프라인 검증, 모든 컨테이너 `requests`/`limits`·`budgets.txt` 합계 ≤ 예산 확인, 가짜 CLI로 `k3d.sh` 사전 검사(메모리·TC·Sonar·예산·`FORCE=1`) 및 자동 정지 검증 | `deploy/k8s/**`, `scripts/k3d.sh`, `scripts/_k3d.sh` | k8s/k3d 규율 검증 결과 |
| [`scripts/test/platform_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/platform_test.sh) | `infra/platform` 노드 스크립트 테스트(367줄) | 가짜 `blkid`/`mkfs.xfs`/`mount`/`systemctl`로 `data-volume.sh`(포맷·재실행·fstab·SELinux·가드)와 `node-ready.sh` 및 `B3` 금지 서비스 배제 검증 | `infra/platform/modules/k3s_node/files/*.sh`, `infra/platform/**` | 플랫폼 노드 부트스트랩 검증 결과 |
| [`scripts/test/repo_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/repo_test.sh) | 리포 골격·다이어그램·설정 테스트(203줄) | 필수 파일·Makefile 타깃·`build-diagrams.py --check`·`.tool-versions` 등 저장소 불변식 검증 | 리포 파일 구조, `diagrams/` | 골격 일관성 검증 결과 |
| [`scripts/test/smoke_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/smoke_test.sh) | 운영 배포 HTTP 스모크 테스트(95줄) | `SMOKE_BASE_URL` 대상으로 `/api/actuator/health`(200 UP), `/`(200 HTML + `no-cache`), 참조된 `/_next/static/*`(200 + `immutable`) 읽기 전용 검증(변수 없으면 SKIP) | `SMOKE_BASE_URL`, `SMOKE_TIMEOUT` | 항목별 OK/FAIL 또는 SKIP(exit 0) |
| [`scripts/test/sonar_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/sonar_test.sh) | SonarQube 스크립트·CI 동기화 테스트(760줄) | 가짜 `podman`/`curl`/`ssh`로 단독 모드 사전 검사, API 암호 교체·토큰 생성, `compose.yaml`↔`sonar.yml` 이미지 다이제스트 일치, `scan` 게이트 실패 처리 검증 | `scripts/sonar.sh`, `scripts/_sonar.sh`, `deploy/sonar/*`, `.github/workflows/sonar.yml` | Sonar 자동화 검증 결과 |
| [`scripts/test/tools_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/tools_test.sh) | 로컬 도구 규율 테스트(430줄) | `build-diagrams.py --check` 환경 핀/구조 비교, `_proc.sh` TERM→KILL 정리, `frontend-deps.sh` 해시·락, `local-env.sh`·`Makefile` env 격리 검증 | `scripts/build-diagrams.py`, `_proc.sh`, `frontend-deps.sh`, `local-env.sh`, `Makefile` | 로컬 도구 회귀 검증 결과 |
| [`scripts/test/vm_test.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/vm_test.sh) | Rocky VM·Podman·install.sh 테스트(1135줄) | 가짜 `utmctl`/`ssh`/`qemu-img`로 `vm.sh` create/start/stop/status/ssh·신원 검증(`TASK-69`)·`UseKeychain` 유지·`deploy/rocky/install.sh` 고정 SHA/SELinux/fstab 검증 | `scripts/vm.sh`, `_vm.sh`, `deploy/rocky/install.sh`, `deploy/dev-vm/create-vm.applescript` | VM 생명주기·보안 검증 결과 |
| [`scripts/test/fixtures/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures) · [`infracost/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost) (7개 JSON: [`breakdown-broken.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-broken.json), [`breakdown-exact.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-exact.json), [`breakdown-null.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-null.json), [`breakdown-over.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-over.json), [`breakdown-two-projects.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-two-projects.json), [`breakdown-under.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/breakdown-under.json), [`diff-two-projects.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/scripts/test/fixtures/infracost/diff-two-projects.json)) | Infracost 테스트 픽스처 7종 | 깨진 JSON(`broken`), 정확히 $30(`exact`), null 비용(`null`), 상한 초과(`over`), 미만(`under`), 2개 프로젝트 breakdown/diff 샘플 제공 | `scripts/test/cost_test.sh` → `cost-guard.sh`/`cost.sh` | 경계값·오류 코드(0/1/2) 결정적 테스트 입력 |

#### 1.3.5 인프라 — Terraform (`infra/`, 82개 파일)

> 모든 스택·모듈은 Terraform `>= 1.10`, `hashicorp/aws ~> 6.0`을 요구하며, 모든 `*.tftest.hcl`은 `mock_provider "aws"` 기반 오프라인 검증을 수행합니다.

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`infra/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra) | AWS IaC 루트 디렉터리 | 상태 버킷(`bootstrap`), 레거시 운영 스택(`main`), 신규 단일 k3s 노드 플랫폼 스택(`platform`)을 3개 루트 스택으로 분리 관리 | `terraform` CLI, `envs/*.tfvars`, `envs/*.backend.hcl` | AWS 인프라 리소스 및 스택 출력값 |
| [`infra/bootstrap/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap) | Terraform 원격 State 버킷 스택(계정당 1회) | S3 native lockfile(`use_lockfile = true`)을 지원하는 암호화·버저닝·HTTPS 강제 S3 state 버킷 생성 | 로컬 state, `variables.tf` | S3 state 버킷 및 `backend_config` 스니펫 |
| [`infra/bootstrap/.terraform.lock.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/.terraform.lock.hcl) | 프로바이더 의존성 락 | `registry.terraform.io/hashicorp/aws` 버전·해시 고정 | `terraform init` | 재현 가능한 프로바이더 바이너리 검증 |
| [`infra/bootstrap/README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/README.md) | `bootstrap` 1회 적용 가이드 | 로컬 state로 state 버킷을 생성하고 `backend_config`를 추출하는 절차 안내 | 운영자 | `infra/main`·`infra/platform` 백엔드 설정 절차 |
| [`infra/bootstrap/versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/versions.tf) | 버전·프로바이더 제약 | Terraform `>= 1.10`, `aws ~> 6.0`, 기본 AWS provider 리전 바인딩 선언 | `var.region` | 프로바이더 구성 |
| [`infra/bootstrap/variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/variables.tf) | 입력 변수 4종 선언 | `region`, `state_bucket_name`(명명 검증), `state_key`, `noncurrent_version_days` 정의 | `terraform apply -var` | `main.tf`·`outputs.tf` 변수 참조 |
| [`infra/bootstrap/main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/main.tf) | S3 state 버킷 리소스 7종 | `aws_s3_bucket`(prevent_destroy), versioning, SSE 암호화, PublicAccessBlock, OwnershipControls, 비현행 버전 lifecycle, TLS 강제 bucket policy 생성 | `variables.tf` 4개 변수 | 하드닝된 S3 state 버킷 |
| [`infra/bootstrap/outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/outputs.tf) | 출력 2종 | `state_bucket`(버킷명), `backend_config`(`prod.backend.hcl`용 텍스트) 노출 | `aws_s3_bucket.state` | 다른 스택 `init -backend-config` 입력 |
| [`infra/bootstrap/tests/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/tests) · [`bootstrap.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/bootstrap/tests/bootstrap.tftest.hcl) | `bootstrap` 오프라인 plan 테스트 | 4개 run(`state_bucket_hardened`, `policy_and_lifecycle`, `backend_config_output`, `invalid_bucket_name_rejected`) 검증 | `mock_provider "aws"` | state 버킷 보안·출력·검증 규칙 통과 |
| [`infra/main/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main) | 레거시 AWS 운영 스택 루트(49개 파일) | `network`→`backend_host`(EC2 Compose+EBS+DLM)+`uploads`(S3)→`frontend_cdn`(CloudFront+S3+ECR)+`dns_cert`(선택)+`cognito`+`ci_oidc`(선택) 7개 모듈 배선(`TASK-52`에서 철거 예정) | `envs/prod.backend.hcl`, `envs/prod.tfvars` | CloudFront 단일 오리진 풀스택 인프라 및 `app_env` 출력 |
| [`infra/main/.terraform.lock.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/.terraform.lock.hcl) | `main` 스택 프로바이더 락 | `hashicorp/aws` 버전·해시 고정 | `terraform init` | 일관된 프로바이더 검증 |
| [`infra/main/versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/versions.tf) | Terraform/AWS 버전 제약 | `>= 1.10`, `aws ~> 6.0` 선언 | Terraform 코어 | 호환성 검증 |
| [`infra/main/backend.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/backend.tf) | S3 원격 state partial backend | `backend "s3" { use_lockfile = true }` 선언 | `envs/prod.backend.hcl` | S3 원격 state 저장·잠금 |
| [`infra/main/providers.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/providers.tf) | AWS 프로바이더 2개 구성 | 기본 리전 프로바이더(`var.region`) + CloudFront ACM용 `us-east-1` alias 프로바이더 구성 | `var.region`, `var.environment`, `var.name` | 기본 태그 및 리전별 프로바이더 |
| [`infra/main/envs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/envs) · [`prod.backend.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/envs/prod.backend.hcl) | `main` prod 원격 backend 설정 | `bootstrap` 버킷명·키(`main/prod/terraform.tfstate`)·리전 주입 템플릿 | `terraform init -backend-config` | 원격 state 연결 |
| [`infra/main/envs/prod.tfvars`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/envs/prod.tfvars) | `main` prod 변수 값 파일 | us-east-1, `t4g.small`, 버킷·ECR·SSM 경로·도메인/CI 토글 기본값 지정 | `terraform plan/apply -var-file` / Infracost | 프로덕션 리소스 파라미터 |
| [`infra/main/variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/variables.tf) | `main` 스택 입력 변수 23종 | `region`, `environment`, `name`, `availability_zone`, `instance_type`, `data_volume_size`, 버킷·ECR·SSM·로그·Cognito·`domain_name`·`github_repository` 등 23개 변수 정의 | `prod.tfvars` 또는 `-var` | 7개 모듈 입력 파라미터 |
| [`infra/main/main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/main.tf) | 7개 하위 모듈 조합 루트 | `network`, `uploads`, `backend_host`, `dns_cert`(조건부), `frontend_cdn`, `cognito`, `ci_oidc`(조건부) 모듈 간 ARN·도메인·정책 배선 | `variables.tf` | 7개 모듈 인스턴스 및 통합 아키텍처 |
| [`infra/main/outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/outputs.tf) | `main` 출력 18종 | `cloudfront_domain`, `distribution_id`, `public_base_url`, `instance_id`, `eip_public_dns`, `ecr_repository_url`, `web_bucket`, `uploads_bucket`, `cognito`, `cognito_client_secret`(sensitive), `ci_role_arn`, `log_group`, `ssm_parameter_path`, `data_mount_path`, `deploy_dir`, `region`, `dns_name_servers`, `app_env` | 하위 모듈 outputs | `scripts/tf-outputs.sh`·`put-secrets.sh`·배포 스크립트 입력 |
| [`infra/main/tests/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/tests) · [`main.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/tests/main.tftest.hcl) | `main` 루트 스택 통합 테스트 | 6개 run(`defaults_cloudfront_domain`, `wiring`, `outputs`, `custom_domain`, `ci_enabled`, `cognito_local_callback`) 검증 | `mock_provider "aws"` | 모듈 배선·토글·출력 정합성 검증 |
| [`infra/main/modules/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules) | `main` 스택 재사용 모듈 7종 디렉터리 | `network`, `backend_host`, `uploads`, `frontend_cdn`, `dns_cert`, `cognito`, `ci_oidc` 모듈 보관 | `infra/main/main.tf`, `infra/platform/main.tf`(일부 재사용) | AWS 리소스 모듈 출력 |
| [`infra/main/modules/backend_host/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `user_data.sh.tftpl`, `tests/backend_host.tftest.hcl`) | EC2 Compose 백엔드 호스트 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/main.tf): AL2023 arm64 `t4g.small`(IMDSv2) + 데이터 EBS + EIP + DLM 일일 스냅샷 + CloudFront prefix list 전용 SG(8080, SSH 없음) + SSM/ECR/CW/SMS IAM Role 등 16개 리소스.<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/variables.tf)(21 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/outputs.tf)(13 outs: `instance_id`, `public_dns`, `data_volume_id`, `app_policy_json` 등), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/versions.tf), [`user_data.sh.tftpl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/user_data.sh.tftpl)(Nitro NVMe 볼륨 ID 탐색·포맷·마운트·Docker/Compose 설치), [`tests/backend_host.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/backend_host/tests/backend_host.tftest.hcl)(8 runs) | `vpc_id`, `subnet_id`, `availability_zone`, `instance_type`, `data_volume_size`, `ecr_repository_arn`, `ssm_parameter_path`, `extra_policy_jsons` 등 21개 변수 | EC2·EIP·EBS·DLM·SG·IAM 및 `instance_id`/`public_dns`/`log_group_name` 등 13개 출력 |
| [`infra/main/modules/ci_oidc/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/ci_oidc.tftest.hcl`) | GitHub Actions OIDC 배포 Role 모듈(5개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/main.tf): OIDC Provider(선택 생성) + `repo:<owner>/<repo>:ref:refs/heads/<branch>` 정확 일치 trust Role + ECR/S3/CF/SSM 최소 권한 정책 3개 리소스.<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/variables.tf)(9 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/outputs.tf)(3 outs: `role_arn`, `oidc_provider_arn`, `policy_json`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/versions.tf), [`tests/ci_oidc.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/ci_oidc/tests/ci_oidc.tftest.hcl)(5 runs) | `github_repository`, `github_branch`, 대상 ECR/S3/CF/EC2 ARN 등 9개 변수 | 장기 키 없는 OIDC 배포 IAM Role ARN |
| [`infra/main/modules/cognito/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito) (`README.md`, `main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/cognito.tftest.hcl`) | Cognito OIDC User Pool 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/main.tf): `aws_cognito_user_pool`, app client(secret 생성), Hosted UI domain, managed login branding 4개 리소스(`main`·`platform` 공용).<br>[`README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/README.md), [`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/variables.tf)(9 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/outputs.tf)(8 outs: `user_pool_id`, `issuer_uri`, `client_id`, `client_secret`, `domain_url` 등), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/versions.tf), [`tests/cognito.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/cognito/tests/cognito.tftest.hcl)(10 runs) | `name`, `public_base_url`, `domain_prefix`, `callback_urls`, `logout_urls`, `managed_login_version`, `deletion_protection` 등 9개 변수 | Spring OAuth2 `COGNITO_*` 설정용 출력 8종 |
| [`infra/main/modules/dns_cert/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/dns_cert.tftest.hcl`) | 커스텀 도메인 Route53 + ACM 모듈(5개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/main.tf): 기존/신규 Hosted Zone + `us-east-1` ACM DNS 검증 인증서 + CloudFront A/AAAA Alias 5개 리소스.<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/variables.tf)(7 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/outputs.tf)(4 outs: `certificate_arn`, `aliases`, `zone_id`, `name_servers`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/versions.tf), [`tests/dns_cert.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/dns_cert/tests/dns_cert.tftest.hcl)(5 runs) | `domain_name`, `zone_name`, `create_hosted_zone`, `cloudfront_domain_name` 등 7개 변수 | 검증된 ACM ARN 및 Route53 별칭 레코드 |
| [`infra/main/modules/frontend_cdn/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `functions/index_rewrite.js`, `tests/frontend_cdn.tftest.hcl`) | 단일 오리진 CloudFront + web S3 + ECR 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/main.tf): ECR 리포지토리+라이프사이클, OAC 전용 web S3, CloudFront Function, API OriginRequestPolicy(`CloudFront-Viewer-Address` 포함), 단일 Distribution(기본=S3, `/api/*`=EC2, `/uploads/*`=uploads S3) 11개 리소스.<br>[`functions/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/functions) · [`index_rewrite.js`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/functions/index_rewrite.js)(`cloudfront-js-2.0`: `viewer-request`에서 `PAGES` 9개 경로→`/x/index.html`, 미등록 경로→`/404.html`, `/api/*`·`/uploads/*` 패스스루; `viewer-response`에서 `/404.html` 200→404 변환).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/variables.tf)(13 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/outputs.tf)(11 outs), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/versions.tf), [`tests/frontend_cdn.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/frontend_cdn/tests/frontend_cdn.tftest.hcl)(9 runs) | `web_bucket_name`, `ecr_repository_name`, `api_origin_domain`, `uploads_bucket_regional_domain_name`, `aliases`, `acm_certificate_arn` 등 13개 변수 | CloudFront 도메인·ID, web S3 버킷, ECR URL 등 11개 출력 |
| [`infra/main/modules/network/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/network.tftest.hcl`) | 최소 VPC·퍼블릭 서브넷 모듈(5개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/main.tf): NAT 없는 VPC 1 + Public Subnet 1 + IGW + Route Table 6개 리소스(`main`·`platform` 공용).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/variables.tf)(5 vars: `name`, `vpc_cidr`, `public_subnet_cidr`, `availability_zone`, `tags`), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/outputs.tf)(3 outs: `vpc_id`, `subnet_id`, `availability_zone`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/versions.tf), [`tests/network.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/network/tests/network.tftest.hcl)(3 runs) | VPC/서브넷 CIDR, AZ 등 5개 변수 | `vpc_id`, `subnet_id`, `availability_zone` |
| [`infra/main/modules/uploads/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads) (`README.md`, `main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `tests/uploads.tftest.hcl`) | 이미지 첨부 S3 버킷 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/main.tf): 퍼블릭 차단·암호화 S3 + 브라우저 presigned PUT CORS + `status=pending` 1일 만료 lifecycle + CloudFront OAC 읽기 전용 정책 + 앱 IAM 정책 JSON 등 7개 리소스.<br>[`README.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/README.md), [`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/variables.tf)(6 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/outputs.tf)(7 outs: `bucket_name`, `app_policy_json`, `bucket_regional_domain_name` 등), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/versions.tf), [`tests/uploads.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/main/modules/uploads/tests/uploads.tftest.hcl)(8 runs) | `bucket_name`, `allowed_origins`, `cloudfront_distribution_arn`, `pending_expiration_days` 등 6개 변수 | S3 버킷 및 `backend_host` 전달용 `app_policy_json` 등 7개 출력 |
| [`infra/platform/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform) | 신규 실배포 플랫폼 스택 루트(`decision-11`, 26개 파일) | 관리형 DB/LB/CloudFront 없이 단일 Rocky 9.8 `t4g.large` 스팟 k3s 노드에서 앱·DB·Kafka·MinIO·모니터링을 모두 실행하는 스택 | `envs/prod.backend.hcl`, `envs/prod.tfvars` | 스팟 k3s 노드, 데이터 gp3 볼륨, 선택 LB/DLM/Budgets, Cognito |
| [`infra/platform/.terraform.lock.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/.terraform.lock.hcl) · [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/versions.tf) · [`backend.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/backend.tf) · [`providers.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/providers.tf) | `platform` 스택 코어 설정(4개 파일) | `bootstrap` state 버킷 공유(`platform/terraform.tfstate` 키 분리), `use_lockfile = true`, `aws ~> 6.0`, 기본 태그 프로바이더 정의 | `envs/prod.backend.hcl`, `var.region` | 원격 state 연결 및 프로바이더 바인딩 |
| [`infra/platform/envs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/envs) · [`prod.backend.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/envs/prod.backend.hcl) · [`prod.tfvars`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/envs/prod.tfvars) | `platform` prod 백엔드·변수 파일(2개 파일) | S3 state 키 `platform/terraform.tfstate`와 `t4g.large` 스팟·`enable_lb_node=false`·`budget_monthly_usd` 등 prod 변수 값 지정 | `terraform init/plan/apply`, `infracost.yml` | 프로덕션 플랫폼 파라미터 |
| [`infra/platform/variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/variables.tf) | `platform` 입력 변수 20종 | `region`, `node_instance_type`, `data_volume_size`, `data_snapshot_id`, `repo_commit`(고정 SHA), `k3s_install_cmd`, `domain_name`, `enable_lb_node`, `enable_snapshots`, `budget_monthly_usd`, `budget_email`, `cognito_*` 등 20개 변수 정의 | `prod.tfvars` | 루트·모듈 리소스 파라미터 |
| [`infra/platform/main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/main.tf) | `platform` 모듈 조합 루트 | `../main/modules/network`·`../main/modules/cognito` 재사용 + 신규 `k3s_node`·`lb_node`(조건부 `enable_lb_node`) 배선 | `variables.tf` | 플랫폼 4개 모듈 배선 |
| [`infra/platform/budgets.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/budgets.tf) | AWS Budgets 월 비용 경보 | `budget_email` 설정 시 무료 `aws_budgets_budget.monthly` 생성 | `budget_monthly_usd`, `budget_email` | 월 예산 초과 시 이메일 알림 |
| [`infra/platform/snapshots.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/snapshots.tf) | 데이터 EBS DLM 일일 스냅샷 | `enable_snapshots` 활성화 시 `aws_iam_role.dlm` + `aws_dlm_lifecycle_policy.data`로 k3s 데이터 볼륨 일일 스냅샷 구성 | `enable_snapshots`, `snapshot_time_utc`, `snapshot_retain_count`, `k3s_node.snapshot_tag` | 자동화된 gp3 일일 스냅샷 |
| [`infra/platform/outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/outputs.tf) | `platform` 출력 13종 | `region`, `vpc_id`, `subnet_id`, `node_instance_id`, `node_public_ip`, `node_ready_check`, `repo_commit`, `data_volume_id`, `public_base_url`, `lb_public_ip`, `cognito`, `cognito_client_secret`, `managed_services` | 하위 모듈 outputs | 운영자 SSM 접속·준비 점검·배포 정보 |
| [`infra/platform/tests/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/tests) · [`platform.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/tests/platform.tftest.hcl) | `platform` 루트 스택 오프라인 테스트 | 7개 run(`network_reuse`, `node_wiring`, `node_bootstrap`, `toggles_default`, `toggles_on`, `b3_no_lb_by_default`, `b3_lb_node_on`) 검증 | `mock_provider "aws"` | 관리형 미사용·기본 LB 비활성화 등 불변식 검증 |
| [`infra/platform/modules/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules) · [`k3s_node/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `user_data.sh.tftpl`, `files/data-volume.sh`, `files/node-ready.sh`, `tests/k3s_node.tftest.hcl`) | 단일 스팟 k3s 노드 모듈(8개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/main.tf): Rocky 9.8 arm64 AMI 조회 + `t4g.large` 스팟 EC2 + gp3 데이터 볼륨(스냅샷 복원 지원) + EIP + SG(80/443만, SSH 없음) + SSM/파라미터 최소 권한 IAM 12개 리소스.<br>[`user_data.sh.tftpl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/user_data.sh.tftpl): 고정 커밋 `deploy/rocky/install.sh --profile server` 실행 + 부트스트랩 스크립트 배치 + 선택 `k3s_install_cmd` 훅.<br>[`files/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files) · [`data-volume.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/data-volume.sh)(NVMe 볼륨 ID 식별·XFS 포맷/마운트·fstab·SELinux 컨텍스트·서비스 디렉터리 생성), [`node-ready.sh`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/files/node-ready.sh)(배포 전 cloud-init·SELinux·마운트·Podman 점검).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/variables.tf)(20 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/outputs.tf)(13 outs), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/versions.tf), [`tests/k3s_node.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/k3s_node/tests/k3s_node.tftest.hcl)(16 runs) | `vpc_id`, `subnet_id`, `instance_type`, `data_volume_size`, `data_snapshot_id`, `repo_url`, `repo_commit`, `k3s_install_cmd` 등 20개 변수 | k3s 스팟 노드·데이터 볼륨·EIP·`ready_check_command` 등 13개 출력 |
| [`infra/platform/modules/lb_node/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node) (`main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`, `user_data.sh.tftpl`, `tests/lb_node.tftest.hcl`) | 선택 HAProxy TCP 패스스루 LB 모듈(6개 파일) | [`main.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/main.tf): 기본 꺼짐(`enable_lb_node=false`); 활성화 시 `t4g.small` + EIP + 80/443 SG + SSM IAM 8개 리소스 생성.<br>[`user_data.sh.tftpl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/user_data.sh.tftpl): HAProxy 설치 및 80·443 TCP 그대로 `backend_ip`(k3s Traefik) 전달 구성(TLS 종료는 노드 cert-manager 유지).<br>[`variables.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/variables.tf)(8 vars), [`outputs.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/outputs.tf)(4 outs: `instance_id`, `public_ip`, `backend_ip`, `ami_id`), [`versions.tf`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/versions.tf), [`tests/lb_node.tftest.hcl`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/infra/platform/modules/lb_node/tests/lb_node.tftest.hcl)(3 runs) | `vpc_id`, `subnet_id`, `ami_id`, `instance_type`, `backend_ip` 등 8개 변수 | HAProxy LB EC2·EIP 및 `public_ip` 출력 |

#### 1.3.6 백엔드 — Gradle · Docker · `src/main` (`backend/`, 210개 파일)

##### A. 빌드 · Docker · 애플리케이션 진입점 · `admin` · `attachment` · `auth/**` (102개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend) | Spring Boot 4.1.1 (Java 25) 백엔드 루트 | `/api` 컨텍스트 REST API, JPA/Flyway, 단일 SecurityFilterChain, S3/SMS 연동 구현 | HTTP `/api/**`, 환경변수, PostgreSQL, S3/MinIO, IdP | JSON 응답, 쿠키/JWT, DB 상태, S3 객체, SMS |
| [`backend/.dockerignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/.dockerignore) | Docker 빌드 컨텍스트 제외 규칙 | `build`, `.gradle`, `bin`, `out`, `*.iml`, `.idea`를 빌드 컨텍스트에서 제외 | `docker build` | 경량 빌드 컨텍스트 |
| [`backend/.gitattributes`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/.gitattributes) | 줄바꿈·바이너리 속성 고정 | `/gradlew` LF, `*.bat` CRLF, `*.jar` binary 지정 | Git checkout/commit | OS 간 Gradle wrapper 손상 방지 |
| [`backend/Dockerfile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/Dockerfile) | 멀티스테이지 운영 컨테이너 이미지 | `eclipse-temurin:25-jdk`에서 `bootJar` 빌드 후 `jarmode=tools` 레이어 분리 → `eclipse-temurin:25-jre` non-root(`10001:10001`), `-XX:MaxRAMPercentage=60`, `JarLauncher` 실행 | `gradlew`, `build.gradle.kts`, `src/` | `linux/arm64` 실행 이미지(`EXPOSE 8080`) |
| [`backend/build.gradle.kts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/build.gradle.kts) | Gradle 빌드·의존성·품질 설정 | Spring Boot 4.1.1, Java 25, JPA/Flyway/Security/OAuth2/Session-JDBC/Actuator, libphonenumber, AWS SDK v2(url-connection-client 전용), ShedLock, Testcontainers/WireMock, `-Pcoverage` JaCoCo XML, SonarQube(`board-backend`) 구성 | `./gradlew` 태스크, `-Pcoverage`, `SONAR_*` | `bootJar`, JUnit 테스트 결과, JaCoCo XML |
| [`backend/settings.gradle.kts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/settings.gradle.kts) | Gradle 프로젝트 이름 정의 | `rootProject.name = "board"` 선언 | Gradle 초기화 | 루트 프로젝트 식별자 `board` |
| [`backend/gradle/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradle) · [`wrapper/gradle-wrapper.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradle/wrapper/gradle-wrapper.properties) · [`gradle-wrapper.jar`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradle/wrapper/gradle-wrapper.jar) | Gradle Wrapper(9.7.1) 고정 배포본 | 지정된 배포 URL(`gradle-9.7.1-bin.zip`) 검증 및 자동 다운로드·부트스트랩 | `./gradlew` 실행 | 고정 버전 Gradle 런타임 |
| [`backend/gradlew`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradlew) · [`backend/gradlew.bat`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/gradlew.bat) | POSIX / Windows Gradle 실행 래퍼 | `gradle-wrapper.jar`로 빌드·테스트 태스크 위임 | CLI 태스크(`test`, `bootJar`, `bootRun`, `sonar`) | 빌드 산출물 및 종료 코드 |
| [`backend/src/main/java/com/example/board/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board) · [`BoardApplication.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/BoardApplication.java) | Spring Boot 메인 진입점 | `@SpringBootApplication`으로 컴포넌트 스캔 및 내장 Tomcat(`/api`) 기동 | `String[] args`, `application*.properties`, env | 실행 중인 Spring 웹 애플리케이션 |
| [`.../board/admin/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin) | 관리자 도메인 패키지(12개 파일) | `ROLE_ADMIN` 전용 사용자 정지/세션 폐기·글 숨김/복구·카테고리 CRUD·감사 로그 조회 제공 | `/api/admin/**` 요청(ADMIN 인증 + CSRF) | 관리 변경 JSON 응답 및 `admin_actions` 감사 행 |
| [`.../admin/AdminAction.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminAction.java) | 감사 로그 JPA 엔티티(`admin_actions`) | 불변 관리 이력(`adminId`, `action: Type`, `targetType: Target`, `targetId`, `reason`, `createdAt`) 모델링 | `AdminAudit.record(...)` | `admin_actions` 테이블 행 |
| [`.../admin/AdminActionController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminActionController.java) | 감사 로그 조회 API | `GET /admin/actions` 최신순 페이징 조회 + 관리자 닉네임 배치 조회(`AdminActionResponse`) | `page`(0), `size` | `PageResponse<AdminActionResponse>` |
| [`.../admin/AdminActionRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminActionRepository.java) | 감사 로그 JPA 리포지토리 | `AdminAction` 저장 및 페이징 조회 | `Pageable` | `Page<AdminAction>` |
| [`.../admin/AdminAudit.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminAudit.java) | 트랜잭션 강제 감사 기록 컴포넌트 | `Propagation.MANDATORY`로 호출 서비스 트랜잭션 안에서만 감사 행 기록(원자적 롤백 보장) | `(adminId, Type, targetId, reason)` | `admin_actions` 행 삽입 |
| [`.../admin/AdminCategoryController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminCategoryController.java) | 관리자 카테고리 REST API | `POST /admin/categories`, `PATCH /admin/categories/{id}`, `DELETE /admin/categories/{id}` 처리 | `AdminCategoryRequests.Create/Update`, `id`, `AuthUser` | `CategoryResponse` 또는 204 |
| [`.../admin/AdminCategoryRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminCategoryRequests.java) | 카테고리 생성/수정 요청 DTO | `Create`/`Update` 레코드: `slug`(`^[a-z0-9-]{2,30}$`), `name`(1~50), `sortOrder`(0~10000), `adminOnly` Bean Validation | JSON 요청 본문 | 검증된 DTO 또는 400 `validation` |
| [`.../admin/AdminCategoryService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminCategoryService.java) | 카테고리 관리 서비스 | 생성·부분수정·삭제 수행, `categories_slug_uk` 충돌 시 409 `slug_taken` 변환, `AdminAudit` 동시 기록 | `AuthUser`, `id`, `Create/Update` | `CategoryResponse` 및 DB/감사 로그 반영 |
| [`.../admin/AdminPostController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminPostController.java) | 관리자 글 조정 REST API | `POST /admin/posts/{id}/hide`, `unhide`, `restore` 처리 | `id`, 선택 `ReasonRequest`, `AuthUser` | `AdminPostResponse(id, hidden, deleted)` |
| [`.../admin/AdminPostService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminPostService.java) | 글 숨김·복구 서비스 | `hiddenAt`/`deletedAt` 멱등 변경(낙관적 잠금 `@Version` 적용) + 호출마다 감사 로그 기록 | `AuthUser`, `postId`, `reason` | `AdminPostResponse`, DB·감사 로그 갱신 |
| [`.../admin/AdminRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminRequests.java) | 공통 관리 사유 DTO | `ReasonRequest(reason: @Size(max=500))` 정의 | JSON `{reason?}` | 검증된 사유 문자열 |
| [`.../admin/AdminUserController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminUserController.java) | 관리자 사용자 REST API | `GET /admin/users`(검색·상태·페이징), `POST /admin/users/{id}/suspend`, `unsuspend`, `sessions/revoke` 처리 | `q`, `status`, `page`, `size`, `id`, `ReasonRequest` | `PageResponse<AdminUserResponse>`, `SuspendResponse`, `RevokeSessionsResponse` |
| [`.../admin/AdminUserService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/admin/AdminUserService.java) | 사용자 정지·해제·세션 폐기 서비스 | 자기/타 ADMIN 정지 차단; 한 트랜잭션에서 `SUSPENDED`+모든 refresh 토큰 폐기+감사 기록 커밋 후 Spring Session 삭제(실패 시 200 + `warnings:["session_revoke_failed"]`) | `AuthUser`, `userId`, `reason`, 조회 필터 | 사용자 상태·세션 갱신, 경고 목록 포함 응답 |
| [`.../board/attachment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment) | 이미지 첨부 도메인 패키지(17개 파일) | S3/MinIO presigned PUT 직접 업로드, `HeadObject` 사후 검증·확정, 글 연결, 미확정/고아 지연 정리 수행 | `/api/attachments/**`, `app.uploads.*`, S3 API | presigned URL, 첨부 메타데이터, S3 객체 정리 |
| [`.../attachment/Attachment.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/Attachment.java) | 첨부 JPA 엔티티(`attachments`) | `pending()` → `confirm(now)` → `attachTo(postId)` → `detach(now)` 상태 전이 및 `s3Key`, `ownerId`, `postId`, `detachedAt` 관리 | `AttachmentService` | `attachments` 테이블 행 |
| [`.../attachment/AttachmentController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentController.java) | 첨부 REST API | `POST /attachments/presign`, `POST /attachments/{id}/confirm` 노출(인증 + CSRF + 정지/step-up 필터 적용) | `AttachmentRequests.Presign`, `id`, `AuthUser` | `Presigned`, `AttachmentView` |
| [`.../attachment/AttachmentRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentRepository.java) | 첨부 JPA 리포지토리 | `FOR UPDATE` 행 잠금 조회, 글별 첨부 조회, 미확정/고아/삭제 글 첨부 배치 조회·조건부 삭제 및 `attachment_cleanup_start` cutoff 판정 | `ownerId`, `postId`, `cutoff`, `Pageable` | 첨부 목록·삭제 행 수 |
| [`.../attachment/AttachmentRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentRequests.java) | presign 요청 DTO | `Presign(contentType, size)` Bean Validation 정의 | JSON `{contentType, size}` | 검증된 업로드 요청 |
| [`.../attachment/AttachmentResponses.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentResponses.java) | 첨부 응답 DTO | `Presigned(attachmentId, key, uploadUrl, headers, expiresIn)` 및 `AttachmentView(id, url, contentType, size, status)` 정의 | `AttachmentService` | JSON 응답 |
| [`.../attachment/AttachmentService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentService.java) | 첨부 비즈니스 서비스(277줄) | 타입/5MB·할당량(PENDING ≤20, 시간당 60회) 검증 → **트랜잭션 밖** presign 서명(`If-None-Match: *`) → `confirm` 시 `HeadObject` 일치 검증·`pending` 태그 제거(만료 시 410, 불일치 시 객체 삭제) → `replaceLinks` 본인 첨부만 연결 | `AuthUser`, `Presign`, `attachmentId`, `postId` | `Presigned`, `AttachmentView`, DB·S3 정합성 |
| [`.../attachment/AttachmentStatus.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/AttachmentStatus.java) | 첨부 상태 열거형 | `PENDING`(presign 직후), `CONFIRMED`(HeadObject 검증 완료) | `Attachment` | DB `status` 컬럼 값 |
| [`.../attachment/CleanupBudget.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/CleanupBudget.java) | 정리 작업 실행 예산 제어기 | 1회 스케줄 실행의 최대 건수(`cleanup-max-items`)와 최대 시간(`cleanup-max-duration`) 초과 여부를 추적 | `UploadProperties`, `Clock` | 루프 중단 판정(`boolean`) |
| [`.../attachment/DisabledUploadStorage.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/DisabledUploadStorage.java) | 업로드 비활성 스텁 저장소 | `app.uploads.bucket`이 비어 있을 때 등록되며 `available()=false`, 모든 작업에서 503 `uploads_unavailable` 발생 | 버킷 미설정 환경 | 앱 정상 기동 유지 + 업로드 호출 시 503 |
| [`.../attachment/ImageTypes.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/ImageTypes.java) | 허용 이미지 MIME/확장자 유틸 | `image/png`, `image/jpeg`, `image/webp`, `image/gif`(5MB 이하)만 허용하고 MIME에서 안전한 확장자 결정 | `contentType` 문자열 | 정규화 MIME, `Optional<extension>`, 허용 여부 |
| [`.../attachment/OrphanAttachmentCleanup.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/OrphanAttachmentCleanup.java) | 고아·삭제 글 첨부 지연 정리 스케줄러 | ShedLock 분산 락 아래 유예 기간(`orphan-grace-period`, 기본 7일) 경과 미연결/삭제 글 첨부의 DB 행을 조건부 삭제한 뒤 S3 객체 삭제(예산 제한 준수) | `@Scheduled`, `UploadProperties`, `Clock` | 정리된 첨부 건수, DB·S3 정리 |
| [`.../attachment/PendingAttachmentCleanup.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/PendingAttachmentCleanup.java) | 미확정(PENDING) 첨부 정리 스케줄러 | ShedLock 아래 `pending-ttl`(24시간) 초과 PENDING 행을 먼저 삭제한 뒤 S3 객체 best-effort 삭제(미태그 고아 감지 시 WARN) | `@Scheduled`, `UploadProperties`, `Clock` | 정리된 PENDING 건수 |
| [`.../attachment/S3UploadStorage.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/S3UploadStorage.java) | AWS S3/MinIO 저장소 구현체 | `S3Client`/`S3Presigner`로 `status=pending` 태그 포함 presigned PUT, `HeadObject`, 태그 제거, 삭제 수행; SDK/403/5xx/타임아웃 오류는 `StorageUnavailableException`(503) 변환 | `UploadProperties`, `key`, `contentType`, `size` | `PresignedUpload`, `Optional<StoredObject>`, S3 변경 |
| [`.../attachment/StorageUnavailableException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/StorageUnavailableException.java) | 저장소 장애 예외(`503 storage_unavailable`) | S3 403/5xx/연결·타임아웃 오류를 공통 오류 계약(503)으로 표현 | `S3UploadStorage` | `ApiExceptionHandler`가 503 JSON으로 직렬화 |
| [`.../attachment/UploadConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/UploadConfiguration.java) | 업로드 저장소 빈 구성 | `bucket` 설정 여부에 따라 `S3UploadStorage`(타임아웃·path-style·자격 체인 적용, 종료 시 `close()`) 또는 `DisabledUploadStorage` 빈 선택 | `UploadProperties` | `UploadStorage` 빈 |
| [`.../attachment/UploadProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/UploadProperties.java) | `app.uploads.*` 바인딩 레코드 | 버킷·리전·엔드포인트·TTL·유예기간·정리 예산·API 타임아웃 기동 시 검증 및 공개 URL 조립(`publicUrl`) | `application.properties` / `UPLOADS_*` env | 검증된 업로드 설정 및 공개 URL |
| [`.../attachment/UploadStorage.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/attachment/UploadStorage.java) | 첨부 객체 저장소 인터페이스 | `available`, `presignPut`, `head`, `clearPendingTag`, `delete` 추상화 | `AttachmentService`, 정리 스케줄러 | 저장소 독립 계약 |
| [`.../board/auth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth) | 인증 코어 패키지(11개 파일 + 6개 하위 패키지) | 세션(쿠키+CSRF)·Bearer(JWT) 공용 가입/로그인/로그아웃/refresh/me/CSRF/step-up 제어 | `/api/auth/**`, `/api/me/identities/**` | 세션 쿠키, JWT/refresh 토큰, `UserSummary` |
| [`.../auth/AuthController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthController.java) | 통합 인증 REST API(204줄) | `POST /auth/signup`, `POST /auth/login`(`?token=jwt` 분기), `POST /auth/logout`, `POST /auth/token/refresh`, `GET /auth/me` 처리 | `SignupRequest`, `LoginRequest`, `RefreshRequest`, `?token=`, `AuthUser` | `UserSummary` 또는 `TokenResponse`, 세션/쿠키 설정 |
| [`.../auth/AuthErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthErrors.java) | 인증 공용 예외 팩토리 | 정지 계정 로그인/쓰기 403 `suspended` `ApiException` 생성 | 로그인/인가 흐름 | 일관된 `ApiException` |
| [`.../auth/AuthRateLimits.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthRateLimits.java) | 로그인·가입·step-up 레이트리밋 | 로그인 실패`(email, ip)`+`ip`, 가입 `ip`, step-up `userId` 슬라이딩 창 검사; 성공 시 예약 해제(`release` 실패해도 성공 유지) | `email`, `clientIp`, `userId`, `Supplier<T>` | 통과 결과 또는 429 `rate_limited` + `Retry-After` |
| [`.../auth/AuthUser.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthUser.java) | 애플리케이션 인증 주체 레코드 | `Serializable` 레코드`(id, role, status, stepUpRequired)` — 세션·JWT 경로 모두 동일 principal 타입 사용 | `User`, `stepUpRequired` | `SecurityContext` principal |
| [`.../auth/AuthUserAuthentication.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/AuthUserAuthentication.java) | Spring Security `Authentication` 구현 | `AuthUser`에 `ROLE_USER`/`ROLE_ADMIN` 권한 부여, `getName()=String.valueOf(userId)`(Spring Session 인덱스 키) | `AuthUser` | 인증 완료 `Authentication` 토큰 |
| [`.../auth/CsrfController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/CsrfController.java) | CSRF 쿠키 부트스트랩 API | `GET /auth/csrf`로 `CsrfToken`을 터치해 `XSRF-TOKEN` 쿠키 발급(본문에 원문 미노출) | `CsrfToken` | `Set-Cookie: XSRF-TOKEN=...`, `{}` |
| [`.../auth/SessionLogin.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/SessionLogin.java) | 웹 세션 로그인/로그아웃 헬퍼 | 세션 고정 방지(ID 교체) → `SecurityContext` 저장 → CSRF 토큰 회전 → 로그아웃 시 세션 무효화 및 `discardLogin` 롤백 지원 | `User`, `stepUpRequired`, `HttpServletRequest/Response` | `SESSION`·`XSRF-TOKEN` 쿠키 및 `SPRING_SESSION` 저장 |
| [`.../auth/StepUpController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/StepUpController.java) | 제한 세션 step-up 해제 API | `POST /auth/step-up/local`로 비밀번호 재검증(레이트리밋 포함) 후 제한 없는 세션/JWT 재발급 및 기존 제한 refresh family 폐기 | `StepUpLocalRequest`, `AuthUser`, 요청 경로(세션/Bearer) | `UserSummary` 또는 `TokenResponse`(제한 해제) |
| [`.../auth/StepUpLocalRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/StepUpLocalRequest.java) | step-up 비밀번호 요청 DTO | `password`(필수), 선택 `refreshToken` 레코드 | JSON 요청 본문 | 검증된 step-up 입력 |
| [`.../auth/UserSessions.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/UserSessions.java) | 사용자별 JDBC 세션 일괄 삭제기 | `FindByIndexNameSessionRepository`로 `PRINCIPAL_NAME=userId`인 모든 웹 세션 삭제 | `Long userId` | 삭제된 세션 수(`int`) |
| [`.../auth/UserSummary.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/UserSummary.java) | 사용자 요약 응답 DTO | `(id, nickname, email, role, status, providers, stepUpRequired, stepUpProviders)` 직렬화 | `User`, 연결된 `AuthProvider` 목록 | `/auth/me`·로그인·가입 JSON 응답 |
| [`.../auth/identity/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity) | 외부 수단 해석·연결/해제 패키지(6개 파일) | `decision-4·8`(이메일 자동 병합 금지, 명시적 연결만 허용, 마지막 수단 해제 금지) 구현 | `OAuth2UserInfo`, `/api/me/identities/**` | 계정 생성/매칭, 수단 목록/해제/연결 시작 |
| [`.../auth/identity/IdentityController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityController.java) | 내 로그인 수단 REST API | `GET /me/identities`, `DELETE /me/identities/{id}`, `GET /me/identities/link/{provider}`(세션 전용 `LinkIntent` 기록 후 OAuth 인가로 302) | `AuthUser`, `id`, `provider` | `List<IdentityResponse>`, 204, 302 리다이렉트 |
| [`.../auth/identity/IdentityInUseException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityInUseException.java) | 수단 중복 연결 예외(409) | 이미 타 계정에 연결된 `(provider, subject)` 연결 시도 시 발생 | `IdentityResolver.link` | 409 JSON 또는 OAuth 실패 코드 리다이렉트 |
| [`.../auth/identity/IdentityResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityResolver.java) | 수단→계정 해석·연결 서비스 | `resolveForLogin`: `(provider, subject)` 존재 시 그 계정 반환, 없으면 신규 계정 생성(이메일 자동 병합 안 함); `link`: 현재 계정에 명시 연결(타 계정 소유 시 409) | `OAuth2UserInfo`, `userId` | `User` 또는 신규 연결 여부(`boolean`) |
| [`.../auth/identity/IdentityResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityResponse.java) | 로그인 수단 응답 DTO | `(id, provider, email, linkedAt)` 노출(`subject` 비노출) | `UserIdentity` | JSON 항목 |
| [`.../auth/identity/IdentityService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/IdentityService.java) | 수단 목록·해제 서비스 | `list(userId)` 및 `unlink(userId, identityId)`(남은 수단 1개 이하 시 409 `last_identity` 거부) | `userId`, `identityId` | 수단 목록 또는 삭제 완료 |
| [`.../auth/identity/Nicknames.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/identity/Nicknames.java) | 소셜 닉네임 정규화기 | 제어문자 제거·연속 공백 축약·20 코드포인트 절삭·2자 미만 시 `user1234` 폴백 | 제공자 표시 이름(`String`) | 가입 규칙(2~20자)을 항상 만족하는 닉네임 |
| [`.../auth/jwt/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/jwt) · [`JwtProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/jwt/JwtProperties.java) | HS256 JWT 설정 바인딩 | `app.jwt.*`(`secret` ≥32B 검증, `issuer`, `accessTokenTtl`, `refreshTokenTtl`) 기동 시 검증 | `JWT_SECRET`, `JWT_REFRESH_TTL`, `application.properties` | 검증된 JWT 설정 레코드 |
| [`.../auth/jwt/JwtTokenService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/jwt/JwtTokenService.java) | 자체 서명 JWT 발급·디코드 서비스 | HS256 access 토큰 발급(`typ=JWT`, `iss`, `sub`, `role`, `step_up`), `Clock` 기반 디코드·검증, 만료만 된 토큰 식별(`expiredOnly`), `AuthUserAuthentication` 변환 | `AuthUser` 또는 Bearer 문자열 | 서명된 JWT 문자열, `Jwt`, `AuthUserAuthentication` |
| [`.../auth/local/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local) | LOCAL(이메일/비밀번호) 인증 패키지(8개 파일) | 이메일 정규화, BCrypt 해시, 타이밍 균등화 인증, 비밀번호 정책, 기동 시 첫 ADMIN 승격 구현 | `SignupRequest`, `LoginRequest`, `ADMIN_EMAIL` | LOCAL 계정/자격 증명 및 인증된 `User` |
| [`.../auth/local/AdminBootstrap.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/AdminBootstrap.java) | 기동 시 첫 ADMIN 승격 러너 | 기동 시(`ApplicationRunner`) 기존 ADMIN이 0명이고 `app.admin.email`과 일치하는 LOCAL 계정이 존재하면 1회 ADMIN 승격(가입 시 자동 승격 없음) | `app.admin.email`, `UserRepository` | 해당 `User.role = ADMIN` 갱신 |
| [`.../auth/local/Emails.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/Emails.java) | 이메일 정규화 유틸 | trim + `Locale.ROOT` 소문자 변환으로 LOCAL `subject` 통일 | 원시 이메일 문자열 | 정규화 이메일 |
| [`.../auth/local/LocalAccountService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LocalAccountService.java) | LOCAL 가입·인증 서비스 | `signup`(중복 409 `email_taken`), `authenticate`(미존재 이메일에도 더미 BCrypt 수행으로 타이밍 균등화·계정 존재 비노출), `verifyPassword`(step-up용) | `SignupRequest`, `email`, `password`, `userId` | `User`, `boolean`, 또는 401/409 `ApiException` |
| [`.../auth/local/LocalCredential.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LocalCredential.java) | 비밀번호 해시 엔티티(`local_credentials`) | `identityId`(PK)와 `DelegatingPasswordEncoder`(`{bcrypt}...`) 해시 저장 | `LocalAccountService` | `local_credentials` 테이블 행 |
| [`.../auth/local/LocalCredentialRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LocalCredentialRepository.java) | LOCAL 자격 리포지토리 | `identityId` 기반 비밀번호 해시 CRUD | `Long identityId` | `Optional<LocalCredential>` |
| [`.../auth/local/LoginRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/LoginRequest.java) | 로그인 요청 DTO | `email`, `password` 공백 여부만 검증(정책 정보 비노출) | JSON `{email, password}` | 검증된 로그인 입력 |
| [`.../auth/local/PasswordPolicy.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/PasswordPolicy.java) | 비밀번호 커스텀 제약 애너테이션+검증기 | 8자 이상, UTF-8 72바이트 이하(BCrypt 절삭 한계), 문자+숫자 각 1개 이상 포함 검증 | 비밀번호 문자열 | 유효 여부 및 한국어 오류 문구 |
| [`.../auth/local/SignupRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/local/SignupRequest.java) | 가입 요청 DTO | `email`(형식), `password`(`@PasswordPolicy`), `nickname`(2~20자) 공백 제거 및 검증 | JSON `{email, password, nickname}` | 검증된 가입 입력 |
| [`.../auth/oauth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth) | OAuth2/OIDC 5종 연동 패키지(20개 파일) | Google·GitHub·Naver·Kakao·Cognito 동적 등록, 타임아웃 HTTP 클라이언트, 로그인/계정연결 모드 분기, 실패 시 무조건 프론트 302 보장 | `app.oauth2.*`, `/api/oauth2/authorization/{id}`, `/api/login/oauth2/code/{id}` | 웹 세션 생성 또는 수단 연결 후 프론트 302 리다이렉트 |
| [`.../auth/oauth/OAuth2UserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2UserInfoMapper.java) | 제공자 확장 SPI 인터페이스 | 각 제공자의 `provider()`, `registrationId()`, `ClientRegistration` 생성 및 `OAuth2User`→`OAuth2UserInfo` 매핑 규약 | 제공자 설정·`OAuth2User` | 정규화 `OAuth2UserInfo` |
| [`.../auth/oauth/OAuth2UserInfo.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2UserInfo.java) | 정규화 소셜 사용자 레코드 | `(provider, subject, email, emailVerified, displayName)` | 각 매퍼 | `IdentityResolver` 입력 |
| [`.../auth/oauth/GoogleUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/GoogleUserInfoMapper.java) | Google OIDC 매퍼 | OIDC `sub`, `email`, `email_verified`, `name` 추출 | Google ID 토큰/userinfo | `OAuth2UserInfo(GOOGLE, ...)` |
| [`.../auth/oauth/GitHubUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/GitHubUserInfoMapper.java) | GitHub OAuth2 매퍼 | `/user` 숫자 `id`를 문자열 `subject`로, 공개 `email`·`name`/`login` 매핑 | GitHub `/user` 응답 | `OAuth2UserInfo(GITHUB, ...)` |
| [`.../auth/oauth/NaverUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/NaverUserInfoMapper.java) | Naver OAuth2 매퍼 | `{"resultcode":"00","response":{...}}` 래핑 해제 및 `client_secret_post` 설정 | Naver `/v1/nid/me` 응답 | `OAuth2UserInfo(NAVER, ...)` |
| [`.../auth/oauth/KakaoUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/KakaoUserInfoMapper.java) | Kakao OAuth2 매퍼 | 숫자 `id`, 동의된 `kakao_account.email`(미동의 시 `null` 허용), `profile.nickname` 추출 | Kakao `/v2/user/me` 응답 | `OAuth2UserInfo(KAKAO, ...)` |
| [`.../auth/oauth/CognitoUserInfoMapper.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/CognitoUserInfoMapper.java) | AWS Cognito OIDC 매퍼 | 기동 시 원격 디스커버리 없이 `domain`+`issuerUri`로 엔드포인트/JWKS 조합, 문자열 `"true"` `email_verified` 정규화 | Cognito 설정·OIDC 클레임 | `OAuth2UserInfo(COGNITO, ...)` |
| [`.../auth/oauth/OAuth2Properties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2Properties.java) | `app.oauth2.*` 설정 레코드 | `loginRedirectPath`, `linkRedirectPath`, `linkIntentTtl`, `registrations` 맵 바인딩 | `application.properties`, `*_CLIENT_ID/SECRET` | 등록·리다이렉트 설정 |
| [`.../auth/oauth/OAuth2HttpProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2HttpProperties.java) | OAuth HTTP 타임아웃 설정 | `connectTimeout`(3s), `readTimeout`(5s) 양수 기동 검증 | `OAUTH_HTTP_*_TIMEOUT` | `OAuth2HttpClients` 타임아웃 |
| [`.../auth/oauth/OAuth2HttpClients.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2HttpClients.java) | 타임아웃 적용 OAuth HTTP 클라이언트 팩토리 | JDK `HttpClient` 기반 `tokenResponseClient`, `userService`, `oidcUserService`, `idTokenDecoderFactory`(JWKS) 생성 | `OAuth2HttpProperties` | 무한 대기 방지된 OAuth 외부 통신 클라이언트 |
| [`.../auth/oauth/OAuth2ClientRegistrations.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2ClientRegistrations.java) | 동적 `ClientRegistrationRepository` | `client-id`가 채워진 제공자만 등록(미설정 환경에서도 기동 유지), `PublicUrls` 기준 콜백 URI 생성 | `OAuth2Properties`, `List<OAuth2UserInfoMapper>`, `PublicUrls` | 활성 제공자 `ClientRegistration` 조회 |
| [`.../auth/oauth/PublicUrls.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/PublicUrls.java) | 공개 기준 URL 조립기 | CloudFront가 Host를 넘기지 않으므로 `app.public-base-url` 기준으로 절대 URL 생성·검증 | `PUBLIC_BASE_URL`, 상대 경로 | 절대 redirect/callback URL |
| [`.../auth/oauth/OAuth2Redirects.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2Redirects.java) | OAuth 결과 프론트 URL 빌더 | `loginSucceeded` (`?status=ok`), `loginFailed` (`?error=`), `linked` (`?linked=`), `linkFailed` (`?error=`) URL 생성 | `PublicUrls`, `OAuth2Properties`, 결과 코드 | 302 `Location` URL |
| [`.../auth/oauth/LinkIntent.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/LinkIntent.java) | 계정 연결 모드 세션 플래그 | `(userId, registrationId, expiresAt)`을 세션에 저장/소비/폐기(`start`/`take`/`discard`)하고 사용자·제공자·TTL 일치 검증 | `HttpServletRequest`, `AuthUser`, `Clock` | 로그인 vs 계정 연결 모드 판별 |
| [`.../auth/oauth/LinkAwareAuthorizationRequestResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/LinkAwareAuthorizationRequestResolver.java) | 인가 시작 요청 리졸버 | `?link=true` 없는 일반 로그인 시작 시 세션에 잔류한 `LinkIntent`를 폐기해 오연결 방지 | `HttpServletRequest`, `clientRegistrationId` | `OAuth2AuthorizationRequest` |
| [`.../auth/oauth/OAuth2LoginConfig.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginConfig.java) | OAuth2 빈 구성 | `OAuth2ClientRegistrations`, `OAuth2HttpClients`, 성공/실패 핸들러, `OAuth2LoginCustomizer` 조립 | 매퍼 목록·설정 빈 | `SecurityConfig` 주입용 OAuth2 빈 |
| [`.../auth/oauth/OAuth2LoginCustomizer.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginCustomizer.java) | SecurityChain `oauth2Login` 커스터마이저 | `NullSecurityContextRepository` 적용(기본 토큰 세션 저장 차단), 타임아웃 클라이언트·리졸버·핸들러·no-op `AuthorizedClientService` 연결 | `OAuth2LoginConfigurer<HttpSecurity>` | 하드닝된 OAuth2 로그인 필터 구성 |
| [`.../auth/oauth/OAuth2LoginSuccessHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginSuccessHandler.java) | OAuth 콜백 성공 핸들러(228줄) | `LinkIntent` 유무에 따라 계정 연결 또는 로그인/step-up 해제 수행; 정지 계정 차단; 내부 예외 발생 시에도 500 대신 프론트 302(`?error=`) 보장 및 `OAuth2Logs` WARN 기록 | `OAuth2AuthenticationToken`, `HttpServletRequest/Response` | 세션 갱신/수단 연결 + 프론트 302 리다이렉트 |
| [`.../auth/oauth/OAuth2LoginFailureHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2LoginFailureHandler.java) | OAuth 실패 핸들러 | 인가 거부·토큰/userinfo/JWKS 오류를 표준 오류 코드로 매핑해 프론트 302(`?error=코드`) 전송 + 민감값 배제 WARN 로깅 | `AuthenticationException`, `HttpServletRequest/Response` | 프론트 302 리다이렉트 |
| [`.../auth/oauth/OAuth2Logs.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/oauth/OAuth2Logs.java) | OAuth 민감정보 배제 로그 유틸 | 예외 메시지 원문(토큰·이메일·제공자 응답 포함 가능)을 제외하고 예외 클래스·오류 코드만 요약 | `Throwable` | 안전한 WARN 로그 요약 문자열 |
| [`.../auth/phone/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone) | 휴대폰 OTP 인증 패키지(11개 파일) | 6자리 HMAC 해시 OTP 발급·발송, DB 슬라이딩 창 레이트리밋, 행 잠금 5회 제한 검증, 재활용 번호 `stepUpRequired` 판정 | `/api/auth/phone/otp`, `/api/auth/phone/verify`, `app.otp.*` | `OtpChallengeResponse`, 세션/JWT 또는 401/429/503 |
| [`.../auth/phone/OtpChallenge.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpChallenge.java) | OTP 챌린지 엔티티(`otp_challenges`) | UUID PK(`Persistable`), `phone`, `codeHash`, `attempts`, `expiresAt`, `consumedAt` 상태와 `isUsable`/`failedAttempt`/`consume` 제공 | `PhoneOtpService` | `otp_challenges` 테이블 행 |
| [`.../auth/phone/OtpChallengeRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpChallengeRepository.java) | OTP 챌린지 리포지토리 | `SELECT ... FOR UPDATE` 행 잠금 조회(동시 검증 직렬화) 및 번호/IP별 최근 발송 카운트 조회 | `UUID id`, `phone`, `ip`, `since` | 잠긴 `OtpChallenge`, 발송 횟수 |
| [`.../auth/phone/OtpChallengeResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpChallengeResponse.java) | OTP 발송 응답 DTO(202) | `(challengeId, expiresIn)`(계정 존재 여부 미포함) | `PhoneOtpService.send` | 202 JSON 응답 |
| [`.../auth/phone/OtpCodes.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpCodes.java) | 6자리 OTP 생성·HMAC 해시 유틸 | `SecureRandom` 6자리 생성 및 `HMAC-SHA256(hashKey, challengeId\|phone\|code)` 상수시간 비교(`matches`) | `OtpProperties.hashKey`, `challengeId`, `phone`, `code` | 6자리 코드, hex 해시, 일치 여부 |
| [`.../auth/phone/OtpProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpProperties.java) | `app.otp.*` 설정 바인딩·검증 | `ttl`(3m), `maxAttempts`(5), `hashKey`(≥32B), `phoneCooldown`(60s), `phoneDailyLimit`(10), `ipHourlyLimit`(20) 기동 시 검증 | `OTP_*` 환경변수 | 검증된 OTP 정책 |
| [`.../auth/phone/OtpRateLimiter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/OtpRateLimiter.java) | OTP 발송 슬라이딩 창 리미터 | `otp_challenges.created_at` 기준으로 번호 60초 쿨다운·24시간 한도·IP 1시간 한도 검사 및 가장 긴 보존 창 계산 | `phone`, `ip`, `now` | 통과 또는 429 `RateLimitedException` |
| [`.../auth/phone/PhoneAuthController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneAuthController.java) | 휴대폰 OTP REST API(201줄) | `POST /auth/phone/otp`(202), `POST /auth/phone/verify`(로그인/신규가입/계정연결·`?token=jwt` 분기·후속 처리 실패 시 챌린지 복원 `release` 및 세션 롤백) | `PhoneOtpRequest`, `PhoneVerifyRequest`, `ClientIpResolver` | `OtpChallengeResponse`, `UserSummary`/`TokenResponse` |
| [`.../auth/phone/PhoneIdentityService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneIdentityService.java) | PHONE 수단 계정 해석·연결 서비스 | `IdentityResolver`를 재사용해 `(PHONE, E.164)` 로그인/신규가입/명시적 연결 수행 | `e164`, `userId` | `User` 또는 409 |
| [`.../auth/phone/PhoneOtpRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneOtpRequest.java) | OTP 발송 요청 DTO | `phone` 필수 검증(E.164 정규화는 서비스 수행) | JSON `{phone}` | 검증된 요청 |
| [`.../auth/phone/PhoneOtpService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneOtpService.java) | OTP 발급·검증·복원 서비스(144줄) | `send`(허용 지역/휴대폰 유형 검증→레이트리밋→해시 저장→SMS 발송), `verify`(FOR UPDATE 잠금→만료/5회 검증→소모), `release`(후속 DB/세션 실패 시 소모 취소) | `rawPhone`, `clientIp`, `challengeId`, `code` | `OtpChallengeResponse`, `Optional<e164>` |
| [`.../auth/phone/PhoneVerifyRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/phone/PhoneVerifyRequest.java) | OTP 검증 요청 DTO | `challengeId`, `code` 필수 및 선택 `link` 플래그 | JSON `{challengeId, code, link?}` | 검증된 요청 |
| [`.../auth/token/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token) | 불투명 Refresh 토큰 로테이션 패키지(5개 파일) | SHA-256 해시 저장, `familyId` 단위 로테이션 및 재사용 감지 시 전체 family 즉시 폐기(`stepUpRequired` 승계) | `User`, `rawRefreshToken` | `TokenResponse`, `Rotation` 결과 |
| [`.../auth/token/RefreshRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/RefreshRequest.java) | Refresh 토큰 요청 DTO | `refreshToken` 필수 문자열 레코드 | JSON `{refreshToken}` | 검증된 요청 |
| [`.../auth/token/RefreshToken.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/RefreshToken.java) | Refresh 토큰 엔티티(`refresh_tokens`) | `tokenHash`, `familyId`, `replacedBy`, `revokedAt`, `expiresAt`, `stepUpRequired` 상태 및 `rotatedTo`/`isRotated`/`isRevoked`/`isExpired` 관리 | `TokenService` | `refresh_tokens` 테이블 행 |
| [`.../auth/token/RefreshTokenRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/RefreshTokenRepository.java) | Refresh 토큰 리포지토리 | `FOR UPDATE` 해시 조회(동시 로테이션 직렬화), 사용자/family 일괄 폐기 쿼리 | `tokenHash`, `familyId`, `userId`, `now` | 잠긴 `RefreshToken`, 폐기 행 수 |
| [`.../auth/token/TokenResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/TokenResponse.java) | JWT 토큰 쌍 응답 DTO | `(accessToken, refreshToken, tokenType="Bearer", expiresIn)` | `TokenService` | JSON 토큰 응답 |
| [`.../auth/token/TokenService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/auth/token/TokenService.java) | Refresh 발급·로테이션·폐기 서비스(190줄) | `issueForLogin`, `rotate`(이미 로테이션된 토큰 재사용 감지 시 family 전체 폐기 + `stepUpRequired` 유지 + 정지 계정 검증), `revokeFamilyOf`, SHA-256 `hash` | `User`, `rawRefreshToken` | `TokenResponse`, `Rotation(Outcome, tokens)` |

##### B. `category` · `comment` · `common` · `post` · `retention` · `security` · `sms` · `tag` · `user` · `resources/**` (108개 파일)

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.../board/category/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category) | 게시판 카테고리 공개 조회 패키지(3개 파일) | `categories` 테이블 모델링 및 공개 목록 API 제공(관리는 `admin/` 패키지) | `GET /api/categories` | 정렬된 카테고리 목록 JSON |
| [`.../category/Category.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category/Category.java) | 카테고리 JPA 엔티티(`categories`) | `slug`, `name`, `sortOrder`, `adminOnly` 보관 및 `create`/`update` 상태 전이(`notice`는 ADMIN 전용) | `AdminCategoryService` | `categories` 테이블 행 |
| [`.../category/CategoryController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category/CategoryController.java) | 카테고리 공개 REST API | `GET /categories`를 `sortOrder`, `id` 순으로 조회해 `CategoryResponse(id, slug, name, sortOrder, adminOnly)` 반환 | 익명/인증 GET 요청 | `List<CategoryResponse>` |
| [`.../category/CategoryRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/category/CategoryRepository.java) | 카테고리 리포지토리 | 정렬 조회, `slug` 조회/존재 확인, 최대 `sortOrder` 조회(신규 기본 정렬값 산출용) | `slug`, `id` | `Category` 목록/단건, 최대 정렬값 |
| [`.../board/comment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment) | 댓글 도메인 패키지(6개 파일) | 글별 댓글 페이징 조회(삭제 댓글 자리표시 유지), 작성(레이트리밋+글 가시성 잠금), 작성자/ADMIN soft delete 제공 | `/api/posts/{postId}/comments`, `/api/comments/{id}` | 댓글 페이지/단건 JSON, 204 |
| [`.../comment/Comment.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/Comment.java) | 댓글 JPA 엔티티(`comments`) | `post`, `author`, `content`, `createdAt`, `updatedAt`, `deletedAt` 보관 및 `softDelete(now)`, `OwnedResource` 구현 | `CommentService` | `comments` 테이블 행 |
| [`.../comment/CommentController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentController.java) | 댓글 REST API | `GET /posts/{postId}/comments`(공개), `POST /posts/{postId}/comments`(201, 인증+CSRF), `DELETE /comments/{id}`(204, `@PreAuthorize`) | `postId`, `id`, `page`, `size`, `CommentRequest`, `AuthUser` | `PageResponse<CommentResponse>`, `CommentResponse`, 204 |
| [`.../comment/CommentRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentRepository.java) | 댓글 JPA 리포지토리 | 작성자 fetch join으로 N+1 없이 글별 댓글 페이징 조회 | `postId`, `Pageable` | `Page<Comment>` |
| [`.../comment/CommentRequest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentRequest.java) | 댓글 작성 요청 DTO | `content`(공백 불가, 1~2000자) Bean Validation | JSON `{content}` | 검증된 요청 |
| [`.../comment/CommentResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentResponse.java) | 댓글 응답 DTO | `(id, postId, content, author, createdAt, updatedAt, deleted, editable)` — 삭제된 댓글은 `deleted=true`, `content`/`author=null` 마스킹 | `Comment`, `AuthUser viewer` | JSON 응답 |
| [`.../comment/CommentService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/comment/CommentService.java) | 댓글 비즈니스 서비스(`@Service("commentService")`) | `list`(글 가시성 검사), `create`(분당 10회 레이트리밋 + 삭제/숨김 글 차단 + `FOR SHARE` 글 잠금), `delete`(soft delete), `ownerOf`(`@PreAuthorize`용) | `postId`, `id`, `AuthUser`, `CommentRequest` | 댓글 페이지/단건, 소유자 ID |
| [`.../board/common/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common) | 횡단 관심사·오류 계약·DB/시간/레이트리밋·마이그레이션 패키지(25개 파일) | 전역 JSON 오류 통일, 제어문자·알 수 없는 JSON 필드 차단, 64KB 요청 상한, DB 타임아웃/장애 분류, 단일 `Clock`, DB 슬라이딩 창 `RateLimiter`, ShedLock, 독립 `MigrationJob` 제공 | 모든 HTTP 요청, DB 예외, 스케줄 작업, CLI | 일관된 JSON 오류, 보호된 리소스/DB 경계 |
| [`.../common/ApiErrorController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiErrorController.java) | 서블릿 `/error` 폴백 컨트롤러 | 필터·컨테이너(`sendError`) 오류를 Spring 기본 대신 공통 `{status, error, message}` JSON으로 통일 | `HttpServletRequest` 오류 속성 | 표준 오류 `ResponseEntity` |
| [`.../common/ApiErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiErrors.java) | 표준 오류 응답 빌더 | HTTP 상태→snake_case `error` 코드·한국어 기본 문구 매핑 및 `{status, error, message, fields?}` 맵/응답 생성 | `HttpStatusCode`, `error`, `message`, `fields` | 표준 JSON 본문/`ResponseEntity` |
| [`.../common/ApiException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiException.java) | 도메인 API 예외 | `(HttpStatus, errorCode, message, fields?)` 보유 런타임 예외 | 서비스/컨트롤러 | `ApiExceptionHandler`가 지정 상태 JSON 응답으로 변환 |
| [`.../common/ApiExceptionHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ApiExceptionHandler.java) | 전역 `@RestControllerAdvice`(296줄) | `ApiException`, Bean Validation, Jackson 알 수 없는 필드/타입 오류, 파라미터 변환, `RateLimitedException`(429+`Retry-After`), `OptimisticLockingFailureException`(409), `DbErrors`, `DataIntegrityViolationException`, 405/415/406/500을 단일 JSON 계약으로 매핑 | 컨트롤러에서 발생한 모든 예외 | 표준 `{status, error, message, fields?}` JSON 응답 |
| [`.../common/ClockConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ClockConfiguration.java) | 애플리케이션 유일 `Clock` 빈 | PostgreSQL `TIMESTAMPTZ` 정밀도와 일치하도록 마이크로초 절삭(`microsecondClock`)된 단일 `Clock` 제공 | 시스템 UTC 시계(또는 테스트 `MutableClock`) | 앱 전역 `Clock` 빈 |
| [`.../common/ClockEntityListener.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ClockEntityListener.java) | JPA 엔티티 타임스탬프 리스너 | `@PrePersist`/`@PreUpdate` 시 시스템 시계 대신 `Clock` 빈 시각을 `Timestamped` 엔티티에 주입 | `Timestamped` 엔티티, `Clock` | DB 저장 전 결정적 생성/수정 시각 |
| [`.../common/ControlCharacters.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ControlCharacters.java) | 금지 제어문자 판별 유틸 | 탭(`\t`)·개행(`\n`)·CR(`\r`)을 제외한 C0(NUL 포함)·DEL·C1 제어문자 포함 여부 검사 | `CharSequence` | `boolean` |
| [`.../common/DbErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/DbErrors.java) | DB 장애/타임아웃 예외 분류기 | SQLState·예외 사슬 분석: 연결 장애→503 `db_unavailable`, `55P03`/`40P01`→409 `lock_timeout`, `57014`/`25P04`→503 `db_timeout` 변환 | `Throwable` | `ApiException`(또는 비-DB 예외면 `null`) |
| [`.../common/DbFailureFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/DbFailureFilter.java) | 최외곽 DB 장애 JSON 필터 | Spring Session·보안 필터 등 MVC 바깥에서 발생한 DB 장애/타임아웃을 포착해 `DbErrors` JSON으로 즉시 응답 | 모든 HTTP 요청 | 503/409 표준 JSON 응답 |
| [`.../common/DbSessionTimeoutOverride.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/DbSessionTimeoutOverride.java) | HikariCP 커넥션 폐기 판정 보강 | PostgreSQL `transaction_timeout`(SQLState `25P04`)으로 종료된 커넥션을 풀에서 즉시 evict하도록 Hikari에 알림 | `SQLException` | `Override.MUST_EVICT` |
| [`.../common/FilterConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/FilterConfiguration.java) | 공통 서블릿 필터 순서 등록 | `DbFailureFilter`와 `RequestBodyLimitFilter`를 Spring Session·Security 체인보다 바깥 우선순위로 등록 | `app.request.max-body-size`, `ObjectMapper` | `FilterRegistrationBean` 2개 |
| [`.../common/InputIntegrityConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/InputIntegrityConfiguration.java) | MVC 입력 무결성·엄격 JSON 구성 | MVC 전용 Jackson 변환기에 `FAIL_ON_UNKNOWN_PROPERTIES` + 제어문자 거부 문자열 역직렬화기 적용 + 쿼리 파라미터 제어문자 차단 `HandlerInterceptor` 등록 | MVC HTTP 요청 본문/쿼리 | 400 `validation` 거부(외부 OAuth `RestClient`는 영향 없음) |
| [`.../common/MigrationDataSourceConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/MigrationDataSourceConfiguration.java) | Flyway 전용 비-풀 DataSource 구성 | 앱 Hikari 풀의 `statement_timeout`/`socketTimeout`에 걸리지 않도록 Flyway 전용 커넥션(`@FlywayDataSource`, `lock_timeout`만 유지) 생성 | `DB_URL`, `DB_USERNAME`, `DB_PASSWORD`, `app.db.lock-timeout` | Flyway 전용 `DataSource` |
| [`.../common/MigrationJob.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/MigrationJob.java) | 독립 Flyway CLI 러너(121줄) | Spring 없이 `migrate`(DB 기동 대기 후 적용) 또는 `await`(미적용 마이그레이션 0개 될 때까지 폴링 — k8s initContainer용) 실행 | CLI 인자 `migrate\|await`, `DB_*` env | 종료 코드 0(완료) / 1(오류/시간초과) |
| [`.../common/PageResponse.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/PageResponse.java) | 공용 페이지 응답 레코드 | `{items, page, size, totalElements, totalPages}` 변환(`PageResponse.of(Page, mapper)`) | Spring `Page<S>`, 매퍼 함수 | 표준 페이징 JSON |
| [`.../common/Paging.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/Paging.java) | 페이징·오프셋 상한 검증기 | `page >= 0`, `1 <= size <= maxSize`, `page * size <= 10,000`(깊은 OFFSET 스캔 방지) 검사 | `page`, `size`, `maxSize` | 통과 또는 400 `validation` + `fields` |
| [`.../common/ParameterConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/ParameterConfiguration.java) | 대소문자 무시 Enum 변환기 등록 | 쿼리·경로 Enum 파라미터의 trim + 대소문자 무시 매핑(`?status=suspended` 등) | 문자열 파라미터 | Enum 상수 또는 변환 실패(400 `validation`) |
| [`.../common/PgTrgmFailureAnalyzer.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/PgTrgmFailureAnalyzer.java) | `pg_trgm` 기동 실패 분석기 | Flyway V8 `CREATE EXTENSION pg_trgm` 권한 부족 오류를 원인과 슈퍼유저 조치 명령이 담긴 `FailureAnalysis`로 변환 | 기동 예외(`Throwable`) | 사람이 읽기 쉬운 기동 실패 리포트 |
| [`.../common/RateLimitProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RateLimitProperties.java) | `app.rate-limit.*` 정책 바인딩 | 로그인(계정+IP 5/15m, IP 30/1h), 가입(10/1h), step-up(5/15m), 글(3/1m·30/1h), 댓글(10/1m), presign(60/1h, maxPending=20) 한도 및 최장 창 계산 | `RATE_LIMIT_*` env | 검증된 정책 레코드 |
| [`.../common/RateLimitedException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RateLimitedException.java) | 429 레이트리밋 초과 예외 | `retryAfterSeconds`를 담아 429 `rate_limited` + `Retry-After` 헤더 생성 유도 | `RateLimiter`, `OtpRateLimiter` | 429 JSON + `Retry-After` 헤더 |
| [`.../common/RateLimiter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RateLimiter.java) | DB 슬라이딩 창 공용 리미터(156줄) | `(bucket, SHA-256(key))`별 PostgreSQL 트랜잭션 advisory lock으로 직렬화해 `rate_limit_events` 카운트·삽입(`hit`), 예약·해제(`reserve`/`release`) 수행 | `Rule(bucket, key, Policy)...` | `Reservation(ids)` 또는 `RateLimitedException` |
| [`.../common/RequestBodyLimitFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/RequestBodyLimitFilter.java) | 64KB 요청 본문 크기 제한 필터(182줄) | `Content-Length` 사전 검사 + chunked 스트림 카운팅 래퍼로 64KB 초과 요청 즉시 차단(form 크기 초과 포함) | 모든 HTTP 요청 스트림 | 통과 또는 413 `payload_too_large` JSON |
| [`.../common/SchedulingConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/SchedulingConfiguration.java) | 분산 스케줄링(`@EnableScheduling`+ShedLock) 구성 | PostgreSQL `shedlock` 테이블 기반 `JdbcTemplateLockProvider`(`usingDbTime`) 등록 | `JdbcTemplate`, `app.scheduling.lock-at-least-for` | 다중 인스턴스 중복 실행 방지 `LockProvider` |
| [`.../common/SqlErrors.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/SqlErrors.java) | JDBC `SQLException` 원인 추출 유틸 | 드라이버 비종속적으로 원인 사슬에서 `sqlState`, PostgreSQL `constraintName`, 특정 제약 위반(`violates`) 판별 | `Throwable`, 제약명 | SQLState·제약명·일치 여부 |
| [`.../common/Timestamped.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/common/Timestamped.java) | 시계 주입 대상 엔티티 인터페이스 | `onCreate(Instant)`, `onUpdate(Instant)` 콜백 계약 정의 | `ClockEntityListener` | 엔티티 시각 필드 초기화/갱신 |
| [`.../board/post/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post) | 게시글·좋아요·조회수·검색 도메인 패키지(15개 파일) | 글 CRUD(낙관적 잠금·soft delete), 목록 필터/정렬(`latest`/`popular`)/FTS+trgm 검색, 멱등 좋아요, 30분 중복 제거 조회수 집계 제공 | `/api/posts/**` | 글 요약/상세 JSON, 좋아요·조회수 상태 |
| [`.../post/Post.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/Post.java) | 게시글 JPA 엔티티(`posts`, 220줄) | `author`, `category`, `title`, `content`, `tags`, `likeCount`, `viewCount`, `deletedAt`, `hiddenAt`, `@Version version` 및 상태 변경 메서드(`write`/`softDelete`/`hide`/`unhide`/`restore`) | `PostService`, `AdminPostService` | `posts`, `post_tags` 행 |
| [`.../post/PostController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostController.java) | 게시글 REST API(146줄) | `GET /posts`(카테고리·태그·검색어·정렬·페이징·ADMIN `includeHidden`), `GET /posts/{id}`(상세+30분 조회수 기록+`VID` 쿠키), `POST /posts`(201), `PATCH /posts/{id}`, `DELETE /posts/{id}`(204) | 쿼리/경로 파라미터, `PostRequests.Create/Update`, `AuthUser`, `HttpServletRequest/Response` | `PageResponse<PostSummary>`, `PostDetail`, 204 |
| [`.../post/PostLikeController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostLikeController.java) | 좋아요 REST API | `POST /posts/{id}/like`, `DELETE /posts/{id}/like`(둘 다 멱등 200) | `id`, `AuthUser` | `LikeResponse(liked, likeCount)` |
| [`.../post/PostLikeService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostLikeService.java) | 좋아요 서비스 | `FOR NO KEY UPDATE` 가시성 잠금 → `post_likes` PK`(post_id, user_id)` `ON CONFLICT DO NOTHING`/삭제 영향 행 수에 따라 `posts.like_count` SQL ±1 원자 갱신 | `postId`, `AuthUser` | `LikeResponse`, `isLiked` |
| [`.../post/PostQuery.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostQuery.java) | 글 목록 조회 조건 레코드 | `(categorySlug, tag, includeHidden, sort, q)` | `PostController.list` | `PostSpecifications.of` 입력 |
| [`.../post/PostRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostRepository.java) | 게시글 JPA/Specification 리포지토리 | `JpaSpecificationExecutor`, N+1 방지 배치 fetch join(`author`/`category`/`tags`), 잠금 조회 쿼리 | `Specification<Post>`, `id`, `Pageable` | `Page<Post>`, `Optional<Post>` |
| [`.../post/PostRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostRequests.java) | 글 작성/수정 요청 DTO | `Create`/`Update`: `title`(1~100), `content`(1~20000), `categoryId`, `tags`(최대 5), `attachmentIds`(최대 10) Bean Validation | JSON 요청 본문 | 검증된 DTO |
| [`.../post/PostResponses.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostResponses.java) | 글 응답 DTO 모음 | `AuthorRef`, `CategoryRef`, `PostSummary`(발췌 `excerpt` 포함), `PostDetail`(`editable`, `likedByMe`, `attachments` 포함) | `Post`, `AuthUser`, `attachments`, `likedByMe` | JSON 응답 |
| [`.../post/PostSearchDocument.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostSearchDocument.java) | FTS 전용 읽기 매핑 엔티티 | `posts.search_tsv` 생성 컬럼을 `Post` 쓰기에 영향을 주지 않고 Criteria에서 참조하기 위한 보조 매핑 | `PostSpecifications` | `search_tsv` 조인 조건 |
| [`.../post/PostService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostService.java) | 게시글 비즈니스 서비스(218줄, `@Service("postService")`) | 목록·상세 가시성(`canSee`), 작성(분당 3/시간당 30 레이트리밋·`adminOnly` 카테고리 검증·태그 upsert·첨부 연결), 수정/soft delete(낙관적 잠금·소유자/ADMIN 검사) | `PostQuery`, `PostRequests`, `AuthUser`, `id` | `PageResponse<PostSummary>`, `PostDetail`, `ownerOf` |
| [`.../post/PostSort.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostSort.java) | 글 정렬 기준 열거형 | `LATEST`(`createdAt DESC, id DESC`), `POPULAR`(`likeCount DESC, createdAt DESC, id DESC`) 파싱(미지원 값 400) | `sort` 쿼리 문자열 | Spring `Sort` |
| [`.../post/PostSpecifications.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostSpecifications.java) | 동적 JPA Specification 빌더 | 가시성, 카테고리, 태그, FTS(`post_fts`) + 한국어 부분일치 `ILIKE`(와일드카드 이스케이프) 조건 조립 | `PostQuery` | `Specification<Post>` |
| [`.../post/PostViewService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/PostViewService.java) | 조회수 30분 중복 제거 집계 서비스 | `post_views` upsert로 동일 `viewerKey` 30분 창 내 1회만 `posts.view_count + 1` 수행(DB 장애 시 상세 응답 200 유지 + WARN) | `postId`, `viewerKey` | 신규 집계 여부(`boolean`) |
| [`.../post/SearchFunctions.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/SearchFunctions.java) | Hibernate 커스텀 FTS 함수 등록기 | `FunctionContributor` SPI로 `post_fts(search_tsv, q)` → `(?1 @@ websearch_to_tsquery('simple', ?2))` 등록 | Hibernate 부팅 | Criteria/HQL `post_fts` 함수 |
| [`.../post/ViewerKeys.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/post/ViewerKeys.java) | 조회수 방문자 식별키 생성기 | 로그인 사용자는 `u:<userId>`, 익명 사용자는 HttpOnly `VID` 쿠키 발급(미존재/위조 시 교체) 후 `s:<SHA-256(VID)>` 반환 | `AuthUser`, `HttpServletRequest/Response` | 방문자 키 문자열 + 선택 `Set-Cookie: VID` |
| [`.../board/retention/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/retention) · [`RetentionProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/retention/RetentionProperties.java) | 데이터 보존 정리 패키지·설정(2개 파일) | `app.retention.*`(`interval` 1h, `refreshTokenRetention` 7d, `otpRetention` 1d, `batchSize` 1000, `maxItems` 50000, `maxDuration` 10m) 기동 시 검증 | `RETENTION_*` env | 검증된 보존 정책 |
| [`.../retention/RetentionCleanup.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/retention/RetentionCleanup.java) | 5개 테이블 배치 정리 스케줄러(259줄) | ShedLock(`retention-cleanup`) 아래 `refresh_tokens`(살아 있는 토큰 없는 죽은 family만), `otp_challenges`, `post_views`, 미사용 `tags`, `rate_limit_events`를 배치/예산 한도 내에서 테이블별 독립 정리 | `@Scheduled`, `RetentionProperties`, `Clock` | `Result(refreshTokens, otpChallenges, postViews, tags, rateLimitEvents)` |
| [`.../board/security/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security) | 단일 보안 체인·인가·운영 안전성 패키지(17개 파일) | Bearer JWT / Session+CSRF 통합 체인, DB 최신 역할/상태 동기화, 정지·step-up 쓰기 차단, 손상 세션 복구, 운영 안전 fail-fast 검사 | 모든 `/api/**` 요청, `Environment` | `SecurityFilterChain`, 401/403 JSON, 기동 차단 |
| [`.../security/SecurityConfig.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SecurityConfig.java) | 단일 `SecurityFilterChain` 구성(266줄) | 경로별 인가(`/admin/**` ADMIN, 공개 GET/인증 엔드포인트, 기본 authenticated), Bearer JWT Resource Server + CookieCsrfTokenRepository(Bearer 면제) + 커스텀 필터 순서 배치 + `PasswordEncoder` 빈 등록 | `JwtTokenService`, `OAuth2LoginCustomizer`, 보안 필터 빈 | 단일 `SecurityFilterChain` |
| [`.../security/BearerRequests.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/BearerRequests.java) | Bearer 경로 판별 유틸 | `Authorization: Bearer ...` 헤더 존재 여부로 세션/CSRF 우회 경로 결정 | `HttpServletRequest` | `boolean` |
| [`.../security/ClientIpResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/ClientIpResolver.java) | 신뢰 클라이언트 IP 추출기 | `app.client-ip.header`(운영 `CloudFront-Viewer-Address`)에서 IP:port 파싱, 미설정 시 `remoteAddr`, 헤더 누락 시 1분 주기 WARN | `HttpServletRequest`, `app.client-ip.header` | 정규화 IP 문자열 |
| [`.../security/CorruptSessionFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/CorruptSessionFilter.java) | 손상된 직렬화 세션 복구 필터 | 배포 후 역직렬화 불가 세션 예외를 포착해 세션 삭제·쿠키 만료 후 익명으로 진행(500 방지) | `HttpServletRequest/Response` | 정리된 익명 요청 흐름 |
| [`.../security/CurrentUserFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/CurrentUserFilter.java) | DB 최신 역할·상태 동기화 필터 | 매 인증 요청마다 `UserRepository`에서 최신 `role`/`status`를 읽어 `AuthUserAuthentication` 교체(강등된 ADMIN 즉시 차단, 삭제 계정은 비인증 처리) | `SecurityContext`, `UserRepository` | 최신화된 `AuthUserAuthentication` |
| [`.../security/JsonSecurityErrorHandler.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/JsonSecurityErrorHandler.java) | 401/403 JSON 보안 오류 핸들러 | `AuthenticationEntryPoint`/`AccessDeniedHandler` 구현: 리다이렉트 없이 표준 JSON + 401 시 `WWW-Authenticate: Bearer` 응답 | 보안 예외(`AuthenticationException`/`AccessDeniedException`) | 401/403 JSON 응답 |
| [`.../security/LenientBearerTokenResolver.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/LenientBearerTokenResolver.java) | 만료 Bearer 관용 리졸버 | refresh·logout·공개 GET 경로에서 **만료만 된** Bearer 토큰을 무시해 익명 진행 허용(서명 위조·보호 API는 401 유지) | `HttpServletRequest`, `JwtTokenService` | 토큰 문자열 또는 `null` |
| [`.../security/OwnedResource.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/OwnedResource.java) | 소유 리소스 마커 인터페이스 | `getOwnerId()` 계약 정의(`Post`, `Comment` 등 구현) | `OwnershipChecker` | 소유자 ID(`Long`) |
| [`.../security/OwnershipChecker.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/OwnershipChecker.java) | `@PreAuthorize` 소유권 검사기(`@Component("ownership")`) | `canModify`(본인 또는 ADMIN) 및 `isOwner` 판정 | `Authentication`, `ownerId`/`OwnedResource` | 인가 여부(`boolean`) |
| [`.../security/ProductionMode.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/ProductionMode.java) | 운영 모드 판별기 | `PRODUCTION_MODE=auto`일 때 `PUBLIC_BASE_URL`이 `https://`면 운영 모드로 판정(`true`/`false` 강제 가능) | `Environment` | `boolean` |
| [`.../security/ProductionSafetyCheck.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/ProductionSafetyCheck.java) | 운영 안전 설정 fail-fast 검증기 | `BeanFactoryPostProcessor`: 운영 모드에서 dev JWT/OTP 키, `COOKIE_SECURE=false`, `SMS_PROVIDER=console`, 기본 DB 비밀번호, `CLIENT_IP_HEADER` 누락 등 위반 항목 전부 나열 후 기동 중단 | `Environment` | 안전 통과 또는 기동 실패 예외 |
| [`.../security/SessionLoginRecheckFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SessionLoginRecheckFilter.java) | 세션 로그인-정지 경쟁 방어 필터 | 세션 저장 직후 DB에서 사용자 `status`를 재확인해 `ACTIVE`가 아니면(또는 확인 실패 시) 해당 사용자 모든 세션 즉시 삭제 | 로그인 응답 완료 시점 `HttpServletRequest` | 정지 계정 잔존 세션 제거 |
| [`.../security/SessionUnlessBearerSecurityContextRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SessionUnlessBearerSecurityContextRepository.java) | Bearer/Session 분기 컨텍스트 저장소 | Bearer 요청이면 요청 범위 저장소만 사용해 세션 쿠키 무시·생성 금지, 그 외에는 `HttpSessionSecurityContextRepository` 위임 | `HttpServletRequest` | 격리된 `SecurityContext` 로드/저장 |
| [`.../security/StepUpRequiredException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/StepUpRequiredException.java) · [`StepUpRequiredWriteFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/StepUpRequiredWriteFilter.java) | 제한 세션 쓰기 차단 예외·필터 | `AuthUser.stepUpRequired()==true`인 사용자의 상태 변경 요청(logout·step-up·로그인 계열 제외)을 403 `step_up_required`로 차단 | 인증 완료 쓰기 요청 | 통과 또는 403 `step_up_required` JSON |
| [`.../security/SuspendedUserException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SuspendedUserException.java) · [`SuspendedUserWriteFilter.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/security/SuspendedUserWriteFilter.java) | 정지 계정 쓰기 차단 예외·필터 | `AuthUser.isSuspended()` 사용자의 모든 쓰기 요청(로그인 계열·logout 제외)을 403 `suspended`로 차단(읽기 허용) | 인증 완료 쓰기 요청 | 통과 또는 403 `suspended` JSON |
| [`.../board/sms/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms) | SMS 발송·전화번호 정규화 패키지(8개 파일) | `libphonenumber` 기반 E.164·국가/휴대폰 유형 검증 및 `console`/`memory`/`aws` 3종 발송기 전략 패턴 제공 | `app.sms.*`, 원시 번호, OTP 메시지 | 정규화 E.164, SMS 발송 또는 400/503 |
| [`.../sms/SmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsSender.java) | SMS 발송 전략 인터페이스 | `send(String e164, String message)` 계약 정의 | `PhoneOtpService` | 구현체별 발송 |
| [`.../sms/ConsoleSmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/ConsoleSmsSender.java) | 로컬 개발 콘솔 발송기 | 번호 마스킹 후 로그로 인증번호 출력(E2E가 로그에서 파싱, 운영 모드 기동 차단) | `e164`, `message` | `[SMS console]` 로그 라인 |
| [`.../sms/EndUserMessagingSmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/EndUserMessagingSmsSender.java) | AWS End User Messaging 발송기 | `PinpointSmsVoiceV2Client.sendTextMessage(TRANSACTIONAL)` 호출(타임아웃 적용), 오류 시 민감값 없이 `SmsDeliveryException` 발생 | `e164`, `message`, `SmsProperties.Aws` | AWS SMS 발송 또는 503 `sms_unavailable` |
| [`.../sms/InMemorySmsSender.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/InMemorySmsSender.java) | 테스트용 메모리 SMS 수신함 | 번호별 발송 메시지 리스트 보관(`messagesTo`, `lastMessageTo`, `clear`) | `e164`, `message` | 통합 테스트 검증용 인메모리 수신함 |
| [`.../sms/PhoneNumbers.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/PhoneNumbers.java) | libphonenumber E.164·허용지역 검증기 | `normalize`(E.164 변환), `sendable`(허용 국가코드 `KR` + 휴대폰 유형만 허용, SMS pumping 차단), `mask`(로그 마스킹) | 원시 번호, `SmsProperties` | E.164 문자열, 마스킹 문자열, 또는 400 `invalid_phone`/`phone_not_allowed` |
| [`.../sms/SmsConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsConfiguration.java) | `SmsSender` 구현체 선택 구성 | `app.sms.provider` 값(`console`/`memory`/`aws`)에 따라 빈 등록(`aws`일 때만 SDK 클라이언트 생성) | `SmsProperties` | `SmsSender` 빈 |
| [`.../sms/SmsDeliveryException.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsDeliveryException.java) | SMS 발송 실패 예외 | 번호·인증번호를 메시지에 싣지 않는 발송 예외(503 `sms_unavailable` 매핑) | `EndUserMessagingSmsSender` | 503 JSON 오류 |
| [`.../sms/SmsProperties.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/sms/SmsProperties.java) | `app.sms.*` 설정 바인딩·검증 | `provider`, `defaultRegion`, `allowedRegions`(ISO 국가코드 검증), `Aws(region, originationIdentity, configurationSetName, apiCallTimeout, apiCallAttemptTimeout)` 검증 | `SMS_*` env | 검증된 SMS 설정 |
| [`.../board/tag/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag) | 태그 정규화·집계 패키지(5개 파일) | NFC+소문자 정규화, 동시 안전 upsert, 보이는 글 기준 인기 태그 목록 API 제공 | `GET /api/tags`, 글 작성/수정 태그 목록 | `List<TagCount>`, `List<Tag>` |
| [`.../tag/Tag.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/Tag.java) | 태그 JPA 엔티티(`tags`) | 정규화 고유 `name`(UNIQUE) 보유 | `TagService` | `tags` 테이블 행 |
| [`.../tag/TagController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagController.java) | 태그 공개 REST API | `GET /tags` — 보이는 글에 쓰인 태그만 글 수 내림차순 조회(`?q=` 접두어 이스케이프, `?limit=`) | `q`, `limit` | `List<TagCount(name, postCount)>` |
| [`.../tag/TagNames.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagNames.java) | 태그 이름 정규화기 | NFC → strip → 내부 연속 공백 1칸 → 소문자(`Locale.ROOT`), 1~30 코드포인트 검증 + 검색 접두어 정규화 | 원시 태그 문자열 | 정규화 태그명 또는 400 |
| [`.../tag/TagRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagRepository.java) | 태그 리포지토리 | 이름 집합 조회, `INSERT ... ON CONFLICT DO NOTHING` upsert, 보이는 글 집계 쿼리 | 이름 목록, `q`, `limit` | `Tag` 목록, 집계 결과 |
| [`.../tag/TagService.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/tag/TagService.java) | 태그 해석·생성 서비스 | `normalizeAll`(중복 제거·최대 5개), `resolve`(동시성 안전 upsert 후 재조회) | `Collection<String>` | 영속 `List<Tag>` |
| [`.../board/user/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user) | 통합 계정 모델 패키지(7개 파일) | `users` 1:N `user_identities` 핵심 엔티티·열거형·리포지토리 제공(`decision-4`) | 인증·게시판·관리자 서비스 | 영속 사용자·로그인 수단 상태 |
| [`.../user/AuthProvider.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/AuthProvider.java) | 7종 로그인 수단 열거형 | `LOCAL`, `GOOGLE`, `GITHUB`, `NAVER`, `KAKAO`, `COGNITO`, `PHONE` | `UserIdentity`, OAuth/OTP 서비스 | DB `provider` 값 |
| [`.../user/Role.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/Role.java) | 사용자 역할 열거형 | `USER`, `ADMIN` 및 `authority()`(`ROLE_USER`/`ROLE_ADMIN`) | `User`, `AuthUserAuthentication` | Spring Security `GrantedAuthority` |
| [`.../user/UserStatus.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserStatus.java) | 계정 상태 열거형 | `ACTIVE`, `SUSPENDED` | `User`, `SuspendedUserWriteFilter` | 쓰기 차단·관리자 필터 기준 |
| [`.../user/User.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/User.java) | 통합 계정 엔티티(`users`) | `nickname`, 표시용 `email`/`phone`, `role`, `status`, `createdAt`, `updatedAt` 및 `suspend`/`unsuspend`/`changeRole` 관리 | 가입·관리자 서비스 | `users` 테이블 행 |
| [`.../user/UserIdentity.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserIdentity.java) | 로그인 수단 엔티티(`user_identities`) | 고유 키 `(provider, subject)` → `user` 매핑 및 수단별 `email`, `linkedAt` 저장 | `IdentityResolver`, `LocalAccountService` | `user_identities` 테이블 행 |
| [`.../user/UserIdentityRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserIdentityRepository.java) | 수단 리포지토리 | `(provider, subject)` 조회, `userId`별 연결 순 조회·개수·제공자 목록 배치 조회 | `provider`, `subject`, `userId` | `Optional<UserIdentity>`, 목록 |
| [`.../user/UserRepository.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/java/com/example/board/user/UserRepository.java) | 사용자 리포지토리 | `CurrentUserFilter`용 경량 `(role, status)` 프로젝션 조회, 관리자 검색·상태 필터 페이징, ADMIN 수 카운트 | `id`, `q`, `status`, `Pageable` | 프로젝션·`Page<User>` |
| [`backend/src/main/resources/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources) | 리소스·SPI·설정·Flyway 루트(20개 파일) | 앱 설정, Hibernate/Spring SPI 등록, PostgreSQL 스키마 마이그레이션 V1~V16 보관 | Spring Boot 클래스패스 | 런타임 구성 및 DB 스키마 |
| [`.../resources/application.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/application.properties) | 백엔드 기본 설정(225줄) | `/api` 컨텍스트, Hikari+PostgreSQL 17+ 타임아웃(5s/5s/10s), `ddl-auto=validate`, 64KB 요청 상한, Actuator health, Spring Session 14d, JWT/OAuth 5종/SMS/OTP/Uploads/ShedLock/Retention/RateLimit 기본값·env 바인딩 | 환경변수(`${DB_URL:...}` 등) | 전체 앱 설정 바인딩 |
| [`.../resources/application-k8s.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/application-k8s.properties) | k8s 프로필 오버라이드 | `spring.flyway.enabled=false`(기동 마이그레이션 끄고 `board-migrate` Job에 위임) 및 k8s 프로브 활성화 | `SPRING_PROFILES_ACTIVE=k8s` | k3d/k8s 전용 런타임 구성 |
| [`.../resources/META-INF/services/org.hibernate.boot.model.FunctionContributor`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/META-INF/services/org.hibernate.boot.model.FunctionContributor) | Hibernate SPI 등록 | `com.example.board.post.SearchFunctions` 자동 등록 | Hibernate ServiceLoader | `post_fts` 함수 활성화 |
| [`.../resources/META-INF/spring.factories`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/META-INF/spring.factories) | Spring Boot FailureAnalyzer 등록 | `PgTrgmFailureAnalyzer`를 `org.springframework.boot.diagnostics.FailureAnalyzer`로 등록 | Spring Boot 기동 실패 시 | `pg_trgm` 원인·해결 안내 출력 |
| [`.../resources/db/migration/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration) · [`V1__baseline.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V1__baseline.sql) ~ [`V16__retention_cleanup_indexes.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V16__retention_cleanup_indexes.sql) | Flyway SQL 마이그레이션 16개 파일 | [`V1__baseline.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V1__baseline.sql)(베이스라인) → [`V2__accounts_and_sessions.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V2__accounts_and_sessions.sql)(`users`, `user_identities`, `local_credentials`, `refresh_tokens`, `SPRING_SESSION`) → [`V3__otp_challenges.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V3__otp_challenges.sql)(`otp_challenges`+phone/ip 인덱스) → [`V4__refresh_token_step_up.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V4__refresh_token_step_up.sql)(`step_up_required` 컬럼) → [`V5__board.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V5__board.sql)(`categories`+시드, `posts`, `tags`, `post_tags`) → [`V6__comments_likes_views.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V6__comments_likes_views.sql)(`comments`, `post_likes`, `post_views`, `like_count`/`view_count`) → [`V7__post_search.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V7__post_search.sql)(`search_tsv` 생성 컬럼+GIN) → [`V8__post_search_trgm.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V8__post_search_trgm.sql)(`pg_trgm` 확장+제목/본문 GIN) → [`V9__attachments.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V9__attachments.sql)(`attachments`) → [`V10__admin_actions.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V10__admin_actions.sql)(`admin_actions`) → [`V11__rate_limit_events.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V11__rate_limit_events.sql)(`rate_limit_events`) → [`V12__post_version.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V12__post_version.sql)(`posts.version` 낙관적 잠금) → [`V13__attachment_orphan_cleanup.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V13__attachment_orphan_cleanup.sql)(`detached_at`+정리 인덱스) → [`V14__shedlock.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V14__shedlock.sql)(`shedlock`) → [`V15__attachment_cleanup_start.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V15__attachment_cleanup_start.sql)(`attachment_cleanup_start` 배포 유예 기준시각) → [`V16__retention_cleanup_indexes.sql`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/main/resources/db/migration/V16__retention_cleanup_indexes.sql)(보존 정리 전용 인덱스 4개) | PostgreSQL 18 DB, Flyway / `MigrationJob` | 전체 프로덕션 DB 스키마 및 `flyway_schema_history` |

#### 1.3.7 백엔드 테스트 (`backend/src/test/`, 140개 파일)

> 모든 통합 테스트는 `@IntegrationTest` 메타 애너테이션으로 단일 Spring Boot 컨텍스트 + Testcontainers(PostgreSQL 18 + Chainguard MinIO) + WireMock(`OAuthProviderStub`) + `MutableClock`을 공유해 빠르고 결정적인 동시성·보안·장애 주입 검증을 수행합니다.

| 경로 | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backend/src/test/java/com/example/board/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board) | 백엔드 테스트 스위트 루트(140개 파일) | 단위·통합·보안 매트릭스·동시성·장애 주입 테스트 및 공용 테스트 픽스처 보관 | `./gradlew test` (JUnit 5 + Testcontainers) | 테스트 패스/실패 및 `-Pcoverage` 시 JaCoCo XML |
| [`.../test/.../BoardApplicationScaffoldTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/BoardApplicationScaffoldTest.java) | 스캐폴드 단위 테스트 | `BoardApplication`에 `@SpringBootApplication` 애너테이션 존재 검증 | 리플렉션 | 스캐폴드 단언 |
| [`.../test/.../HealthEndpointTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/HealthEndpointTest.java) | 헬스·Flyway 기동 테스트 | `/api/actuator/health` `UP` 및 Flyway 베이스라인 적용 검증 | 실제 HTTP + Testcontainers PG | 200 UP 및 스키마 적용 단언 |
| [`.../test/.../TestBoardApplication.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/TestBoardApplication.java) | Testcontainers 로컬 실행 진입점 | `TestcontainersConfiguration`과 함께 `BoardApplication` 기동 | `main(args)` | 로컬 임시 컨테이너 앱 |
| [`.../test/.../TestcontainersConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/TestcontainersConfiguration.java) | 공용 Testcontainers 빈 구성 | `postgres:18-alpine` (`@ServiceConnection`) + Chainguard `minio` 컨테이너·버킷 초기화 및 프로퍼티 주입 | Docker/Podman 소켓 | 통합 테스트용 PG/MinIO 연결 |
| [`.../test/.../admin/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin) | 관리자 API·보안·장애 테스트(8개 파일) | 카테고리·글·사용자·세션 폐기·감사 로그·권한 매트릭스 검증 | `Api`, `AuthClient` | 관리자 불변식 검증 |
| [`.../test/.../admin/AdminCategoryApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminCategoryApiTest.java) | 관리자 카테고리 CRUD 테스트(6건) | 생성·기본값·검증·수정·삭제·감사 기록 확인 | ADMIN 요청 | 200/204/400/409 검증 |
| [`.../test/.../admin/AdminCategoryIntegrityTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminCategoryIntegrityTest.java) | 카테고리 무결성 제약 분기 테스트(3건) | `categories_slug_uk` 위반만 409 `slug_taken`, 기타 제약 위반은 별도 처리 검증 | 중복 slug·기타 DB 예외 | 409 vs 400/500 분기 검증 |
| [`.../test/.../admin/AdminCategorySortOrderTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminCategorySortOrderTest.java) | 카테고리 `sortOrder` 범위 테스트(3건) | 0~10000 범위 경계 검증 및 자동 기본 정렬값 오버플로 방지 확인 | 범위 내/외 `sortOrder` | 400 `validation` (`fields.sortOrder`) 검증 |
| [`.../test/.../admin/AdminPostApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminPostApiTest.java) | 관리자 글 숨김/복구·감사 테스트(5건) | `hide`/`unhide`/`restore`, 복구 후 재편집 가능 여부, `/admin/actions` 조회 검증 | ADMIN 요청, 글 ID | 상태 전이 및 감사 로그 단언 |
| [`.../test/.../admin/AdminRevokeSessionsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminRevokeSessionsTest.java) | 세션 끊기 재시도 API 테스트(4건) | `POST /admin/users/{id}/sessions/revoke`의 활성 세션 삭제, 실패 시 경고, 가드 검증 | ADMIN 요청, 대상 세션 | 200 `{warnings}` 및 세션 삭제 확인 |
| [`.../test/.../admin/AdminSecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminSecurityMatrixTest.java) | `/api/admin/**` 보안 매트릭스 테스트 | 익명 401, 비-ADMIN 403, ADMIN도 CSRF 및 step-up 제한 적용 검증 | 익명/USER/ADMIN/step-up 요청 | 상태 코드 매트릭스 통과 |
| [`.../test/.../admin/AdminSuspendSessionFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminSuspendSessionFailureTest.java) | 정지 시 세션 삭제 실패 복원력 테스트(2건) | 세션 삭제 예외가 나도 정지 커밋은 유지되고 200 + `warnings:["session_revoke_failed"]` 응답 확인 | 실패 주입 + 정지 요청 | 커밋 유지 + 경고 반환 검증 |
| [`.../test/.../admin/AdminUserApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/admin/AdminUserApiTest.java) | 관리자 사용자 목록·정지/해제 테스트(6건) | 검색·상태 필터·providers 포함, 정지 즉시 반영, 해제 복구, 자기/타 ADMIN 정지 금지 검증 | ADMIN 요청 | 상태·토큰 폐기·403/400 검증 |
| [`.../test/.../attachment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment) | 첨부 업로드·정합성·정리 테스트(16개 파일) | presign·MinIO PUT·confirm·할당량·만료/정리 경쟁·S3 장애·타임아웃 전수 검증 | MinIO Testcontainer, `StorageProbe`, `MutableClock`, `RowLock` | 첨부 정합성·경쟁 안전성 검증 |
| [`.../test/.../attachment/AttachmentCleanupMigrationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentCleanupMigrationTest.java) | V15 배포 유예 마이그레이션 테스트 | V13 이전 `detached_at` 백필 및 `attachment_cleanup_start` 기록 검증 | Flyway DB 상태 | 배포 직후 기존 고아 즉시 삭제 방지 확인 |
| [`.../test/.../attachment/AttachmentConfirmTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentConfirmTest.java) | 첨부 확정(`confirm`) 테스트(4건) | 본인 전용, 미업로드 400, 타입/크기 불일치 시 객체 삭제, `pending` 태그 제거 검증 | `UploadClient`, MinIO | CONFIRMED 상태 및 객체 정합성 |
| [`.../test/.../attachment/AttachmentExpiryRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentExpiryRaceTest.java) | 만료·정리·confirm 경쟁 테스트(6건) | 만료 410, 동시 confirm/정리 시 DB 행 선삭제 후 객체 삭제 불변식 검증 | `MutableClock`, `RowLock`, `Parallel` | 객체 유실/고아 없음 검증 |
| [`.../test/.../attachment/AttachmentFlowTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentFlowTest.java) | MinIO End-to-End 업로드·CORS 테스트(2건) | presign→실제 PUT→confirm→글 연결→조회 및 CORS preflight 검증 | MinIO Testcontainer | 전 구간 정상 동작 확인 |
| [`.../test/.../attachment/AttachmentPresignTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentPresignTest.java) | presign 정책·덮어쓰기 방지 테스트(10건) | 허용 MIME·5MB 상한, `status=pending` 태그, `If-None-Match: *` 재업로드 차단 검증 | `UploadClient` | 200/400 및 S3 조건부 PUT 거부 확인 |
| [`.../test/.../attachment/AttachmentStorageFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/AttachmentStorageFailureTest.java) | S3 오류 503 변환 테스트(4건) | Head 403/5xx/연결불가, 태그 제거 실패 시 503 `storage_unavailable` 응답 확인 | `StorageProbe` 장애 주입 | 503 JSON 계약 검증 |
| [`.../test/.../attachment/CleanupBudgets.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/CleanupBudgets.java) | 정리 예산 테스트 헬퍼 | 테스트용 `CleanupBudget` 건수/시간 조절 유틸 | 정리 테스트 클래스 | 결정적 예산 한도 주입 |
| [`.../test/.../attachment/OrphanAttachmentCleanupRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/OrphanAttachmentCleanupRaceTest.java) | 고아 정리 vs 재연결/복구 경쟁 테스트(3건) | 조건부 DELETE와 동시 재연결·글 복구 충돌 시 데이터 보존 검증 | `RowLock`, `OrphanAttachmentCleanup` | 재연결/복구 우선 보존 확인 |
| [`.../test/.../attachment/OrphanAttachmentCleanupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/OrphanAttachmentCleanupTest.java) | 고아·삭제 글 첨부 지연 삭제 테스트(9건) | 7일 유예 경과 후 삭제, 유예 내 재연결·복구 유지, 예산 제한 검증 | `MutableClock`, MinIO | 지연 삭제 정책 전수 검증 |
| [`.../test/.../attachment/PendingAttachmentCleanupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PendingAttachmentCleanupTest.java) | 미확정 PENDING 정리 테스트(4건) | 24시간 초과 PENDING 행·객체 삭제, 미태그 고아 WARN, 건수 예산, `@Scheduled` 확인 | `MutableClock`, `StorageProbe` | PENDING 정리 동작 검증 |
| [`.../test/.../attachment/PostAttachmentTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PostAttachmentTest.java) | 글-첨부 연결 권한 테스트(8건) | 작성/수정 시 본인 CONFIRMED 첨부만 연결, 타인 첨부·ADMIN 대리 연결 차단 검증 | `UploadClient`, `Post` API | 403/400 및 `attachments` 상세 노출 확인 |
| [`.../test/.../attachment/PresignQuotaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PresignQuotaTest.java) | presign 할당량·동시성 테스트(5건) | PENDING 20개 상한(409), 동시 요청 직렬화, confirm 시 해제, 시간당 60회(429) 검증 | `Parallel`, `UploadClient` | 409/429 및 정확한 카운팅 검증 |
| [`.../test/.../attachment/PresignTransactionTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/PresignTransactionTest.java) | presign 트랜잭션 외부 서명 테스트(2건) | SDK 서명이 DB 트랜잭션 밖에서 실행되고 서명 실패 시 행 미생성 확인 | `StorageProbe` | DB 커넥션 점유 방지 검증 |
| [`.../test/.../attachment/S3ClientTimeoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/S3ClientTimeoutTest.java) | S3 클라이언트 타임아웃 테스트(4건) | 기본값·설정·잘못된 값 거부 및 지연 서버 타임아웃 503 확인 | WireMock/로컬 소켓 지연 | 타임아웃 fail-fast 검증 |
| [`.../test/.../attachment/StorageProbe.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/StorageProbe.java) | 테스트 전용 `@Primary` 저장소 데코레이터 | 평소 MinIO 위임, 테스트별 콜백/장애 주입 훅 제공 | 통합 테스트 컨텍스트 | S3 장애·경쟁 결정적 재현 |
| [`.../test/.../attachment/UploadConfigurationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/attachment/UploadConfigurationTest.java) | 업로드 설정 분기·검증 테스트(5건) | 버킷 미설정 시 비활성(503), 설정 시 활성, 유예기간/예산/공개 URL 검증 | `ApplicationContextRunner` | 설정 바인딩·유효성 검증 |
| [`.../test/.../auth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth) | 인증 코어 테스트(11개 파일 + 5개 하위 패키지 32개 파일) | 가입·로그인·로그아웃·me·refresh·레이트리밋·정지 경쟁·만료 Bearer·OAuth 5종·OTP 전수 검증 | `AuthClient`, `OAuthFlow`, `PhoneClient`, `RowLock` | 인증 계약·보안 경계 검증 |
| [`.../test/.../auth/AdminBootstrapTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/AdminBootstrapTest.java) | 첫 ADMIN 기동 승격 테스트(7건) | 가입 시 비승격, 기동 시 기존 LOCAL 계정 1회 승격, 비-LOCAL 무시 확인 | `AdminBootstrap`, `UserRepository` | 안전한 ADMIN 부트스트랩 검증 |
| [`.../test/.../auth/AuthRateLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/AuthRateLimitTest.java) | 로그인·가입·step-up 레이트리밋 통합 테스트(12건) | 계정+IP 5회, IP 30회, 동시 실패 직렬화, 성공 비카운팅, 창 경과 해제 검증 | `Parallel`, `MutableClock` | 429 + `Retry-After` 검증 |
| [`.../test/.../auth/AuthRateLimitsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/AuthRateLimitsTest.java) | `AuthRateLimits` 예약 해제 복원력 단위 테스트(3건) | `release()` 실패 시에도 성공 응답 유지·원래 예외 마스킹 방지 확인 | Mock `RateLimiter` | 장애 격리 단언 |
| [`.../test/.../auth/ExpiredBearerTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/ExpiredBearerTest.java) | 만료 Bearer 경계 테스트(6건) | 만료 토큰으로 refresh/logout/공개 GET 통과, 보호 API 및 위조 서명 401 유지 확인 | 만료/위조 JWT | `LenientBearerTokenResolver` 검증 |
| [`.../test/.../auth/LoginSuspensionRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/LoginSuspensionRaceTest.java) | 로그인 vs 정지 동시성 테스트(3건) | JWT 로그인·세션 로그인·refresh 로테이션이 정지와 겹쳐도 활성 세션/토큰 미잔존 확인 | `RowLock`, `Parallel` | 정지 즉시 무효화 불변식 검증 |
| [`.../test/.../auth/LoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/LoginTest.java) | `POST /auth/login` 테스트(11건) | 세션 로그인·CSRF·세션 고정 방지·CSRF 회전, `?token=jwt` 발급, 잘못된 자격 비노출 검증 | `AuthClient` | 세션·JWT 양쪽 로그인 계약 검증 |
| [`.../test/.../auth/LogoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/LogoutTest.java) | `POST /auth/logout` 테스트(7건) | 세션 무효화·CSRF 필수, 익명 no-op, Bearer refresh family 폐기 검증 | `AuthClient` | 204 및 세션/토큰 무효화 검증 |
| [`.../test/.../auth/MeTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/MeTest.java) | `GET /auth/me` 테스트(5건) | 세션/Bearer 조회, 익명·삭제 계정 401, 최신 상태 반영 검증 | `AuthClient` | `UserSummary` 및 401 검증 |
| [`.../test/.../auth/RefreshTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/RefreshTest.java) | `POST /auth/token/refresh` 테스트(8건) | 로테이션, CSRF 면제, 무효/공백 401/400, 재사용 감지 시 family 전체 폐기 검증 | `AuthClient` | 토큰 로테이션·재사용 방어 검증 |
| [`.../test/.../auth/SignupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/SignupTest.java) | `POST /auth/signup` 테스트(7건) | LOCAL 계정 생성, 비자동로그인, CSRF 필수, 경계값·중복 409 검증 | `AuthClient` | 가입 검증·409/400 계약 확인 |
| [`.../test/.../auth/SuspendedSessionLoginFamilyTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/SuspendedSessionLoginFamilyTest.java) | 정지 세션의 로그인 계열 허용 테스트(6건) | 정지 세션 쿠키가 남아도 타 계정 로그인·가입·refresh·OTP는 각 계약대로 동작, 수단 연결은 차단 확인 | 정지 세션/Bearer | 필터 예외 경로 검증 |
| [`.../test/.../auth/identity/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity) (`IdentitiesApiTest`, `IdentityLinkTest`, `IdentityResolverTest`, `KakaoAccountCreationTest`, `NicknamesTest`) | 수단 조회·연결/해제·해석·닉네임 테스트(5개 파일) | [`IdentitiesApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/IdentitiesApiTest.java)(목록·해제·타인 404·마지막 수단 409, 8건), [`IdentityLinkTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/IdentityLinkTest.java)(명시적 연결·Bearer 차단·중복 409, 11건), [`IdentityResolverTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/IdentityResolverTest.java)(이메일 자동 병합 금지, 6건), [`KakaoAccountCreationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/KakaoAccountCreationTest.java)(이메일 미동의 계정 생성, 1건), [`NicknamesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/identity/NicknamesTest.java)(닉네임 정규화, 1건) | `OAuthFlow`, `AuthClient` | `decision-4·8` 불변식 검증 |
| [`.../test/.../auth/jwt/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/jwt) · [`JwtTokenServiceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/jwt/JwtTokenServiceTest.java) | JWT 서비스 단위 테스트(5건) | 발급/디코드 라운드트립, 타 `iss`/짧은 시크릿/비-JWT 거부, `expiredOnly` 검증 | 테스트 시크릿·`Clock` | JWT 보안 계약 확인 |
| [`.../test/.../auth/local/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/local) · [`LocalAccountServiceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/local/LocalAccountServiceTest.java) | LOCAL 인증 단위 테스트(2건) | 미존재 이메일에도 더미 BCrypt 호출(타이밍 균등화) 및 정규화 subject 조회 확인 | Mock 리포지토리·인코더 | 타이밍 공격 방어 단언 |
| [`.../test/.../auth/oauth/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth) (15개 파일) | OAuth2/OIDC 5종 매퍼·흐름·실패·타임아웃 테스트 | [`CognitoLoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/CognitoLoginTest.java)(10건), [`CognitoUserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/CognitoUserInfoMapperTest.java)(10건), [`KakaoUserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/KakaoUserInfoMapperTest.java)(7건), [`LinkIntentTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/LinkIntentTest.java)(2건), [`NaverKakaoLoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/NaverKakaoLoginTest.java)(12건), [`NaverUserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/NaverUserInfoMapperTest.java)(5건), [`OAuth2CallbackFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2CallbackFailureTest.java)(8건 — 모든 실패 302 보장), [`OAuth2ClientRegistrationsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2ClientRegistrationsTest.java)(4건), [`OAuth2FailureLogTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2FailureLogTest.java)(3건 — 민감정보 비로깅), [`OAuth2HttpClientsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2HttpClientsTest.java)(6건), [`OAuth2LoginSuccessHandlerFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2LoginSuccessHandlerFailureTest.java)(1건), [`OAuth2LoginTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2LoginTest.java)(13건 — Google/GitHub), [`OAuth2ProviderFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2ProviderFailureTest.java)(3건), [`OAuth2ProviderTimeoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2ProviderTimeoutTest.java)(3건), [`OAuth2UserInfoMapperTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/oauth/OAuth2UserInfoMapperTest.java)(4건) | WireMock `OAuthProviderStub`, `OAuthFlow`, `FailingInsert` | 5종 OAuth 로그인·연결·302 실패·타임아웃 검증 |
| [`.../test/.../auth/phone/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone) (10개 파일) | 휴대폰 OTP 수명·한도·step-up·복구 테스트 | [`OtpChallengeLifecycleTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/OtpChallengeLifecycleTest.java)(4건 — 3분 만료·1회 소모), [`OtpPropertiesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/OtpPropertiesTest.java)(1건), [`PhoneOtpRateLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneOtpRateLimitTest.java)(7건 — 60초/24시간/IP), [`PhoneOtpSendTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneOtpSendTest.java)(5건 — 해시만 저장), [`PhoneSendRegionTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneSendRegionTest.java)(3건 — KR/휴대폰만), [`PhoneStepUpTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneStepUpTest.java)(12건 — 재활용 번호 제한·해제), [`PhoneVerifyAttemptsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifyAttemptsTest.java)(4건 — 5회 폐기·동시성), [`PhoneVerifyRecoveryTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifyRecoveryTest.java)(3건 — 실패 시 챌린지 복원), [`PhoneVerifySessionOrderTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifySessionOrderTest.java)(2건 — 세션 롤백 순서), [`PhoneVerifyTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/auth/phone/PhoneVerifyTest.java)(13건 — 가입/로그인/JWT/연결) | `PhoneClient`, `InMemorySmsSender`, `MutableClock`, `FailingInsert` | OTP 보안·복구·레이트리밋 전수 검증 |
| [`.../test/.../comment/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/comment) · [`CommentApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/comment/CommentApiTest.java) | 댓글 API 통합 테스트(15건) | 목록·작성·삭제(작성자/ADMIN), 삭제/숨김 글 작성 거부, 삭제 댓글 자리표시 검증 | `Api`, `AuthClient` | 댓글 CRUD·가시성 계약 확인 |
| [`.../test/.../common/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common) (18개 파일) | 횡단 오류 계약·DB 장애·시계·입력·Job 테스트 | [`CaseInsensitiveEnumConverterTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/CaseInsensitiveEnumConverterTest.java)(2건), [`ClockBeanTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ClockBeanTest.java)(4건), [`ClockConfigurationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ClockConfigurationTest.java)(3건 — 마이크로초 절삭), [`ClockUsageTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ClockUsageTest.java)(1건 — 정적 검사: `ClockConfiguration` 외 시스템 시계 직접 호출 금지), [`DbErrorsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/DbErrorsTest.java)(3건), [`DbFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/DbFailureTest.java)(4건 — 전용 PG 컨테이너 pause/lock/statement/transaction timeout), [`DbTimeoutDefaultsTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/DbTimeoutDefaultsTest.java)(4건), [`ErrorContractTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ErrorContractTest.java)(15건 — 404/405/415/406/500/`/error`), [`InputIntegrityTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/InputIntegrityTest.java)(12건 — NUL/제어문자 차단), [`MigrationJobTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/MigrationJobTest.java)(4건 — `migrate`/`await`/`k8s` 프로필), [`PagingLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/PagingLimitTest.java)(3건 — OFFSET 10,000 상한), [`ParameterErrorTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ParameterErrorTest.java)(6건), [`PgTrgmFailureAnalyzerTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/PgTrgmFailureAnalyzerTest.java)(4건), [`RequestBodyLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/RequestBodyLimitTest.java)(5건 — 64KB/chunked/form), [`RequestBodyStrictnessTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/RequestBodyStrictnessTest.java)(6건 — 알 수 없는 필드 거부), [`SchedulerLockTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/SchedulerLockTest.java)(3건 — 모든 `@Scheduled` ShedLock 검증), [`SqlErrorLogPrivacyTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/SqlErrorLogPrivacyTest.java)(1건 — SQL Detail 비로깅), [`ValidationMessageTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/common/ValidationMessageTest.java)(2건 — 모든 Bean Validation 제약 한국어 문구 강제) | `ErrorContractTestController`, 소스 리플렉션, 전용 PG 컨테이너 | 오류 계약·DB 복원력·개인정보·한국어 문구 불변식 검증 |
| [`.../test/.../post/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post) (13개 파일) | 게시글·좋아요·조회수·검색·동시성 테스트 | [`BoardSchemaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/BoardSchemaTest.java)(5건), [`CategoryTagApiTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/CategoryTagApiTest.java)(3건), [`PostConcurrentModificationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostConcurrentModificationTest.java)(4건 — 낙관적 잠금 409), [`PostLikeTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostLikeTest.java)(9건 — 멱등·동시 좋아요), [`PostLikeVisibilityLockTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostLikeVisibilityLockTest.java)(3건 — `FOR NO KEY UPDATE`), [`PostPopularSortTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostPopularSortTest.java)(3건), [`PostReadTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostReadTest.java)(10건), [`PostSearchSchemaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostSearchSchemaTest.java)(6건 — `search_tsv`+`pg_trgm`), [`PostSearchTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostSearchTest.java)(8건 — 영어 FTS+한국어 부분일치+이스케이프), [`PostViewFailureTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostViewFailureTest.java)(1건 — 조회수 실패 시 상세 200 유지), [`PostViewTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostViewTest.java)(8건 — 30분 중복 제거·`VID` 쿠키), [`PostWriteTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/PostWriteTest.java)(17건 — CRUD·권한·태그), [`WriteRateLimitTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/post/WriteRateLimitTest.java)(5건 — 글/댓글 쓰기 한도) | `BoardFixtures`, `RowLock`, `Parallel`, `FailingInsert` | 게시판 도메인·동시성·검색 전수 검증 |
| [`.../test/.../retention/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention) (3개 파일) | 보존 정리·태그 경쟁 테스트 | [`RetentionCleanupTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention/RetentionCleanupTest.java)(13건 — 5개 테이블 정리·활성 family 보존·표별 오류 격리), [`RetentionPropertiesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention/RetentionPropertiesTest.java)(1건), [`TagCleanupRaceTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/retention/TagCleanupRaceTest.java)(2건 — 미사용 태그 삭제 vs 동시 글 저장 경쟁) | `MutableClock`, `RowLock`, `FailingDelete` | 데이터 보존·경쟁 안전성 검증 |
| [`.../test/.../security/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security) (11개 파일) | 보안 체인·매트릭스·운영 안전성 테스트 | [`AuthorizationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/AuthorizationTest.java)(9건), [`BoardSecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/BoardSecurityMatrixTest.java)(게시판 매트릭스), [`ClientIpResolverTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/ClientIpResolverTest.java)(6건), [`CorruptSessionTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/CorruptSessionTest.java)(3건 — 깨진 세션 401/익명), [`CsrfTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/CsrfTest.java)(7건), [`InteractionSecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/InteractionSecurityMatrixTest.java)(댓글·좋아요 매트릭스), [`ProductionSafetyCheckTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/ProductionSafetyCheckTest.java)(16건 — 운영 fail-fast 전 항목), [`RoleFreshnessTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/RoleFreshnessTest.java)(4건 — DB 최신 역할 반영), [`SecurityChainTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/SecurityChainTest.java)(10건), [`SecurityMatrixTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/SecurityMatrixTest.java)(익명/세션/Bearer × 5행위 매트릭스), [`SessionLoginRecheckFilterTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/security/SessionLoginRecheckFilterTest.java)(4건) | `ProtectedResourceTestController`, `AuthFixtures` | 단일 체인·CSRF·소유권·운영 fail-fast 전수 검증 |
| [`.../test/.../sms/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms) (3개 파일) | SMS 발송·번호 정규화·타임아웃 테스트 | [`PhoneNumbersTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms/PhoneNumbersTest.java)(5건 — E.164·국제·지역 허용·마스킹), [`SmsClientTimeoutTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms/SmsClientTimeoutTest.java)(4건), [`SmsSenderTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/sms/SmsSenderTest.java)(11건 — `console`/`memory`/`aws` 선택) | `ApplicationContextRunner`, 로컬 지연 서버 | SMS 전략·타임아웃 검증 |
| [`.../test/.../support/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support) (18개 파일) | 통합 테스트 공용 하네스·픽스처·장애 주입 | [`Api.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/Api.java)(비-리다이렉트 실포트 HTTP 클라이언트), [`AuthClient.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/AuthClient.java)(인증 HTTP 헬퍼), [`AuthFixtures.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/AuthFixtures.java)(계정/세션 직접 생성), [`BoardFixtures.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/BoardFixtures.java)(글/카테고리 SQL 픽스처), [`ErrorContractTestController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/ErrorContractTestController.java)(`/test/**` 오류 테스트 전용 컨트롤러), [`FailingDelete.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/FailingDelete.java) · [`FailingInsert.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/FailingInsert.java)(특정 행 DELETE/INSERT만 실패시키는 PostgreSQL 임시 트리거), [`IntegrationTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/IntegrationTest.java)(공유 컨텍스트 메타 애너테이션), [`IntegrationTestSupportTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/IntegrationTestSupportTest.java)(베이스 검증), [`MutableClock.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/MutableClock.java)(오프셋 조절 가능 테스트 시계), [`OAuthFlow.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/OAuthFlow.java)(브라우저 OAuth 쿠키 흐름 드라이버), [`OAuthProviderStub.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/OAuthProviderStub.java)(542줄 WireMock 5종 IdP 스텁), [`Parallel.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/Parallel.java)(`CountDownLatch` 동시성 드라이버), [`PhoneClient.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/PhoneClient.java)(OTP HTTP 헬퍼), [`ProtectedResourceTestController.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/ProtectedResourceTestController.java)(소유권 매트릭스 전용 컨트롤러), [`RowLock.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/RowLock.java)(`pg_stat_activity` 기반 결정적 행 잠금 경쟁 조율기), [`TestFixturesConfiguration.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/TestFixturesConfiguration.java)(픽스처 빈 등록), [`UploadClient.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/support/UploadClient.java)(presign→MinIO PUT→confirm 드라이버) | 각 통합 테스트 클래스 | sleep 없는 결정적 HTTP·OAuth·동시성·DB 장애 테스트 환경 |
| [`.../test/.../tag/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/tag) · [`TagNamesTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/tag/TagNamesTest.java) | 태그 정규화 단위 테스트 | NFC·trim·공백 축약·소문자·30자 제한·빈 값 거부 검증 | 원시 태그 문자열 | 정규화 결과 및 400 예외 단언 |
| [`.../test/.../user/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/user) · [`AccountSchemaTest.java`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backend/src/test/java/com/example/board/user/AccountSchemaTest.java) | 통합 계정 스키마·JPA 테스트(5건) | `users`/`user_identities` 테이블·기본값·`(provider, subject)` 유니크 제약 검증 | Flyway DB + JPA 리포지토리 | 계정 스키마 정합성 확인 |


#### 1.3.8 프론트엔드 — Next.js 16 · React 19 · TypeScript · Vitest · Playwright (`frontend/`, 134개 파일 전수)

##### A. 루트 설정 · E2E 스택 (`frontend/` 루트 12개 + `e2e/` 3개 = 15개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend) | Next.js 16 + React 19 프론트엔드 워크스페이스 | `output: 'export'` 정적 사이트 빌드 및 로컬 개발(`/api` 프록시)·Vitest·Playwright 테스트 수행 | `src/**`, `e2e/**`, 설정 파일 | 정적 산출물(`out/`), 테스트·커버리지 리포트 |
| [`frontend/.gitignore`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/.gitignore) | 프론트 Git 무시 규칙 | `node_modules/`, `.next/`, `out/`, `coverage/`, `next-env.d.ts`, `tsconfig.tsbuildinfo`, `.scannerwork/`, `e2e/artifacts/` 제외 | Git 워킹 트리 | 추적 제외 경로 집합 |
| [`frontend/AGENTS.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/AGENTS.md) | Next.js 16 자동 생성 에이전트 규약 | `next dev`가 생성·유지하는 Next.js 16 변경 API 주의 지침 (`node_modules/next/dist/docs/` 참조 유도) | AI 코딩 에이전트 열람 | Next.js 16 버전별 호환 가이드 |
| [`frontend/components.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/components.json) | shadcn/ui 컴포넌트 레지스트리 설정 | `base-nova` 스타일, `rsc: true`, `tsx: true`, `src/app/globals.css` 및 `@/components`/`@/lib/utils` 경로 별칭 선언 | `shadcn` CLI | UI 컴포넌트 생성 경로·스타일 규칙 |
| [`frontend/eslint.config.mjs`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/eslint.config.mjs) | ESLint Flat Config | `eslint-config-next/core-web-vitals` + `eslint-config-next/typescript` 조합 및 빌드 산출물 전역 무시 | `npm run lint` | 정적 린트 위반 보고 |
| [`frontend/next.config.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/next.config.ts) | Next.js 빌드/개발 분기 설정 | `next build` 시 `output: 'export'` + `trailingSlash: true`(S3·CloudFront 서빙), `next dev` 시 `/api/*`를 로컬 백엔드로 `rewrites()` 프록시 | `NODE_ENV`, `BACKEND_URL` | Next.js 컴파일·라우팅·프록시 동작 |
| [`frontend/package.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/package.json) · [`package-lock.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/package-lock.json) | npm 패키지 매니페스트 · 잠금 파일 | 7개 스크립트(`dev`, `build`, `start`, `lint`, `test`, `test:watch`, `test:coverage`)와 Next 16.4.3·React 19·TanStack Query v5·Base UI·Vitest·MSW·Playwright 의존성 고정 | `npm ci` / `npm run <script>` | 결정적 `node_modules/` 및 실행 스크립트 |
| [`frontend/playwright.config.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/playwright.config.ts) | Playwright E2E 설정 | `scripts/e2e.sh`가 기동한 로컬 스택을 대상으로 단일 Chromium 프로젝트 직렬 실행·실패 시 아티팩트 저장 | `e2e/*.spec.ts`, `E2E_BASE_URL` | E2E 리포트 및 `e2e/artifacts/` |
| [`frontend/sonar-project.properties`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/sonar-project.properties) | SonarQube 프론트 분석 설정 | 프로젝트 키 `board-frontend`, `sonar.sources=src`, 테스트 패턴 `src/**/*.test.ts(x)` 및 `lcov` 경로 지정(토큰·URL은 환경변수 주입) | `make sonar-scan` (`deploy/sonar/scanner`) | SonarQube 품질 게이트 결과 |
| [`frontend/tsconfig.json`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/tsconfig.json) | TypeScript 컴파일러 설정 | `strict: true`, `noEmit: true`, `target: ES2017`, `@/*` → `./src/*` 경로 별칭 정의 | `tsc`, Next.js, Vitest | 타입 검사 결과 |
| [`frontend/vitest.config.mts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/vitest.config.mts) · [`vitest.setup.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/vitest.setup.ts) | Vitest 실행 설정 및 공통 셋업 | React 플러그인·`@` 별칭·jsdom·coverage 설정 + 테스트 전후 MSW 서버 생명주기·쿠키/`sessionStorage` 정리·Testing Library 대기 시간 구성 | `npm test`, `npm run test:coverage` | 단위/컴포넌트 테스트 결과 및 `coverage/lcov.info` |
| [`frontend/e2e/docker-compose.e2e.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/docker-compose.e2e.yml) | E2E 전용 Compose 오버라이드 | 개발용 PostgreSQL·MinIO와 컨테이너명·볼륨·포트가 충돌하지 않도록 E2E 전용 스택 격리 정의 | `scripts/e2e.sh` | 격리된 E2E용 DB·스토리지 컨테이너 |
| [`frontend/e2e/helpers.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/helpers.ts) | Playwright E2E 공용 헬퍼 | API 가입·로그인·쿠키 세션 유지 호출, 콘솔 SMS 로그에서 OTP 코드 파싱, 최소 유효 PNG 바이트 생성 제공 | Playwright `APIRequestContext`, 백엔드 로그 | E2E 테스트 픽스처·OTP 코드·테스트 이미지 |
| [`frontend/e2e/smoke.spec.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/e2e/smoke.spec.ts) | 풀스택 통합 E2E 스모크 시나리오 | 실제 로컬 스택에서 가입·글쓰기(이미지 첨부)·검색·좋아요·댓글·타인 글 수정 403·관리자 정지 후 401/403·OTP 오답/성공·삭제 확인을 종단 검증 | 실행 중인 프론트+백엔드+PG+MinIO 스택 | Playwright PASS/FAIL 결과 |

##### B. App Router 화면 및 페이지 테스트 (`frontend/src/app/`, 46개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/src/app/layout.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/layout.tsx) · [`globals.css`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/globals.css) · [`favicon.ico`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/favicon.ico) | 루트 레이아웃 · 전역 스타일 · 파비콘 | `Providers` 아래 `SiteHeader`, `OfflineBanner`, `StepUpBanner`, `SessionExpiredBanner`를 모든 페이지 공통으로 배치하고 Tailwind v4·shadcn 테마 토큰 적용 | 하위 라우트 `children` | 공통 셸이 감싼 HTML 문서 |
| [`frontend/src/app/error.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/error.tsx) · [`global-error.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/global-error.tsx) · [`not-found.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/not-found.tsx) | 오류 경계(Route/Global) 및 404 정적 페이지 | 렌더 예외 시 원문 오류를 숨기고 한국어 안내+다시 시도(`reset`)를 제공(`global-error`는 자체 `html/body`); `not-found.tsx`는 `out/404.html`로 빌드되어 CloudFront Function이 미존재 경로에 응답 | 런타임 `Error` 또는 미존재 URL | 한국어 오류/404 화면 |
| [`frontend/src/app/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/page.tsx) · [`post-list-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/post-list-view.tsx) | 홈(`/`) 게시판 목록 라우트·본체 | 카테고리 탭·인기 태그·검색어(`q`)·정렬(`sort`)·페이지(`page`)·ADMIN 숨김 토글을 URL 쿼리와 양방향 동기화하고 범위 밖 `page`를 클램프 | URL 검색 파라미터, `GET /api/posts`·`/categories`·`/tags` | 필터링·페이징된 게시글 목록 UI |
| [`frontend/src/app/login/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/login/page.tsx) · [`login-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/login/login-view.tsx) | 로그인(`/login/`) 라우트·본체 | 이메일·비밀번호 탭, 휴대폰 OTP 탭, 소셜 5종 버튼과 `?error=` 한국어 안내 제공; 로그인 성공 시 `safeNext`로 검증된 `next` 경로로 이동 | `?next=`, `?error=`, 사용자 인증 입력 | 세션 수립 후 안전 리다이렉트 |
| [`frontend/src/app/signup/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/page.tsx) · [`signup-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/signup-view.tsx) | LOCAL 가입(`/signup/`) 라우트·본체 | 클라이언트 검증(`validateSignup`) 후 가입→자동 로그인→`replace` 이동 수행; 이중 제출 차단 및 자동 로그인 실패 시 `safeNext` 로그인 링크 표시 | 이메일·비밀번호·닉네임, `?next=` | 가입 완료·자동 로그인 또는 로그인 안내 |
| [`frontend/src/app/auth/callback/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/auth/callback/page.tsx) · [`callback-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/auth/callback/callback-view.tsx) | OAuth2/OIDC 콜백(`/auth/callback/`) 착지 화면 | `?status=ok`면 `me` 재조회 후 저장된 `next`로 복귀, `?error=` 또는 확인 실패 시 저장된 `next` 삭제 후 돌아가기 링크에 `safeNext` 실어 안내 | `?status=`, `?error=`, `sessionStorage` 저장 `next` | 로그인 완료 이동 또는 오류 안내 |
| [`frontend/src/app/account/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/account/page.tsx) · [`account-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/account/account-view.tsx) | 내 계정(`/account/`) 라우트·본체 | `RequireAuth` 아래 연결된 로그인 수단 조회·해제(마지막 수단 409 처리), 소셜/휴대폰 추가 연결, `?linked`/`?error` 알림 후 URL 정리, 제한 세션 step-up 해제 수행 | `GET/DELETE /api/me/identities`, `?linked`, `?error` | 계정·로그인 수단 관리 및 step-up 해제 UI |
| [`frontend/src/app/admin/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/page.tsx) · [`admin-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin-view.tsx) | 관리자(`/admin/`) 라우트·본체 | `RequireAdmin` 아래 사용자·글·카테고리·감사 로그 4개 탭을 URL `?tab=`과 동기화하고 활성 탭만 지연 마운트 | `?tab=`, ADMIN 세션 | 선택된 관리 탭 UI |
| [`frontend/src/app/posts/new/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/new/page.tsx) | 글쓰기(`/posts/new/`) 라우트 | `RequireAuth` + `Suspense`로 신규 작성 모드의 `PostEditor` 래핑 | 로그인 세션 | 새 글 작성 편집기 |
| [`frontend/src/app/posts/edit/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/edit/page.tsx) · [`post-edit-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/edit/post-edit-view.tsx) | 글 수정(`/posts/edit/?id=`) 라우트·본체 | `GET /api/posts/{id}` 조회 후 `editable === true`일 때만 `PostEditor`를 열고, 세션 만료 뒤에도 열린 편집기와 입력을 유지 | `?id=`, `GET /api/posts/{id}` | 기존 글 수정 편집기 또는 권한 없음/404 안내 |
| [`frontend/src/app/posts/view/page.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/page.tsx) · [`post-detail-view.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/post-detail-view.tsx) | 글 상세(`/posts/view/?id=`) 라우트·본체 | 본문·첨부 이미지·태그·좋아요(낙관적 반영/롤백)·수정/삭제 버튼(`PostActions`)·댓글(`CommentSection`) 표시, 404 안내 및 재조회 실패 배너 제공 | `?id=`, `GET /api/posts/{id}` | 게시글 상세 및 상호작용 UI |
| `frontend/src/app/` 페이지·시나리오 테스트 (22개 파일) | 라우트·상태 전이·엣지 케이스 Vitest 스위트 | [`page.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/page.test.tsx)(홈 스모크), [`post-list.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/post-list.test.tsx) · [`post-list-edges.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/post-list-edges.test.tsx)(목록·클램프·OFFSET 상한), [`error-pages.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/error-pages.test.tsx)(오류 경계/404), [`refetch-error.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/refetch-error.test.tsx)(재조회 실패 배너), [`login/login.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/login/login.test.tsx), [`signup/signup.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/signup.test.tsx) · [`signup-session.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/signup/signup-session.test.tsx), [`auth/callback/callback.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/auth/callback/callback.test.tsx), [`account/account.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/account/account.test.tsx), [`admin/admin.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin.test.tsx) · [`admin-guard.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin-guard.test.tsx) · [`admin-edges.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/admin/admin-edges.test.tsx), [`posts/post-editor.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/post-editor.test.tsx) · [`post-prg.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/post-prg.test.tsx) · [`editor-errors.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/editor-errors.test.tsx) · [`editor-uploads.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/editor-uploads.test.tsx) · [`leave-guard.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/leave-guard.test.tsx) · [`mutation-timeout.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/mutation-timeout.test.tsx) · [`session-draft.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/session-draft.test.tsx), [`posts/view/post-detail.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/post-detail.test.tsx) · [`post-permissions.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/post-permissions.test.tsx) · [`like-rollback.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/app/posts/view/like-rollback.test.tsx) | MSW 핸들러, jsdom, Testing Library | 전 화면 기능·오류·세션·타임아웃 회귀 검증 |

##### C. 도메인 · 공용 · UI 컴포넌트 (`frontend/src/components/`, 41개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/src/components/providers.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/providers.tsx) | 전역 클라이언트 Provider | 마운트 시 `createQueryClient()`를 `useState`로 1회 생성해 `QueryClientProvider` 공급 | `children` | React Query 전역 컨텍스트 |
| [`frontend/src/components/site-header.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/site-header.tsx) | 상단 네비게이션 헤더 | 로그인 여부에 따라 로그인/가입 또는 닉네임·내 계정·관리자 링크·로그아웃 버튼 렌더링; `me` 5xx 오류 시 로그아웃으로 오인하지 않고 다시 시도 표시 | `useMe()`, 로그아웃 뮤테이션 | 전역 헤더 UI |
| [`frontend/src/components/guards.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/guards.tsx) | 접근 가드(`RequireAuth`, `RequireAdmin`) | 익명 접근 시 `next` 실어 로그인 유도, USER의 `/admin`은 403 안내; 로그인 상태였다가 세션 만료 시 열린 화면·입력을 유지하고 하단 재로그인 안내, 계정 전환 시 재마운트 | `useMe()`, 현재 경로, `children` | 인가된 화면 또는 로그인/403/재시도 UI |
| [`frontend/src/components/offline-banner.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/offline-banner.tsx) · [`session-expired-banner.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/session-expired-banner.tsx) · [`step-up-banner.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/step-up-banner.tsx) · [`step-up-notice.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/step-up-notice.tsx) | 전역 상태 배너 3종 + step-up 단일 안내 | 오프라인 감지(`onlineManager`), 로그인 후 401 만료 시 복귀 링크 제공, `me.stepUpRequired` 시 배너·403·작성 차단 모두 단일 `StepUpNotice` 컴포넌트로 통일 | 온라인 상태, 세션 만료 플래그, `me.stepUpRequired` | 상단/인라인 상태 안내 배너 |
| `frontend/src/components/auth/` (4개): [`form-error.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/form-error.tsx), [`login-form.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/login-form.tsx), [`phone-otp-form.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/phone-otp-form.tsx), [`social-buttons.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth/social-buttons.tsx) | 인증 폼 컴포넌트 4종 | `role=alert` 오류 표시(`form-error`), LOCAL 이메일/비번 로그인(`login-form`), 휴대폰 OTP 발송·검증·유효시간/429 카운트다운·5회 오답 잠금(`phone-otp-form`), fetch 대신 페이지 이동 링크로 5종 OAuth 시작(`social-buttons`) | 사용자 입력, API 응답, `mode`(login/link) | 인증 요청 실행 및 `onLoggedIn`/리다이렉트 |
| `frontend/src/components/board/` (5개 + 테스트 1개): [`api-error-alert.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/api-error-alert.tsx), [`comment-section.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/comment-section.tsx), [`post-actions.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/post-actions.tsx), [`post-editor.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/post-editor.tsx), [`post-flags.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/post-flags.tsx), [`comment-session.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/board/comment-session.test.tsx) | 게시판 핵심 위젯 및 792줄 통합 편집기 | 오류 알림·재조회 배너(`api-error-alert`), 댓글 목록·작성·삭제·초안 보존(`comment-section`), `editable` 기반 수정/삭제(`post-actions`), 카테고리·태그·이미지 XHR 업로드·초안 자동 저장·PRG·이중 제출 차단·이탈 경고(`post-editor`), ADMIN용 삭제/숨김 배지(`post-flags`) | 게시글/댓글 데이터, 파일 선택, 사용자 편집 입력 | CRUD API 호출, S3 업로드, 초안 저장 |
| `frontend/src/components/admin/` (6개): [`actions-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/actions-tab.tsx), [`categories-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/categories-tab.tsx), [`confirm-dialog.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/confirm-dialog.tsx), [`pager.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/pager.tsx), [`posts-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/posts-tab.tsx), [`users-tab.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/admin/users-tab.tsx) | 관리자 콘솔 4탭 + 확인 창 + 페이저 | 감사 로그 조회(`actions-tab`), 카테고리 생성·최소 PATCH·삭제(`categories-tab`), 사유 입력 접근성 `alertdialog`(`confirm-dialog`), OFFSET 상한 클램프 페이저(`pager`), 글 숨김/복구(`posts-tab`), 사용자 검색·정지/해제·세션 종료 실패 경고 재시도(`users-tab`) | `/api/admin/**` 응답, 관리자 액션 | 관리 상태 변경 및 관련 쿼리 무효화 |
| `frontend/src/components/ui/` (10개): [`alert-dialog.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/alert-dialog.tsx), [`alert.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/alert.tsx), [`badge.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/badge.tsx), [`button.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/button.tsx), [`card.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/card.tsx), [`input.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/input.tsx), [`label.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/label.tsx), [`separator.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/separator.tsx), [`tabs.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/tabs.tsx), [`textarea.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/ui/textarea.tsx) | Base UI + CVA 기반 shadcn 디자인 프리미티브 | `@base-ui/react` 프리미티브와 Tailwind `cn`·`cva` 변형 props를 조합해 접근성 있는 UI 원자 컴포넌트 제공 | `variant`, `size`, DOM/ARIA props | 스타일·접근성이 통일된 React 요소 |
| `frontend/src/components/` 횡단 컴포넌트 테스트 (8개): [`a11y-roles.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/a11y-roles.test.tsx), [`account-switch.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/account-switch.test.tsx), [`auth-shell.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/auth-shell.test.tsx), [`logout.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/logout.test.tsx), [`me-error.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/me-error.test.tsx), [`offline.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/offline.test.tsx), [`session-expiry.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/session-expiry.test.tsx), [`step-up.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/components/step-up.test.tsx) | 인증 셸·세션·오프라인·접근성 테스트 | `role=alert`/`status`/`aria-describedby`, 같은 탭 계정 전환 시 캐시·초안 리셋, 로그아웃 500 시 상태 보존, `me` 5xx 오류, 오프라인 뮤테이션 즉시 실패, 401 세션 만료 감지, step-up 사전 차단 검증 | MSW 서버, 가짜 타이머 | 횡단 UX 불변식 회귀 검증 |

##### D. 커스텀 훅 · 라이브러리 · 테스트 대역 (`src/hooks/` 5개 + `src/lib/` 22개 + `src/next-config.test.ts` 1개 + `src/test/` 4개 = 32개 파일)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`frontend/src/hooks/use-countdown.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-countdown.ts) | 초 단위 카운트다운 훅 | 마감 시각 기준 남은 초 계산 및 `m:ss` 포맷 문자열 생성 (OTP 유효시간·429 대기 표시) | 목표 타임스탬프(ms) | `{ remainingSeconds, formatted }` |
| [`frontend/src/hooks/use-current-path.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-current-path.ts) | 현재 경로+쿼리 조합 훅 | 로그인 복귀 `?next=` 생성을 위해 `pathname + search` 문자열 반환 | Next.js `usePathname`·`useSearchParams` | 상대 경로 문자열 |
| [`frontend/src/hooks/use-draft-autosave.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-draft-autosave.ts) · [`use-draft-autosave.test.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-draft-autosave.test.tsx) | 초안 자동 저장 훅 + 테스트 | 입력 변경 시 디바운스로 `sessionStorage` 저장, 언마운트·`pagehide` 즉시 flush, 비면 삭제, 로그아웃/계정 전환 시 저장 차단 | 초안 키, 사용자 ID, 편집 상태 | `sessionStorage` 초안 동기화 및 `discard()` |
| [`frontend/src/hooks/use-leave-guard.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/hooks/use-leave-guard.ts) | 페이지 이탈 경고 훅 | 편집·업로드·저장 중 `beforeunload` 이벤트와 앱 내 `<a>` 클릭을 가로채 확인 다이얼로그로 보호 | `active` boolean | 이탈 방지 이벤트 리스너 |
| [`frontend/src/lib/api.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/api.ts) · [`api.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/api.test.ts) | 핵심 백엔드 `fetch` 래퍼 + 테스트 | `credentials: 'include'`, `XSRF-TOKEN` 쿠키→`X-XSRF-TOKEN` 헤더 주입 및 403 CSRF 재시도, 35초 쓰기 타임아웃, 비-JSON 2xx 및 HTTP 오류를 구조화된 `ApiError`로 변환 | 경로, method/body/options | 파싱된 JSON 응답 또는 `ApiError` 예외 |
| [`frontend/src/lib/auth.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/auth.ts) · [`auth.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/auth.test.ts) | 인증 상태 훅 및 `safeNext` 방어 + 테스트 | `useMe`, 로그인/로그아웃 캐시 리셋, 만료 뒤 마지막 사용자 기억, 동일 오리진 경로만 허용(역슬래시·제어문자·인코딩 우회 차단)하는 `safeNext()` 제공 | `/api/auth/me`, `?next=` 문자열 | 인증 상태·안전 리다이렉트 경로 |
| [`frontend/src/lib/query.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/query.ts) | React Query 키 팩토리 및 `QueryClient` | 전체 쿼리 키 네임스페이스 정의, 401 세션 만료 전역 감지, 재시도 정책 및 오프라인 뮤테이션 즉시 실패 정책 구성 | `ApiError`, 온라인 상태 | 구성된 `QueryClient` 인스턴스 |
| [`frontend/src/lib/board.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board.ts) · [`admin.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/admin.ts) · [`identities.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/identities.ts) · [`providers.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/providers.ts) | 도메인 API 타입·React Query 훅 4종 | 게시글·좋아요(낙관적 업데이트/롤백)·댓글 훅(`board.ts`), 관리자 사용자·글·카테고리(최소 PATCH)·감사 로그 훅(`admin.ts`), 로그인 수단 목록/해제 훅(`identities.ts`), OAuth 제공자 5종 메타·URL 빌더(`providers.ts`) | API 요청 파라미터 | 타입 안전 React Query/Mutation 훅 |
| [`frontend/src/lib/board-query.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board-query.ts) · [`board-query.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board-query.test.ts) | URL ↔ 필터 ↔ API 쿼리 변환기 + 테스트 | 정렬/페이지 기본값 보정, 검색어 2~100 코드포인트·NBSP 정규화, OFFSET 10,000 상한 페이지 클램프 왕복 변환 | `URLSearchParams` 또는 필터 객체 | 정규화된 쿼리 객체·URL 쿼리 문자열 |
| [`frontend/src/lib/board-validation.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/board-validation.ts) · [`validation.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/validation.ts) · [`tags.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/tags.ts) · [`tags.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/tags.test.ts) | 백엔드 미러 입력 검증·태그 정규화 | 백엔드 Bean Validation·`PasswordPolicy`(72바이트)·`TagNames.normalize`(NFC·소문자·30자·최대 5개·중복 병합) 규칙을 클라이언트에서 사전 검증 | 폼 입력 문자열·태그 배열 | 필드별 한국어 오류 또는 정규화 태그 목록 |
| [`frontend/src/lib/drafts.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/drafts.ts) · [`drafts.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/drafts.test.ts) | 사용자별 `sessionStorage` 초안 저장소 + 테스트 | 화면·글별 키 관리, 소유자 ID 대조 복원, 개수/용량 상한·QuotaExceeded 방어, 사용자 전환/로그아웃 일괄 삭제 | 사용자 ID, 키, 초안 JSON | 보존/복원된 초안 데이터 |
| [`frontend/src/lib/errors.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/errors.ts) · [`errors.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/errors.test.ts) | 오류 코드 → 한국어 문장 매핑 + 테스트 | 문서화된 모든 백엔드·OAuth 오류 코드와 HTTP 상태 범위를 원문/내부 코드 비노출 한국어 안내로 변환 | `ApiError`, `?error=` 코드 | 화면 표시용 한국어 오류 문장 |
| [`frontend/src/lib/uploads.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/uploads.ts) · [`uploads.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/uploads.test.ts) | 3단계 이미지 업로드 클라이언트 + 테스트 | MIME/크기 선검증 → `presign` → `XMLHttpRequest` 직접 S3/MinIO PUT(진행률·30초 정체·5분 상한·취소·412) → `confirm`(일시 오류 시 confirm만 재시도) | `File`, `AbortSignal`, 진행 콜백 | 확정된 `attachmentId`·메타데이터 |
| [`frontend/src/lib/utils.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/lib/utils.ts) | Tailwind 클래스 병합 유틸 | `clsx` + `tailwind-merge` 기반 `cn()` 함수 재수출 | 클래스명 인자 목록 | 충돌 제거된 className 문자열 |
| [`frontend/src/next-config.test.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/next-config.test.ts) | `next.config.ts` 단위 테스트 | dev 환경 `/api` 프록시 `rewrites`와 prod 빌드 `output: 'export'` 유지 검증 | `next.config.ts` 함수 | 설정 불변식 PASS/FAIL |
| `frontend/src/test/` (4개): [`board.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/board.ts), [`server.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/server.ts), [`utils.tsx`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/utils.tsx), [`xhr.ts`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/frontend/src/test/xhr.ts) | Vitest 공용 MSW·렌더·XHR 테스트 하네스 | 게시판 픽스처/MSW 핸들러(`board.ts`), 공용 MSW 서버·CSRF/오류 헬퍼(`server.ts`), React Query·`next/navigation` 렌더 래퍼(`utils.tsx`), 진행률/중단 제어 가능 가짜 `XMLHttpRequest`(`xhr.ts`) | 각 `*.test.ts(x)` 스위트 | 격리된 결정적 프론트 테스트 환경 |

#### 1.3.9 백로그 · 의사결정 · 아키텍처 문서 (`backlog/`, 95개 파일 전수)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/config.yml) · [`work-order.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/work-order.md) | Backlog.md 설정 및 위상정렬 작업 순서표 | 프로젝트 `board-app` 설정 및 `work_order.py`가 의존성 그래프로 산출한 미완료 태스크 실행 단계(Stage 1: `TASK-66`, `TASK-69` → Stage 2: `TASK-36`…) 기록 | `backlog/tasks/*.md` 의존관계 | 결정적 작업 순서표 (`work-order-hash` 검증) |
| [`backlog/decisions/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/decisions) (`decision-1` ~ `decision-11`, 11개 전수) | 핵심 아키텍처 결정 기록(ADR) | `decision-1`(EC2+Compose), `decision-2`(컨테이너 PG+EBS+DLM), `decision-3`(CloudFront 단일 오리진), `decision-4`(통합 계정 1:N `user_identities`), `decision-5`(Bearer 헤더 세션/JWT 분기), `decision-6`(Cognito=OIDC 공급자), `decision-7`(휴대폰 OTP 비밀번호리스 로그인), `decision-8`(로그인 후 명시적 연결·자동 병합 금지), `decision-9`(Route53/ACM 토글), `decision-10`(Next static export+쿼리 라우팅), `decision-11`(실배포 관리형 미사용·단일 스팟 k3s 노드로 전환) | 설계 선택지·제약 조건 | 승인된 아키텍처 불변식 문서 |
| [`backlog/docs/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs) (4개 전수) | 계획·감사·전환 기준 문서 | [`doc-1-architecture-plan.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-1-architecture-plan.md)(전체 초기 아키텍처 계획), [`doc-2 - 예외-상황-전수-목록.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-2%20-%20%EC%98%88%EC%99%B8-%EC%83%81%ED%99%A9-%EC%A0%84%EC%88%98-%EB%AA%A9%EB%A1%9D.md)(3개 감사 에이전트 예외 전수), [`doc-3 - 보안-현황-조사-2026-10-24.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-3%20-%20%EB%B3%B4%EC%95%88-%ED%98%84%ED%99%A9-%EC%A1%B0%EC%82%AC-2026-10-24.md)(플랫폼 전환 전 보안 감사), [`doc-4 - 플랫폼-전환-결정-기록-2026-10-24.md`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/docs/doc-4%20-%20%ED%94%8C%EB%9E%AB%ED%8F%BC-%EC%A0%84%ED%99%98-%EA%B2%B0%EC%A0%95-%EA%B8%B0%EB%A1%9D-2026-10-24.md)(단일 k3s 전환 근거) | 코드 감사·운영 제약 | 후속 태스크 분할 근거 문서 |
| [`backlog/drafts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/drafts) (1개) · [`archive/drafts/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/archive/drafts) (8개) · [`archive/tasks/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/archive/tasks) (1개) | 미승격 초안 및 보관된 초안/태스크 | 활성 초안 `draft-23`(시각 응답 정책), 보관 초안 `draft-17`~`22`(레거시 AWS 운영 6건)·`draft-24` 2건(npm audit 및 `_vm.sh UseKeychain` → `TASK-69` 흡수), 보관 태스크 `task-59`(장애 주입 연습) | 개선 아이디어·마찰 제보 | 승격 대기 또는 아카이브 이력 |
| [`backlog/tasks/`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/backlog/tasks) (`task-1`~`task-69` 중 68개 전수) | 전체 기능·플랫폼·보안·운영 태스크 카드 | **Done 39건**(`TASK-1`~`35` 앱/인증/게시판/관리자/Terraform/CI/로컬 도구 + `TASK-64` Rocky VM + `TASK-65` `infra/platform` + `TASK-67` SonarQube + `TASK-69` VM 신원검증), **In Progress 2건**(`TASK-66` Infracost, `TASK-68` `source-header` 적용), **To Do 27건**(`TASK-36`~`58`, `TASK-60`~`63`: VM k3s·Next 서버 분리·보안 하드닝·GitOps/Argo·Prometheus·카나리/섀도우·Kafka/gRPC/GraphQL/WS/MQTT·eBPF 관측·검진센터·운영 SLO) | `backlog` CLI · 애자일 훅 | 1:1 태스크 추적성 및 완료 증적 |

### 1.4 연결된 CLI · `Makefile` 및 특이사항
- **단일 실행 진입점**: 루트 [`Makefile`](file:///Users/coralstay/githubs/toy-project/react-next-spring-postgresql-terraform-aws/Makefile) 30개 타깃이 테스트·VM·k3d·SonarQube·Infracost·다이어그램·AWS 배포 전체를 조율하며, macOS에서는 컨테이너 기반 작업을 `scripts/vm.sh`를 통해 UTM Rocky 9.8 VM으로 자동 프록시합니다(상세 사용법은 [`06-cli-tools-reference.md` §B-3](./06-cli-tools-reference.md) 참조).
- **특이사항**:
  1. `infra/main`(레거시 EC2+CloudFront+S3)과 `infra/platform`(신규 `decision-11` 단일 스팟 k3s 노드)이 공존하며, 신규 플랫폼 전환(`TASK-36`~`52`)이 백로그 대기 중입니다.
  2. 현재 브랜치 `task/TASK-68`에서 전 저장소 `source-header` 프론트매터 적용이 완료 단계이며, `TASK-66`(Infracost)도 진행 중입니다.

---

## 2. `upkeep` (Private 운영 · 유지보수 허브)

### 2.1 개요
- **경로 (Read-Only)**: [`~/githubs/upkeep`](file:///Users/coralstay/githubs/upkeep)
- **Git 상태**: `task/TASK-8` (`9b1f6ac`, `2026-11-22`), **Private 전용(공개 금지)**.
- **핵심 역할**: `~/githubs` 전 저장소의 신원·Secure Enclave SSH 서명 키·보관 조직(`coralstay-archive`) 이전·`.git` 재초기화·보안 기준선·운영 런북·도구 마찰(`friction`) 백로그를 중앙 관리합니다. 외부 상태를 변경하는 스크립트는 에이전트가 아니라 **사용자가 별도 터미널에서 직접 실행**하며, 민감 정규식은 미추적 파일 `local/patterns.sh`에 격리합니다.

### 2.2 전체 디렉터리 트리 (12개 디렉터리 · 52개 말단 파일 전수)

```text
upkeep/
├── .claude-code-agile-hooks.json             # scripts/** → tests/test_* TDD 및 humanSigners=["human"] 설정
├── .gitignore                                # /local/, Python/pytest/ruff 캐시, .DS_Store 제외
├── .mailmap                                  # 전역 mailmap 호환 빈 파일(옛 항목 백업 위치 안내)
├── .source-header.json                       # scripts/**·runbooks/** 헤더 검사 규칙
├── LICENSE                                   # GNU AGPL-3.0-only 라이선스 전문
├── README.md                                 # Private 운영 저장소 목적·구성·수동 검증·friction 규칙 안내
├── backlog/
│   ├── archive/
│   │   └── drafts/
│   │       └── draft-7 - 훅이-명령의-대상-저장소가-아니라-세션-작업-폴더를-기준으로-판정한다.md
│   ├── config.yml                            # project_name: "upkeep", friction 라벨, auto_open_browser: false
│   ├── drafts/                               # 운영·도구 마찰 기록 17건 (draft-1~6, 8~18)
│   │   ├── draft-1 - ebpf-wire-to-code-tracer·handcrafted-python-정리와-재초기화Antigravity-작업-끝난-뒤.md
│   │   ├── draft-2 - 옮긴-저장소의-옛-주소가-보관본으로-자동-연결돼-gh-repo-view가-성공한다.md
│   │   ├── draft-3 - bash-3.2에서-var-바로-뒤의-한글이-변수-이름으로-읽혀-unbound-variable.md
│   │   ├── draft-4 - push-실패를-끝남으로-오판-—-스크립트는-원격-상태로-결과를-확인해야-한다.md
│   │   ├── draft-5 - rm-rf-.git-하면-.git-info-exclude로컬-전용-제외-목록가-사라진다.md
│   │   ├── draft-6 - Antigravity가-commit.gpgsign을-우회해-서명-없이-커밋한다.md
│   │   ├── draft-8 - 운영-카드테스트-없음를-Done으로-옮길-수-없다.md
│   │   ├── draft-9 - 지금-브랜치의-카드가-아니면-Done-게이트를-건너뛴다.md
│   │   ├── draft-10 - 사람-서명-판정에-쓰는-설정allowed_signers·humanSigners·allowedSignersFile이-보호되지-않는다.md
│   │   ├── draft-11 - 설치본과-저장소-훅-파일이-어긋나-있다.md
│   │   ├── draft-12 - backlog-draft-create에-ac가-없고-저장소-사이에-카드를-옮길-수-없다.md
│   │   ├── draft-13 - 테스트가-날짜와-전역-git-설정에-의존해-간헐-실패한다.md
│   │   ├── draft-14 - toy-project-_vm.sh가-VM-접속-설정을-다시-만들며-UseKeychain을-빼고-새-키를-암호-없이-만든다.md
│   │   ├── draft-15 - ~-.claude-설정-변경과-외부-작업은-유저만-할-수-있다의도된-마찰.md
│   │   ├── draft-16 - 훅-안내대로-설치본-work_order.py를-실행하면-config_guard가-막는다.md
│   │   ├── draft-17 - Secretive-에이전트의-쇼트-리드로-서명이-communication-with-agent-failed로-실패한다.md
│   │   └── draft-18 - private-저장소에-main-보호가-없고-에이전트가-사람과-같은-gh-토큰-·-SSH-키를-쓴다.md
│   ├── tasks/                                # 운영 태스크 8건 (To Do 6: TASK-1~6, Done 2: TASK-7~8)
│   │   ├── task-1 - 중앙-점검-워크플로-모든-public-저장소의-main-protect-규칙-자동-적용·복구.md
│   │   ├── task-2 - 공개-전-민감정보-정리-Drive-ID·책-데이터·로컬-VM-정보·실명·옛-이메일.md
│   │   ├── task-3 - 신원·키·계정-보안-재설계-사람-키Secure-Enclave·AI-키Claude·Antigravity·이메일-비공개.md
│   │   ├── task-4 - 기존-이력-보관과-전-저장소-재초기화-coralstay-archive-이전-로컬-mirror-새-첫-커밋.md
│   │   ├── task-5 - 보안-기준선-점검으로-확장-비밀값-스캔·push-보호·Dependabot·Actions-권한·SECURITY.md.md
│   │   ├── task-6 - 저장소별-공개-전환-재검사·기준선-확인-후-하나씩.md
│   │   ├── task-7 - ~-.claude-CLAUDE.md-를-claude-config-에-기록으로-남기고-지운다.md
│   │   └── task-8 - 미병합-브랜치-task-TASK-1운영-카드-TASK-1~6·runbooks·draft-18장-병합과-카드-상태-정리.md
│   └── work-order.md                         # work_order.py 자동 생성 실행 순서표
├── claude-config/
│   ├── CLAUDE.md-2026-11-21.md               # 삭제 직전 ~/.claude/CLAUDE.md 바이트 동일 아카이브
│   └── README.md                             # 기록 상태·3개 절 요약·재적용 안내
├── local/                                    # .gitignore 대상 (커밋 금지)
│   └── patterns.sh                           # [민감 내용 비노출] reinit*.sh용 민감 패턴 정규식 변수 정의
├── runbooks/
│   ├── README.md                             # 반복 운영 절차 목차(재초기화·보관 이전)
│   └── secretive-short-read/
│       ├── NOTES.md                          # 소켓·프레이밍·Secretive 쇼트 리드 원인 분석 노트
│       ├── README.md                         # 결함 요약·근거 커밋(54e0d00)·대조 실험 결과
│       ├── framing_demo.c                    # buggy_serve(1 read=1 msg) vs fixed_serve(재조립) C 데모
│       ├── issue-577-comment.md              # upstream maxgoedjen/secretive#577 보고용 영문 코멘트 초안
│       └── secretive_short_read_repro.py     # 경량 순수 Python 쇼트 리드 재현기
├── scripts/
│   ├── archive-transfer.sh                   # coralstay-archive 조직 이전 + Archived + 전후 비교
│   ├── identity/
│   │   ├── apply-identity.sh                 # GitHub SSH 키 4종·allowed_signers·ssh/git 전역 서명 적용
│   │   ├── migrate-ai-keys.sh                # AI 서명 키 2종 Secretive 이전·유효기간 부여·~/.zshrc 갱신
│   │   ├── protect-vm-key.sh                 # VM 접속 키 암호 설정 + macOS UseKeychain 연동
│   │   └── zshrc.snippet                     # SSH_AUTH_SOCK(Secretive) + agy() AI 서명 래퍼 조각
│   ├── reinit-preview.sh                     # 읽기 전용 첫 커밋 대상 추출·민감패턴·gitleaks·용량 사전 감사
│   └── reinit.sh                             # 6중 안전 가드 통과 시 .git 재초기화·사람 서명 첫 커밋·Private push
└── tests/
    ├── test_backlog_cleanup.py               # TASK-8 브랜치 병합·카드 상태·수동검증 대기 불변식 검증
    └── test_claude_config.py                 # TASK-7 claude-config 아카이브 SHA-256 일치·README 검증
```

### 2.3 디렉터리 및 말단 파일별 역할 · 동작 · 입력 · 출력 맵 (52개 파일 전수)

#### A. 루트 설정 · 아카이브 · 로컬 민감 설정 · 테스트 (11개 파일)

| 경로 (말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.claude-code-agile-hooks.json`](file:///Users/coralstay/githubs/upkeep/.claude-code-agile-hooks.json) | 애자일 훅 프로젝트 설정 | `scripts/**` 변경 시 `tests/test_*` 테스트 선행 강제 및 `humanSigners: ["human"]` 사람 서명 검증 규칙 지정 | `claude-code-agile-hooks` 훅 | TDD·`Manual-Verified` 게이트 적용 범위 |
| [`.gitignore`](file:///Users/coralstay/githubs/upkeep/.gitignore) | Git 추적 제외 규칙 | `/local/`(민감 패턴·키 목록), Python/pytest/ruff 캐시, `.DS_Store` 커밋 차단 | Git 워킹 트리 | 민감 파일 유출 방지 |
| [`.mailmap`](file:///Users/coralstay/githubs/upkeep/.mailmap) | 전역 mailmap 자리표시 | 2026-11-06 새 출발 이후 옛 신원 이력이 없어 비워 두고 백업 경로만 주석 기록 | `git log`/`shortlog` | 매핑 없음 |
| [`.source-header.json`](file:///Users/coralstay/githubs/upkeep/.source-header.json) | 소스 헤더 검사 설정 | `scripts/**`·`runbooks/**` 포함, 문서(`README.md`/`NOTES.md`/`issue-577-comment.md`), `backlog/**`, `zshrc.snippet` 제외 | `source-header` CLI | 헤더 검사 대상 필터 |
| [`LICENSE`](file:///Users/coralstay/githubs/upkeep/LICENSE) · [`README.md`](file:///Users/coralstay/githubs/upkeep/README.md) | 라이선스 및 저장소 운영 헌장 | GNU AGPL-3.0-only 전문 및 Private 전용 원칙, 디렉터리 구성, `[수동 검증]`/`Manual-Verified` 규칙, `friction` 드래프트 기록 규칙 문서화 | 운영자·에이전트 열람 | 운영 절차 기준서 |
| [`claude-config/CLAUDE.md-2026-11-21.md`](file:///Users/coralstay/githubs/upkeep/claude-config/CLAUDE.md-2026-11-21.md) · [`claude-config/README.md`](file:///Users/coralstay/githubs/upkeep/claude-config/README.md) | 과거 `~/.claude/CLAUDE.md` 아카이브 및 안내 | 2026-11-21 삭제 직전 전역 Claude 지침 전문을 바이트 동일하게 보존(비활성 상태)하고 3개 절 구성·재적용 방법 설명 | `TASK-7` 아카이브, `test_claude_config.py` | 과거 전역 프롬프트 이력 보존 |
| [`local/patterns.sh`](file:///Users/coralstay/githubs/upkeep/local/patterns.sh) *(미추적, 내용 비노출)* | 로컬 민감 패턴 정규식 모듈 | `reinit-preview.sh`와 `reinit.sh`가 `source`하여 사용하는 민감 문자열 탐지 정규식 변수(`PAT_PREVIEW`, `PAT_REINIT`) 정의 *(보안상 패턴 본문 미기재)* | `reinit*.sh` 내부 로드 | 셸 정규식 패턴 환경변수 |
| [`tests/test_backlog_cleanup.py`](file:///Users/coralstay/githubs/upkeep/tests/test_backlog_cleanup.py) | `TASK-8` 병합·카드 정리 검증 테스트 | `task/TASK-1`·`origin/main` 조상 관계, 양쪽 파일 존재, 수동 검증 대기 카드(`TASK-2·3·4`) 미완료 유지 여부 검증 | `git rev-list`, `backlog/**`, `runbooks/**` | pytest PASS/FAIL |
| [`tests/test_claude_config.py`](file:///Users/coralstay/githubs/upkeep/tests/test_claude_config.py) | `TASK-7` 아카이브 무결성 테스트 | `claude-config/CLAUDE.md-2026-11-21.md`의 SHA-256을 고정 해시와 대조하고 `README.md` 필수 안내 포함 여부 검증 | `claude-config/*`, 기대 SHA-256 | pytest PASS/FAIL |

#### B. 운영 스크립트 (`scripts/`, 7개 파일) & 런북 (`runbooks/`, 6개 파일)

| 경로 (말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`scripts/reinit-preview.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit-preview.sh) | 읽기 전용 재초기화 사전 감사기 | `~/githubs` 전 저장소 첫 커밋 대상 파일(`.gitignore` 제외)을 추출해 민감 패턴(`local/patterns.sh`), `gitleaks dir`, >1MB 파일, 제3자 흔적, `doctree` Drive ID 유출 검사 | `[out_dir]`, `local/patterns.sh` | `<out>/<repo>.{files,findings}` 및 요약표 (종료 `0`/`1`) |
| [`scripts/reinit.sh`](file:///Users/coralstay/githubs/upkeep/scripts/reinit.sh) | 6중 가드 저장소 재초기화 실행기 | 로컬 mirror·`coralstay-archive` Archived·미리보기 파일 수 일치·민감 패턴 0건·사람 서명 키·비-AI 환경 6중 검증 후 `.git` 삭제→Touch ID 사람 서명 첫 커밋→Private 생성·push·메타 복원(멱등) | `[로컬경로]`(생략 시 17개 목록), `local/patterns.sh`, 백업 baseline | 새 `coralstay/<repo>` Private push + `verified=true` 확인 |
| [`scripts/archive-transfer.sh`](file:///Users/coralstay/githubs/upkeep/scripts/archive-transfer.sh) | 보관 조직 이전·아카이브 스크립트 | `archive-baseline.tsv` 목록의 저장소를 `coralstay-archive`로 `gh api .../transfer` 이전 + `Archived` 전환 후 PR/이슈/릴리스 수 전후 비교(멱등) | `~/githubs-backup/.../archive-baseline.tsv`, `gh` | 이전/Archived 상태 및 무결성 대조표 |
| [`scripts/identity/apply-identity.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/apply-identity.sh) | 신원·키·전역 Git 서명 일괄 적용기 | GitHub 인증/서명 SSH 키 4종 등록, `~/.ssh/allowed_signers`(`human`/`ai-claude-code`/`ai-antigravity`), `~/.ssh/config` Secretive 설정, `git config --global` 서명·noreply 적용(백업 1회, 멱등) | `~/.ssh/*.pub` 4종, `gh` CLI | 갱신된 SSH/Git 전역 설정 및 `ssh -T git@github.com` 검증 |
| [`scripts/identity/migrate-ai-keys.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/migrate-ai-keys.sh) | AI 서명 키 Secretive 이전기 | AI 서명 키 2종을 파일 키에서 Secure Enclave(Secretive)로 이전하고 `allowed_signers` 유효기간(사람 1년/AI 6개월) 설정 및 `~/.zshrc` `agy()` 키 경로 갱신 | Secretive 내 AI 키 2종 | 공개키 추출·GitHub 등록·`allowed_signers`/`~/.zshrc` 갱신 |
| [`scripts/identity/protect-vm-key.sh`](file:///Users/coralstay/githubs/upkeep/scripts/identity/protect-vm-key.sh) | VM SSH 키 암호화·키체인 연동기 | `~/.ssh/rocky-dev_ed25519`에 `ssh-keygen -p` 암호 설정 후 `~/.ssh/config.d/{rocky-dev,ebpf-tracer-v2.0.0}`에 `UseKeychain yes` 추가(멱등) | `~/.ssh/rocky-dev_ed25519`, SSH config.d | 암호화된 VM 키 + 키체인 자동 해제 설정 |
| [`scripts/identity/zshrc.snippet`](file:///Users/coralstay/githubs/upkeep/scripts/identity/zshrc.snippet) | 셸 신원·Antigravity 서명 조각 | Secretive `SSH_AUTH_SOCK` export 및 `agy()` 래퍼(`AI_AGENT="antigravity_agy"`, `GIT_CONFIG_*` AI 서명키·모델 주입) 정의 | `~/.zshrc`에 수동 반영 | Antigravity 커밋의 AI 서명·트레일러 자동 귀속 |
| [`runbooks/README.md`](file:///Users/coralstay/githubs/upkeep/runbooks/README.md) | 운영 런북 인덱스 | 저장소 재초기화(`reinit-preview`→`reinit`)와 보관 조직 이전(`archive-transfer`) 표준 절차 요약 | 운영자 열람 | 반복 운영 런북 진입점 |
| [`runbooks/secretive-short-read/README.md`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/README.md) · [`NOTES.md`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/NOTES.md) · [`issue-577-comment.md`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/issue-577-comment.md) | Secretive 4.0.0 쇼트 리드 런북·노트·이슈 초안 | `agile-hooks` 병렬 pytest 중 발생한 `communication with agent failed` 원인을 `SocketController.swift` `availableData` 단일 읽기(커밋 `54e0d00`)로 규명하고 upstream `#577` 보고 초안 정리 | Secretive·OpenSSH 소스, 실험 결과 | 결함 분석 기록 및 이슈 코멘트 초안 |
| [`runbooks/secretive-short-read/framing_demo.c`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/framing_demo.c) | SSH 에이전트 프레이밍 C 비교 데모 | `AF_UNIX SOCK_STREAM`에서 `buggy_serve()`(1 `read` = 1 메시지) vs `fixed_serve()`(4바이트 빅엔디언 길이 누적·추출·잔여 보존) 동작 비교 | `cc` 컴파일 후 단독 실행 | 분할 전송 시 실패 vs 재조립 성공 대조 출력 |
| [`runbooks/secretive-short-read/secretive_short_read_repro.py`](file:///Users/coralstay/githubs/upkeep/runbooks/secretive-short-read/secretive_short_read_repro.py) | 경량 Python 쇼트 리드 재현기 | 순수 Python 릴레이로 4바이트 길이와 본문 사이에 `--delay`를 삽입해 direct / zero-gap / split 및 선택적 `--control-ssh-agent` 성공률 비교 | `<pubkey.pub>`, `--runs`, `--delay`, `--agent`, `--control-ssh-agent` | 모드별 서명 성공률 비교표 (종료 `0`) |

#### C. 운영 백로그 (`backlog/`, 28개 파일 전수)

| 경로 (디렉터리 / 말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/upkeep/backlog/config.yml) · [`work-order.md`](file:///Users/coralstay/githubs/upkeep/backlog/work-order.md) | 백로그 설정 및 작업 순서표 | `project_name: "upkeep"`, `friction` 라벨 설정 및 미완료 운영 카드(`TASK-1`~`6`) 위상정렬 순서표 관리 | `backlog/tasks/*.md` | 실행 순서(`Stage 1: TASK-1·2·3` → 후속 단계) |
| [`backlog/tasks/`](file:///Users/coralstay/githubs/upkeep/backlog/tasks) (`task-1`~`task-8`, 8개 전수) | 핵심 보안·신원·공개 운영 카드 | **To Do 6건**(`TASK-1` public main-protect 자동 점검, `TASK-2` 민감정보 정리, `TASK-3` Secure Enclave/AI 키·이메일 비공개 재설계, `TASK-4` `coralstay-archive` 이전·재초기화, `TASK-5` 보안 기준선 점검 확장, `TASK-6` 저장소별 공개 전환 — 이 중 `TASK-2·3·4`는 `Manual-Verified` 사람 서명 대기) + **Done 2건**(`TASK-7` `~/.claude/CLAUDE.md` 아카이브·삭제, `TASK-8` `task/TASK-1` 병합 및 카드 정리) | 수동 검증 증거·스크립트 결과 | 운영 작업 추적 및 승인 게이트 |
| [`backlog/drafts/`](file:///Users/coralstay/githubs/upkeep/backlog/drafts) (17개: `draft-1`~`6`, `8`~`18`) · [`archive/drafts/`](file:///Users/coralstay/githubs/upkeep/backlog/archive/drafts) (`draft-7`, 1개) | 도구·규칙 마찰(`friction`) 및 후속 재초기화 초안 | `draft-1`(Antigravity 2개 저장소 후속 재초기화), `draft-2`~`6`(보관 리다이렉트·bash 3.2 한글 변수·push 오판·`.git/info/exclude` 소실·Antigravity 서명 우회), `draft-7`(보관됨: 훅 대상 경로 판정), `draft-8`~`16`(운영 카드 Done 게이트·브랜치 외 Done 누락·서명 설정 보호 누락·훅 설치본 드리프트·`backlog` CLI 제약·테스트 날짜 의존·`_vm.sh UseKeychain` 누락·`~/.claude` 의도된 마찰·`work_order.py` `config_guard` 충돌), `draft-17`(Secretive 쇼트 리드), `draft-18`(private main 보호·에이전트 키 분리) | 실전 운영 중 발생한 마찰 증상·재현 | 각 도구 저장소 개선 태스크의 원천 피드백 |

---

## 3. `troubleshooting` (장애 근본 원인 추적 · 재현 아카이브)

### 3.1 개요
- **경로 (Read-Only)**: [`~/githubs/troubleshooting`](file:///Users/coralstay/githubs/troubleshooting)
- **Git 상태**: `main` (`d6b01cb`, `2026-11-12`); 워킹 트리에 `troubleshooting-1.md` 1줄 미커밋 수정 존재(`written` → `drafted ... (not posted)`).
- **핵심 역할**: 실전 장애를 끝까지 추적한 사건 기록(`troubleshooting-N.md`)과 독립 재현·검증 코드(`troubleshooting-N/`)를 쌍으로 보관하는 공개용 아카이브입니다. `upkeep/runbooks/secretive-short-read/`의 심화·정제판(C 재조립 릴레이 내장 검증 포함)을 담고 있습니다.

### 3.2 전체 디렉터리 트리 (3개 디렉터리 · 11개 말단 파일 전수)

```text
troubleshooting/
├── .gitignore                                # .DS_Store, __pycache__, *.py[cod], /troubleshooting-*/framing_demo 제외
├── .mailmap                                  # 전역 mailmap 호환 빈 파일(옛 항목 백업 위치 안내)
├── .source-header.json                       # troubleshooting-*/** 헤더 검사 규칙 (README·backlog 제외)
├── LICENSE                                   # GNU AGPL-3.0-only 라이선스 전문
├── README.md                                 # 사건 목록표(#1 Secretive short read) 및 표준 문서 구조 안내
├── troubleshooting-1.md                      # 사건 #1 심층 리포트 (521줄, 요약→발견→데이터흐름→실험→원인/증거→남은질문)
├── backlog/
│   ├── config.yml                            # project_name: "troubleshooting" 백로그 설정
│   ├── tasks/
│   │   └── task-1 - source-header-적용-troubleshooting-헤더-본문-노트-표식.md   # Done: 헤더+본문 노트 표식 적용
│   └── work-order.md                         # work_order.py 자동 생성 순서표
└── troubleshooting-1/
    ├── framing_demo.c                        # AF_UNIX SOCK_STREAM 1-read(결함) vs 누적·재조립(정상) 비교 C 데모 (247줄)
    └── secretive_repro.py                    # 6단계 Secretive short read 재현·C 재조립 릴레이 검증 CLI (382줄)
```

### 3.3 디렉터리 및 말단 파일별 역할 · 동작 · 입력 · 출력 맵 (11개 파일 전수)

| 경로 (말단 파일) | 역할 | 동작 | 입력 (In) | 출력 (Out) |
| :--- | :--- | :--- | :--- | :--- |
| [`.gitignore`](file:///Users/coralstay/githubs/troubleshooting/.gitignore) | Git 무시 규칙 | `.DS_Store`, Python 바이트코드, 컴파일된 `/troubleshooting-*/framing_demo` 바이너리 제외 | Git 워킹 트리 | 추적 제외 목록 |
| [`.mailmap`](file:///Users/coralstay/githubs/troubleshooting/.mailmap) | 전역 mailmap 자리표시 | 2026-11-06 새 출발 이후 비워 둔 호환 파일 | `git log` | 매핑 없음 |
| [`.source-header.json`](file:///Users/coralstay/githubs/troubleshooting/.source-header.json) | 소스 헤더 검사 설정 | `troubleshooting-*/**`만 검사 대상으로 포함하고 `**/README.md`·`backlog/**` 제외 | `source-header` CLI | 헤더 검증 대상 필터 |
| [`LICENSE`](file:///Users/coralstay/githubs/troubleshooting/LICENSE) · [`README.md`](file:///Users/coralstay/githubs/troubleshooting/README.md) | 라이선스 및 사건 인덱스 | 코드에 AGPL-3.0-only 적용(인용된 OpenSSH·Secretive·man-pages 출처 구분), 6단계 표준 문서 구조 및 사건 #1 목록표 제공 | 독자·기여자 열람 | 사건별 진입 링크 및 라이선스 경계 |
| [`troubleshooting-1.md`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1.md) | 사건 #1 심층 원인 분석 보고서 (521줄) | Secretive 4.0.0 SSH 에이전트가 `SOCK_STREAM` 소켓 1회 읽기를 1개 메시지로 간주해 OpenSSH의 2회 `write()`(4B 길이 + 본문)를 유실하는 메커니즘을 소스·Mermaid 흐름도·6단계 실측 데이터로 증명 | `secretive_repro.py` 실측, OpenSSH/Secretive 소스 | upstream `#577`/`#579` 근거 기술 보고서 |
| [`troubleshooting-1/framing_demo.c`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1/framing_demo.c) | 소켓 프레이밍 비교 C 데모 (247줄) | 동일 클라이언트 분할·연속 바이트 패턴을 `read()` 1회=1메시지 서버와 누적·프레임 추출·잔여 보존 서버에 각각 전송해 short read 결함과 해결 패턴을 시연 | `cc -O2 framing_demo.c -o framing_demo && ./framing_demo` | 결함 서버 실패 vs 재조립 서버 성공 비교 출력 |
| [`troubleshooting-1/secretive_repro.py`](file:///Users/coralstay/githubs/troubleshooting/troubleshooting-1/secretive_repro.py) | 6단계 쇼트 리드 재현·검증 CLI (382줄) | 내장 C 프레임 재조립 릴레이를 `/tmp/sr-*`에서 즉석 `cc -O2` 컴파일한 뒤 direct·split·split+C 릴레이·동시 부하(`--concurrency`)·`git commit -S`·OpenSSH `ssh-agent` 대조군 6단계를 자동 실행하고 임시 파일 정리 | `<pubkey.pub>`, `--agent`, `--delay`, `--runs`, `--concurrency`, `--rounds` | 단계별 성공/실패 비교표 stdout (종료 `0`/`1`) |
| [`backlog/config.yml`](file:///Users/coralstay/githubs/troubleshooting/backlog/config.yml) · [`work-order.md`](file:///Users/coralstay/githubs/troubleshooting/backlog/work-order.md) · [`tasks/task-1 - source-header-적용-troubleshooting-헤더-본문-노트-표식.md`](file:///Users/coralstay/githubs/troubleshooting/backlog/tasks/task-1%20-%20source-header-%EC%A0%81%EC%9A%A9-troubleshooting-%ED%97%A4%EB%8D%94-%EB%B3%B8%EB%AC%B8-%EB%85%B8%ED%8A%B8-%ED%91%9C%EC%8B%9D.md) | 백로그 설정·순서표·완료 태스크 1건 | `troubleshooting` 백로그 메타데이터 및 `TASK-1`(Done: `source-header` 헤더+본문 노트 표식 적용 완료) 기록 | `backlog` CLI · `work_order.py` | 작업 이력 및 순서표 |
