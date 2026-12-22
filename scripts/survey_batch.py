"""설문 응답을 claude -p(헤드리스)로 분류하고 전체 요약을 만든다.

사용법:
  python scripts/survey_batch.py 입력.csv [--column 응답] [--categories "만족,불만,건의,기타"] [--out 결과.csv]
  python scripts/survey_batch.py --selftest
결과: <out>.csv (원본 + 분류 열), <out>_summary.md (분류별 개수 + 요약)
"""
import argparse, csv, shutil, subprocess, sys
from collections import Counter
from pathlib import Path

CLAUDE = shutil.which("claude")


def ask(prompt, text):
    # 응답 본문은 stdin으로 넘겨 따옴표/줄바꿈 이스케이프 문제를 피한다
    r = subprocess.run([CLAUDE, "-p", prompt], input=text, capture_output=True,
                       text=True, encoding="utf-8", timeout=180)
    if r.returncode != 0:
        raise RuntimeError(f"claude -p 실패: {r.stderr.strip()}")
    return r.stdout.strip()


def normalize(answer, categories):
    """모델 답에서 분류명을 찾는다. 못 찾으면 마지막 분류(기타)."""
    for c in categories:
        if c in answer:
            return c
    return categories[-1]


def main(a):
    if not CLAUDE:
        sys.exit("claude 명령을 찾을 수 없습니다.")
    cats = [c.strip() for c in a.categories.split(",") if c.strip()]
    with open(a.input, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or a.column not in rows[0]:
        sys.exit(f"'{a.column}' 열이 없습니다. 있는 열: {list(rows[0]) if rows else '없음'}")

    prompt = (f"다음 설문 응답을 [{', '.join(cats)}] 중 하나로 분류하라. "
              "분류명 하나만 출력하고 다른 말은 쓰지 마라.")
    # shortcut: 응답 1개당 claude 호출 1번이라 수백 건이면 느림, 그때는 여러 건씩 묶어 JSON으로 받도록 바꿀 것
    for i, row in enumerate(rows, 1):
        text = (row[a.column] or "").strip()
        row["분류"] = normalize(ask(prompt, text), cats) if text else cats[-1]
        print(f"[{i}/{len(rows)}] {row['분류']}  {text[:40]}")

    out = Path(a.out or Path(a.input).with_name(Path(a.input).stem + "_분류.csv"))
    with open(out, "w", encoding="utf-8-sig", newline="") as f:  # BOM: 엑셀에서 한글 안 깨지게
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    counts = Counter(r["분류"] for r in rows)
    listing = "\n".join(f"[{r['분류']}] {r[a.column]}" for r in rows)
    summary = ask("다음은 분류된 설문 응답이다. 한국어로 핵심 의견 3~5개와 개선 제안 2~3개를 "
                  "짧은 글머리표로 요약하라. 응답에 없는 내용은 쓰지 마라.", listing)
    md = out.with_name(out.stem + "_summary.md")
    md.write_text("# 설문 요약\n\n## 분류별 개수\n"
                  + "".join(f"- {c}: {counts.get(c, 0)}건\n" for c in cats)
                  + f"\n## 요약\n{summary}\n", encoding="utf-8")
    print(f"완료: {out}\n      {md}")


def selftest():
    cats = ["만족", "불만", "건의", "기타"]
    assert normalize("불만", cats) == "불만"
    assert normalize("분류: 건의입니다", cats) == "건의"
    assert normalize("모르겠음", cats) == "기타"
    print("selftest ok")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("input", nargs="?")
    p.add_argument("--column", default="응답")
    p.add_argument("--categories", default="만족,불만,건의,기타")
    p.add_argument("--out")
    p.add_argument("--selftest", action="store_true")
    a = p.parse_args()
    if a.selftest:
        selftest()
    elif a.input:
        main(a)
    else:
        p.print_help()
