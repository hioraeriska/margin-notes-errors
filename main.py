import os

TEXT = """Margin Notes sells one-page summaries of long leases.
Job: rewrite three upload errors so a tenant knows what to do.
First try:
1. Sorry, your file could not be uploaded.
2. Sorry, that page could not be read.
3. Sorry, something went wrong.
Shift Lead, 61/100: "Three sorries, no next step. Tell them the fix."
Second try:
1. Too big: this lease is 9 MB, the limit is 3 MB. Split it, then upload part 1.
2. Page 4 is a photo, not text. Retake it flat, in daylight.
3. Upload stopped at 80%. Your pages are saved; press Resume, not Start.
Shift Lead, 88/100: "Now every error ends with a door. Hired — the errors are yours."
"""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
