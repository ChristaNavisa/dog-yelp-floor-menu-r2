"""Write the dog's one-line Yelp review to the output directory."""

import os

RATING = "★★★★☆"
COMPLAINT = "He eats toast over the sink like a raccoon with rent"
PAYOFF = "crumbs land at dog height. Excellent floor menu, would lick again."
LINE = f"{RATING} {COMPLAINT}; {PAYOFF}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
