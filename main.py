import os

# One-sentence store review of adulthood: funny, painfully honest,
# three specific adult miseries (rent, 6am alarm, knees that predict
# rain) with the punchline in the final clause. Stdlib only, writes
# exactly one line to MAKEFUN_OUTPUT_DIR/entry.txt.
ENTRY = "One star: adulthood sold me freedom, then billed me for rent, woke me at 6am, and made my knees predict rain."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
