"""Last-cookie excuse, one line for a make.fun bounty."""
import os

ENTRY = (
    "I ate it so Santa would not have to choose between "
    "the cookie and his cholesterol — you are welcome, Christmas."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 120
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
