# Works on my machine: one-line excuse entry.
# Writes the single entry line to the gate output path.
import os

LINE = (
    "...because my laptop alone still had FEATURE_X=1 in a .env I never "
    "committed; prod found out at 9:04 a.m. on the client call, right "
    "after I said, 'Watch this.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
