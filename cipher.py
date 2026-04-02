"""
=============================================================
  CAESAR CIPHER TOOLKIT  —  cipher.py  (YOUR file to edit)
=============================================================
Each student edits ONE function only.

How the alphabet shift works:
  A=0  B=1  C=2  ...  Y=24  Z=25
  Shift E (pos 4) forward by 3:  (4+3)%26 = 7 → H
  Shift H (pos 7) backward by 3: (7-3)%26 = 4 → E
  % 26 handles wrap-around: X(23)+5=28 → 28%26=2 → C

Useful Python:
  ord('A') = 65       chr(65) = 'A'
  ord('H') - ord('A') = 7       (gives position 0-25)
  'H'.isupper() = True          'h'.islower() = True
  'H'.isalpha() = True          '5'.isalpha() = False
=============================================================
"""

ALPHABET          = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ENGLISH_FREQ_ORDER = "ETAOINSHRDLCUMWFGYPBVKJXQZ"


# =============================================================
# STUDENT 1 (team leader) — encrypt()
# Branch: feature/encrypt
# =============================================================
def encrypt(message: str, shift: int) -> dict:

  """
    Shift every letter in message FORWARD by shift positions.
    Leave spaces, numbers, and punctuation completely unchanged.
    Preserve original case (uppercase stays uppercase).

    PARAMETERS:
      message : str — the plain text.   Example: "Hello, World!"
      shift   : int — positions to shift. Example: 3

    STEP-BY-STEP FOR EACH CHARACTER:
      1. If char.isalpha() is False  → add to result unchanged
      2. pos     = ord(char.upper()) - ord('A')   # 'H' → 7
      3. new_pos = (pos + shift) % 26             # (7+3)%26 = 10
      4. new_char = chr(new_pos + ord('A'))        # 10 → 'K'
      5. if char.islower(): new_char = new_char.lower()


    RETURN — main.py reads exactly these 3 keys:
      {
          "original": "Hello, World!",   # str — original message unchanged
          "shift":    3,                  # int — the shift used
          "encoded":  "Khoor, Zruog!",   # str — every letter shifted forward
      }

    TODO: delete the raise line below and write your code.
    """
  encrypted_text = ''
  for char in message:
      if char.isalpha():
          shift_base = ord('a') if char.islower() else ord('A')
          new_char = chr((ord(char) - shift_base + shift) % 26 + shift_base)
          encrypted_text += new_char
      else:
          encrypted_text += char
  return {
      "original": message,         # str — plain text unchanged
      "shift":    shift,           # int — the shift number
      "encoded":  encrypted_text,  # str — shifted result
  }

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "original": message,         # str — plain text unchanged
    #     "shift":    shift,           # int — the shift number
    #     "encoded":  encoded_string,  # str — shifted result
    # }
    #
    # Concrete example for message="Hello, World!" shift=3:
    # return {
    #     "original": "Hello, World!",
    #     "shift":    3,
    #     "encoded":  "Khoor, Zruog!",
    # }


# =============================================================
# STUDENT 2 — decrypt()
# Branch: feature/decrypt
# =============================================================
def decrypt(encoded: str, shift: int) -> dict:
    """
    Shift every letter in encoded BACKWARD by shift positions.
    Leave spaces, numbers, and punctuation completely unchanged.
    Preserve original case.

    PARAMETERS:
      encoded : str — the encrypted text.  Example: "Khoor, Zruog!"
      shift   : int — the original shift.  Example: 3

    STEP-BY-STEP FOR EACH CHARACTER:
      Same as encrypt but SUBTRACT instead of add:
      new_pos = (pos - shift) % 26
      % 26 handles negative wrap: A(0)-3 = -3 → -3%26 = 23 → X

    SHORTCUT: decrypt(text, N) == encrypt(text, 26-N)

    EXAMPLE — decrypt("Khoor, Zruog!", 3):
      K(10)-3=H  h(7)-3=e  o(14)-3=l  o(14)-3=l  r(17)-3=o
      , → ,  (space) → (space)
      Z(25)-3=W  r(17)-3=o  u(20)-3=r  o(14)-3=l  g(6)-3=d
      ! → !
      decoded = "Hello, World!"

    RETURN — main.py reads exactly these 3 keys:
      {
          "encoded": "Khoor, Zruog!",   # str — encoded text unchanged
          "shift":   3,                  # int — the shift used
          "decoded": "Hello, World!",   # str — every letter shifted backward
      }

    TODO: delete the raise line below and write your code.
    """
    raise NotImplementedError(
        "STUDENT 2: decrypt() not done yet.\n"
        "  Branch: feature/decrypt  |  Edit: cipher.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "encoded": encoded,          # str — encoded text unchanged
    #     "shift":   shift,            # int — the shift number
    #     "decoded": decoded_string,   # str — shifted backward result
    # }
    #
    # Concrete example for encoded="Khoor, Zruog!" shift=3:
    # return {
    #     "encoded": "Khoor, Zruog!",
    #     "shift":   3,
    #     "decoded": "Hello, World!",
    # }


# =============================================================
# STUDENT 3 — brute_force()
# Branch: feature/brute-force
# =============================================================
def brute_force(encoded: str) -> dict:
    """
    Try every possible shift (1 through 25) and return all
    decoded attempts. The human reads the list and picks the
    line that looks like real English.

    PARAMETER:
      encoded : str — the encrypted text.  Example: "Khoor Zruog"

    ALGORITHM:
      attempts = []
      for shift in range(1, 26):          # 1, 2, 3 ... 25
          decoded = shift every letter backward by shift
          attempts.append({"shift": shift, "decoded": decoded})
      return the full list

    EXAMPLE — brute_force("Khoor Zruog"):
      Shift 1  → "Jgnnq Yqtnf"    gibberish
      Shift 2  → "Ifmmp Xpsme"    gibberish
      Shift 3  → "Hello World"    ← readable — this is the answer
      Shift 4  → "Gdkkn Vnqkc"    gibberish
      ...
      Shift 25 → "Lipps Asvph"    gibberish

    RETURN — main.py reads exactly these 2 keys:
      {
          "encoded":  "Khoor Zruog",
          "attempts": [
              {"shift": 1,  "decoded": "Jgnnq Yqtnf"},
              {"shift": 2,  "decoded": "Ifmmp Xpsme"},
              {"shift": 3,  "decoded": "Hello World"},
              {"shift": 4,  "decoded": "Gdkkn Vnqkc"},
              ...
              {"shift": 25, "decoded": "Lipps Asvph"},
          ],
      }
      RULES:
        - "attempts" is a list of EXACTLY 25 dicts
        - shifts run 1 through 25 IN ORDER
        - each dict has EXACTLY: "shift" (int) and "decoded" (str)

    TODO: delete the raise line below and write your code.
    """
    raise NotImplementedError(
        "STUDENT 3: brute_force() not done yet.\n"
        "  Branch: feature/brute-force  |  Edit: cipher.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "encoded":  encoded,    # str  — encoded text unchanged
    #     "attempts": attempts,   # list — exactly 25 dicts
    # }
    #
    # Concrete example for encoded="Khoor Zruog":
    # return {
    #     "encoded": "Khoor Zruog",
    #     "attempts": [
    #         {"shift": 1,  "decoded": "Jgnnq Yqtnf"},
    #         {"shift": 2,  "decoded": "Ifmmp Xpsme"},
    #         {"shift": 3,  "decoded": "Hello World"},
    #         ...
    #         {"shift": 25, "decoded": "Lipps Asvph"},
    #     ],
    # }


# =============================================================
# STUDENT 4 — frequency_analysis()
# Branch: feature/frequency-analysis
# =============================================================
def frequency_analysis(encoded: str) -> dict:
    """
    Use letter frequency statistics to guess the Caesar shift
    without knowing the key. Works best on 100+ character messages.

    PARAMETER:
      encoded : str — the encrypted text.

    HOW IT WORKS:
      In English E is the most common letter (~12.7% of text).
      Because Caesar shifts ALL letters by the SAME amount,
      the most common letter in the encoded message is probably E.

      Step 1 — Count letters (uppercase, skip non-letters):
        counts = {}
        for char in encoded.upper():
            if char.isalpha():
                counts[char] = counts.get(char, 0) + 1

      Step 2 — Find the most common letter:
        most_common = max(counts, key=counts.get)

      Step 3 — Calculate the shift:
        guessed_shift = (ord(most_common) - ord('E')) % 26

      Step 4 — Decode with that shift:
        decoded = ... (shift every letter backward by guessed_shift)

      Step 5 — Set confidence based on letter count:
        letters_only = [c for c in encoded.upper() if c.isalpha()]
        if   len(letters_only) >= 100: confidence = "high"
        elif len(letters_only) >= 50:  confidence = "medium"
        else:                          confidence = "low"

    EXAMPLE — long message encoded with shift 13 (ROT13):
      Most common letter in encoded → R  (because E+13=R)
      guessed_shift = (ord('R') - ord('E')) % 26 = (82-69)%26 = 13
      confidence = "high"  (100+ letters)

    RETURN — main.py reads exactly these 6 keys:
      {
          "encoded":            "Khoor Zruog",
          "letter_counts":      {"K":1, "H":1, "O":2, "R":1, "Z":1, "G":1},
          "most_common_letter": "O",
          "guessed_shift":      10,
          "confidence":         "low",
          "best_guess": {
              "shift":   10,
              "decoded": "Axeeh Phkew",
          },
      }
      RULES:
        - "letter_counts"  dict — only letters that appear, values are ints
        - "most_common_letter" — single uppercase letter string
        - "guessed_shift"  — int, 0 to 25
        - "confidence"     — exactly "high", "medium", or "low"
        - "best_guess"     — dict with "shift" (int) and "decoded" (str)

    TODO: delete the raise line below and write your code.
    """
    raise NotImplementedError(
        "STUDENT 4: frequency_analysis() not done yet.\n"
        "  Branch: feature/frequency-analysis  |  Edit: cipher.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "encoded":            encoded,
    #     "letter_counts":      counts,         # dict {letter: count}
    #     "most_common_letter": most_common,    # str  single uppercase letter
    #     "guessed_shift":      guessed_shift,  # int  0-25
    #     "confidence":         confidence,     # str  "high"/"medium"/"low"
    #     "best_guess": {
    #         "shift":   guessed_shift,         # int
    #         "decoded": decoded_string,        # str
    #     },
    # }
    #
    # Concrete example for short "Khoor Zruog" (real shift was 3):
    # return {
    #     "encoded":            "Khoor Zruog",
    #     "letter_counts":      {"K":1,"H":1,"O":2,"R":1,"Z":1,"G":1},
    #     "most_common_letter": "O",
    #     "guessed_shift":      10,
    #     "confidence":         "low",
    #     "best_guess":         {"shift":10, "decoded":"Axeeh Phkew"},
    # }
