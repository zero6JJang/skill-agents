---
name: it-news-telegram
description: 오늘의 IT 뉴스를 웹에서 검색·수집해 한국어 보고서를 작성하고 텔레그램으로 보낸다. "IT 뉴스 보고서", "오늘 IT 뉴스 텔레그램으로", /it-news-telegram 요청 시 사용.
---

# 오늘의 IT 뉴스 → 보고서 → 텔레그램

## 1. 수집
- 오늘 날짜(YYYY-MM-DD)를 확인한다.
- WebSearch로 오늘(없으면 최근 24시간) IT 뉴스를 찾는다. 한 번에 여러 검색을 보낸다. 예:
  - "오늘 IT 뉴스 {날짜}", "AI 뉴스 {날짜}", "반도체 뉴스 {날짜}", "tech news today {date}"
- 중복을 빼고 중요한 기사 7~10개를 고른다. 각 기사마다 제목, 출처, 링크, 핵심 내용을 확보한다.
- 검색 결과에 없는 내용은 지어내지 않는다. 날짜가 오늘이 아니면 그렇다고 표시한다.

## 2. 보고서 작성
`C:\Users\ai784\Desktop\day6\reports\it_news_{YYYY-MM-DD}.md`에 아래 형식으로 저장한다.

```
📰 오늘의 IT 뉴스 ({YYYY-MM-DD})

■ 한 줄 요약
(오늘 흐름을 2~3문장으로)

■ 주요 뉴스
1. 제목 (출처)
   - 핵심 내용 1~2줄
   - 링크
...

■ 시사점
- 2~3개
```

텔레그램은 일반 텍스트로 보내므로 마크다운 기호(#, **, 표)는 쓰지 않는다.

## 3. 텔레그램 전송
```
python "C:\Users\ai784\Desktop\day6\.claude\skills\it-news-telegram\send_telegram.py" "C:\Users\ai784\Desktop\day6\reports\it_news_{YYYY-MM-DD}.md"
```
- 토큰과 chat id는 환경변수 `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, 없으면 스킬 폴더의 `.env`에서 읽는다.
- 전송 실패 시 오류 메시지를 사용자에게 그대로 보여주고, 보고서 파일 경로를 알려준다.
