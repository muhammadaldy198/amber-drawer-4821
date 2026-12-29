import os

SENTENCE = (
    "Sorry, Dana, but after you pried 14 paint cans with our teeth "
    "and left us sticky by the sink, we kept the warm side and made you the spare."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
