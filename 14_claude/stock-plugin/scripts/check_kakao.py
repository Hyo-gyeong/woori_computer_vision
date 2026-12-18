"""카카오톡 전송 직전 검사: 200자 이내, 양식, 투자 권유 표현.

위반하면 exit 2 + stderr 로 이유를 돌려줘 전송을 막는다.
"""
import json
import re
import sys

MAX_LEN = 200
FOOTER = "※ 투자 추천 아님"

# 양식에 반드시 있어야 하는 조각
REQUIRED = [
    "📈 오늘 증시 (",
    "⏰",
    "가져옴 · 한국거래소",
    "▪ KOSPI",
    "▪ KOSDAQ",
    "📝",
    FOOTER,
]

# 행동을 권하는 표현만 막는다 (사실 서술은 허용)
BANNED = re.compile(
    r"(사라|팔라)(?![가-힣])"
    r"|사세요|파세요|사야|팔아야|담으세요"
    r"|매수\s*(하세요|추천|권유)|매도\s*(하세요|추천|권유)"
    r"|추천드|유망|급등\s*예상|오를\s*것"
)


def main() -> int:
    data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    msg = data.get("tool_input", {}).get("message", "")
    errors = []

    if len(msg) > MAX_LEN:
        errors.append(f"{len(msg)}자라서 {MAX_LEN}자를 넘었어요.")

    missing = [r for r in REQUIRED if r not in msg]
    if missing:
        errors.append("양식에서 빠진 항목: " + ", ".join(missing))

    # 고정 문구는 검사에서 제외
    body = msg.replace(FOOTER, "")
    found = BANNED.search(body)
    if found:
        errors.append(f"투자 권유 표현이 있어요: '{found.group(0)}'")

    if errors:
        sys.stderr.buffer.write(
            ("카톡 전송 차단 - 고쳐서 다시 보내세요.\n- " + "\n- ".join(errors) + "\n").encode("utf-8")
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
