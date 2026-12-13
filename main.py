"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single line (199 characters or fewer) to /output/entry.txt
for the make.fun judge. The scene: a tired wallet, fed once a month
on payday and emptied within days on late-night snacks and a
forgotten subscription, rates its owner one star and delivers the
verdict that it is really just a waiting room for receipts.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Fed once a month, emptied by Tuesday on "
    "2 a.m. snacks and a subscription unopened since March. "
    "I'm not a wallet, I'm a waiting room for receipts."
)


def validate(text):
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    # The rating is the joke's frame: exactly one filled star.
    if text.count("\u2605") != 1 or text.count("\u2606") != 4:
        raise ValueError("rating must be one filled star and four empty")
    # Brief elements: the star rating, the monthly feeding, how fast
    # the money leaves, the two concrete spends only a wallet would
    # remember, and the closing verdict in the wallet's own voice.
    for detail in (
        "\u2605\u2606\u2606\u2606\u2606",
        "once a month",
        "emptied by Tuesday",
        "2 a.m. snacks",
        "subscription unopened since March",
        "waiting room for receipts",
    ):
        if detail not in text:
            raise ValueError(f"missing brief element: {detail}")
    return text


def main():
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
