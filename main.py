"""Forgot Your Password Again: The One-Line Excuse.

Entry for the make.fun competition
u-jackxyz72-forgot-your-password-again-the-one-line-99715355.
Prints exactly one funny line — the excuse — and nothing else.

Revision history:
- Draft pick (candidate 2 of 8): the password manager remembers 3,847
  passwords; the master one had "a capital letter and betrayal in it".
- Revision 1: repeated 3,847 as the hinge — forgot the one password
  that unlocks the other 3,847. Ended on arithmetic, not feeling.
- Revision 2 (final): "flawlessly" for contrast, dropped the repeated
  number, closed on the image of locking my keys inside the vault.
"""

LINE = (
    "My password manager flawlessly remembers 3,847 passwords; "
    "I forgot the one that unlocks them, which feels like "
    "locking my keys inside the vault."
)


def main() -> None:
    # One line, no decoration: the excuse has to land in a single read.
    print(LINE)


if __name__ == "__main__":
    main()
