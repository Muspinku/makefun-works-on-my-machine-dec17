"""Works on My Machine: The Funniest One-Line AI Excuse (make.fun).

Writes the one-line excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1-280 characters, not only whitespace.
Deterministic: identical bytes on every run.
"""
import os

ENTRY = (
    "My machine is Dale from accounting, who runs the script by hand "
    "every Tuesday at 4:40 for $17 and a gas-station donut: "
    "'works on my machine' was his one condition."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
