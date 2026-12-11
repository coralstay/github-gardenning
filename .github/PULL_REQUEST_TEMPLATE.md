## 1. 왜 필요한가 (Why)

- 해결하는 문제 / 배경:

## 2. 어떻게 동작하는가 (How)

- 핵심 변경 사항 (In -> Process -> Out):

## 3. 무엇으로 확인하는가 (Verify)

- [ ] `garden verify --with-linters` (`8/8` check + 전수 테스트 + 린터 0오류)
- [ ] `uvx mypy garden-cli.py metrics garden stack scripts tests` (`0 issues`)
- [ ] `uvx zizmor .github/workflows` (`0 findings`)
- [ ] Python 3.9 하한선 실실행 검증 (`/usr/bin/python3`)
- [ ] 신규 도구/액션 추가 시 `catalog/tech-stack/*.md` 카드 작성 (`--check-uncurated` 통과)

## 4. 어디까지이고 대가·한계는 무엇인가 (Limit & Trade-off)

- 적용 경계 / 감수하는 한계:
- AI 에이전트 작성 여부 및 서명 키 확인 (`ai-antigravity` / `human`):
