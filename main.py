"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula as a single text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). The gate requires UTF-8 text of
1 to 280 characters, so the formula is packed dense: hook template,
caption system, retention beat map and tool chain, applied beat by
beat to the example Short "I Let My AI Farm a Testnet While I Slept".
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00, balance up overnight \u2014 "
    "'My AI made money while I slept?' "
    "CAPS: word-by-word yellow lower-third; $/numbers highlighted "
    "(eyes track money). "
    "BEATS: 2-12s agent 02:00/03:30/05:00; 12-20s failure; "
    "20-30s payoff+loop Q. "
    "TOOLS: Veo 9:16, ElevenLabs VO, CapCut."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
