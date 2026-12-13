#!/usr/bin/env python3
"""make.fun u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b entry.

Writes one product review of being a human to /output/entry.txt:
a single sentence, 25 words or fewer, closing with a star rating,
as if the whole human experience had shipped and a disappointed
customer had two minutes to say their piece.

Python 3.13, standard library only. No network, no randomness:
every run writes identical bytes.
"""

import os

# The review text (one sentence + star rating), filled in below.
REVIEW = (
    "Shipped without a manual, the battery dies by 3pm, sleep mode "
    "crashes nightly, and support has never once answered, would not "
    "buy again. \u2605\u2606\u2606\u2606\u2606 (1/5 stars)"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only whitespace.
    if not 1 <= len(REVIEW) <= 180:
        raise ValueError(f"review must be 1-180 characters, got {len(REVIEW)}")
    if not REVIEW.strip():
        raise ValueError("review must contain a non-whitespace character")
    # The sentence part is everything before the star rating.
    sentence, _, rating = REVIEW.partition("\u2605")
    sentence = sentence.strip()
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation inside it.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError(f"review must be exactly one sentence, got: {sentence!r}")
    if any(ch in sentence for ch in "?!"):
        raise ValueError("review sentence must not contain '?' or '!'")
    # 25 words or fewer (the star rating is not part of the sentence).
    words = sentence.split()
    if len(words) > 25:
        raise ValueError(f"review sentence must be <=25 words, got {len(words)}")
    # Must close with a star rating.
    if not rating or "\u2605" not in REVIEW or "(1/5 stars)" not in REVIEW:
        raise ValueError("review must close with a star rating")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"wrote /output/entry.txt ({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
