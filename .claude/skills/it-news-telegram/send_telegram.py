"""보고서 파일을 텔레그램으로 전송. 사용법: python send_telegram.py <report.md>  |  --selftest"""
import json, os, sys, urllib.parse, urllib.request
from pathlib import Path

LIMIT = 4000  # 텔레그램 메시지 최대 4096자


def load_config():
    env = {}
    f = Path(__file__).with_name(".env")
    if f.exists():
        for line in f.read_text(encoding="utf-8-sig").splitlines():  # 메모장/PowerShell이 붙이는 BOM 무시
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"')
    token = os.environ.get("TELEGRAM_BOT_TOKEN") or env.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID") or env.get("TELEGRAM_CHAT_ID")
    if not token or not chat:
        sys.exit("TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID 가 없습니다 (환경변수 또는 스킬 폴더의 .env)")
    return token, chat


def chunks(text, limit=LIMIT):
    """줄 단위로 limit 이하 조각으로 나눈다. 한 줄이 limit보다 길면 강제로 자른다."""
    out, cur = [], ""
    for line in text.splitlines(keepends=True):
        while len(line) > limit:
            if cur:
                out.append(cur); cur = ""
            out.append(line[:limit]); line = line[limit:]
        if len(cur) + len(line) > limit:
            out.append(cur); cur = ""
        cur += line
    if cur.strip():
        out.append(cur)
    return out


def send(token, chat, text):
    data = urllib.parse.urlencode({"chat_id": chat, "text": text, "disable_web_page_preview": "true"}).encode()
    try:
        with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data, timeout=30) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        res = json.load(e)
    if not res.get("ok"):
        sys.exit(f"텔레그램 전송 실패: {res.get('description')}")


def selftest():
    text = "a" * 9000 + "\n" + "\n".join(f"line {i}" for i in range(2000))
    parts = chunks(text)
    assert all(len(p) <= LIMIT for p in parts)
    assert "".join(parts) == text
    print("selftest ok")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--selftest":
        selftest(); sys.exit()
    token, chat = load_config()
    parts = chunks(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for p in parts:
        send(token, chat, p)
    print(f"전송 완료: {len(parts)}개 메시지")
