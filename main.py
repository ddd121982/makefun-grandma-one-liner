"""A text from grandma: caps lock on, secret already out.

Drafts considered: defrosting soup on Sunday (sweet, weak),
eat more love grandma (the whole field sends that), and a
caps-lock warning about a secret the church group already
heard. Irreversible beats cute. Gate: 120 characters.
"""

import os

# She is not whispering. She never learned how.
GRANDMAS_TEXT = (
    "DEAR, YOUR COUSIN IS PREGNANT. DO NOT TELL HER MOTHER. "
    "I TOLD THE CHURCH GROUP BY ACCIDENT."
)


def fits_her_phone(text):
    if len(text) > 120:
        raise SystemExit(f"too long for grandma: {len(text)}")
    if text != text.upper():
        raise SystemExit("the caps lock fell off")
    return text


def press_send(text):
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "./output"
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(text)
    return path


if __name__ == "__main__":
    message = fits_her_phone(GRANDMAS_TEXT)
    print(message)
    # Revised: report the spare room under her 120 cap.
    print("written:", press_send(message), len(message),
          "chars,", 120 - len(message), "to spare")
