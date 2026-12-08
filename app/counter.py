import argparse
import re
import sys
from collections import Counter

WORD_RE = re.compile(r"\w+")


def count_words(text: str) -> Counter:
    return Counter(w.lower() for w in WORD_RE.findall(text))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Count words in a text file")
    parser.add_argument("file", help="path to a text file")
    parser.add_argument("-n", "--top", type=int, default=10)
    args = parser.parse_args(argv)

    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    counts = count_words(text)
    print(f"Total words: {sum(counts.values())}")
    print(f"Unique words: {len(counts)}")
    for word, n in counts.most_common(args.top):
        print(f"{word}: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
