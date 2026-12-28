import os

LINE = "I counted 3,651 nights, 412 drool stains, 89 punches at 3 a.m. and every name you mumbled asleep; say 'five more minutes' again and I tell your wife."

def main():
    assert LINE.isascii()
    assert 1 <= len(LINE) <= 155
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
