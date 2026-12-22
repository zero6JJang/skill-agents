# skill-agents

Claude Code 스킬 모음.

## it-news-telegram
오늘의 IT 뉴스를 검색해 한국어 보고서를 만들고 텔레그램으로 보냅니다.
- 위치: `.claude/skills/it-news-telegram/`
- 설정: 스킬 폴더의 `.env.example`을 `.env`로 복사하고 봇 토큰과 chat id를 채웁니다.
- 실행: Claude Code에서 "오늘 IT 뉴스 텔레그램으로 보내줘"

## 그 밖의 구성
| 이름 | 종류 | 위치 | 하는 일 |
|---|---|---|---|
| `/tidy-commit` | 스킬 (커맨드) | `.claude/skills/tidy-commit/` | 변경 확인 후 의미 단위로 커밋 정리 |
| `/weekly-report` | 스킬 (커맨드) | `.claude/skills/weekly-report/` | 최근 7일 커밋·보고서로 주간 리포트 생성과 검증 |
| report-style | 스킬 (자동) | `.claude/skills/report-style/` | 보고서 문체와 검증 규칙 |
| code-reviewer | 서브에이전트 | `.claude/agents/code-reviewer.md` | 읽기 전용 코드 리뷰 |
| tester | 서브에이전트 | `.claude/agents/tester.md` | 실행해서 동작 확인 (파일 수정 안 함) |
| 작업 완료 알림 | 훅 (Stop) | `.claude/settings.json`, `.claude/hooks/notify.ps1` | 응답이 끝나면 Windows 알림 |
| 설문 일괄 처리 | 헤드리스 스크립트 | `scripts/survey_batch.py` | `claude -p`로 설문 응답 분류·요약 |

설문 처리 예: `python scripts/survey_batch.py scripts/sample_survey.csv --column 응답`

## GitHub Actions
이슈나 PR 댓글에 `@claude`를 쓰면 Claude가 응답합니다 (`.github/workflows/claude.yml`).
