import os

LINE = "I never said that."


def main():
    text = LINE.strip()
    if len(text.split()) != 4:
        raise ValueError("exactly four words are required here")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
