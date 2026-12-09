from pathlib import Path


def read_review() -> tuple[str, bytes]:
    review_path = Path(__file__).resolve().with_name("review.txt")
    raw = review_path.read_bytes()
    text = raw.decode("utf-8")
    if not text or text.isspace():
        raise ValueError("review.txt must not be empty or whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review.txt must contain exactly one line")
    if len(text) < 1 or len(text) > 199:
        raise ValueError("review.txt must contain 1 to 199 characters")
    return text, raw


def main() -> None:
    _text, raw = read_review()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(raw)


if __name__ == "__main__":
    main()
