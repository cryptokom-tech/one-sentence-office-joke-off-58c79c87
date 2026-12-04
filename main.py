"""Write one original one-sentence office-life joke to entry.txt."""

import os

JOKE = (
    "Finance rejected my train receipt, demanding a business case, "
    "two approvals, and a witness to swear I had not walked to the "
    "client meeting."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == JOKE
    assert 1 <= len(written) <= 199
    assert written.strip() != ""
    assert written.count(".") == 1 and written.endswith(".")
    assert "?" not in written and "!" not in written and "\n" not in written


if __name__ == "__main__":
    main()
