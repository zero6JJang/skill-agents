---
name: tidy-commit
description: 작업 트리의 변경을 확인하고 의미 단위로 나눠 커밋한다. 사용자가 /tidy-commit 을 입력할 때만 실행.
disable-model-invocation: true
---

# 변경 확인 후 커밋 정리

1. 현재 상태 확인
   - `git status --short --branch`, `git diff`, `git diff --staged`
   - 브랜치가 main이 아니면 그대로 진행하고, main이면 그대로 커밋해도 되는지 사용자에게 한 번 묻는다.
2. 올리면 안 되는 파일 걸러내기
   - `.env`, 토큰·키가 보이는 파일, `reports/` 같은 출력물은 커밋하지 않는다. 발견하면 사용자에게 알리고 `.gitignore` 추가를 제안한다.
   - diff에 `sk-ant-`, `token`, `password` 같은 값이 보이면 멈추고 알린다.
3. 의미 단위로 묶기
   - 기능 추가 / 버그 수정 / 문서 / 설정처럼 목적이 다른 변경은 커밋을 나눈다.
   - 묶음 계획(커밋별 파일 목록 + 메시지)을 먼저 보여주고 사용자 확인을 받는다.
4. 커밋
   - 묶음마다 `git add <파일>` → `git commit`. `git add -A`는 쓰지 않는다.
   - 메시지 형식: `<type>: <한국어 요약>` (type: feat, fix, docs, chore, refactor)
5. 마무리
   - `git log --oneline -n <커밋 수>`로 결과를 보여준다.
   - push는 사용자가 요청할 때만 한다.
