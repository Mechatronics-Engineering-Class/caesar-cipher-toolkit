"""
Caesar Cipher tests — run before opening your Pull Request.
  python tests/test_cipher.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

passed = 0; failed = 0

def test(name, result):
    global passed, failed
    if result: print(f"  [PASS] {name}"); passed += 1
    else:      print(f"  [FAIL] {name}"); failed += 1

def safe(fn, *args):
    try: return fn(*args)
    except NotImplementedError as e: print(f"\n  [SKIP] {e}\n"); return None

from cipher import encrypt, decrypt, brute_force, frequency_analysis

print("\n--- Student 1: encrypt() ---")
r = safe(encrypt, "Hello, World!", 3)
if r:
    test("Returns a dict",                      isinstance(r, dict))
    test("Has keys: original, shift, encoded",  all(k in r for k in ["original","shift","encoded"]))
    test("original is unchanged",               r["original"] == "Hello, World!")
    test("shift is int 3",                      r["shift"] == 3)
    test("encoded is 'Khoor, Zruog!'",          r["encoded"] == "Khoor, Zruog!")
    test("comma unchanged in encoded",          "," in r["encoded"])
    test("exclamation unchanged in encoded",    "!" in r["encoded"])
r2 = safe(encrypt, "xyz", 3)
if r2: test("wrap-around: xyz→abc with shift 3", r2["encoded"] == "abc")
r3 = safe(encrypt, "Hello World", 13)
if r3:
    test("uppercase letter stays uppercase",    r3["encoded"][0].isupper())
    test("lowercase letter stays lowercase",    r3["encoded"][1].islower())

print("\n--- Student 2: decrypt() ---")
r = safe(decrypt, "Khoor, Zruog!", 3)
if r:
    test("Returns a dict",                      isinstance(r, dict))
    test("Has keys: encoded, shift, decoded",   all(k in r for k in ["encoded","shift","decoded"]))
    test("encoded is unchanged",                r["encoded"] == "Khoor, Zruog!")
    test("shift is int 3",                      r["shift"] == 3)
    test("decoded is 'Hello, World!'",          r["decoded"] == "Hello, World!")
r2 = safe(decrypt, "abc", 3)
if r2: test("wrap-around: abc→xyz with shift 3", r2["decoded"] == "xyz")
enc = safe(encrypt, "Testing 123!", 7)
if enc:
    dec = safe(decrypt, enc["encoded"], 7)
    if dec: test("round-trip: encrypt then decrypt = original", dec["decoded"] == "Testing 123!")

print("\n--- Student 3: brute_force() ---")
r = safe(brute_force, "Khoor Zruog")
if r:
    test("Returns a dict",                      isinstance(r, dict))
    test("Has keys: encoded, attempts",         all(k in r for k in ["encoded","attempts"]))
    test("encoded is unchanged",                r["encoded"] == "Khoor Zruog")
    test("attempts is a list",                  isinstance(r["attempts"], list))
    test("attempts has exactly 25 items",       len(r["attempts"]) == 25)
    test("each item is a dict",                 all(isinstance(a,dict) for a in r["attempts"]))
    test("each dict has shift and decoded",     all("shift" in a and "decoded" in a for a in r["attempts"]))
    test("shifts are 1 through 25 in order",    [a["shift"] for a in r["attempts"]] == list(range(1,26)))
    test("shift 3 gives 'Hello World'",         r["attempts"][2]["decoded"] == "Hello World")
    test("shift values are ints",               all(isinstance(a["shift"],int) for a in r["attempts"]))

print("\n--- Student 4: frequency_analysis() ---")
r = safe(frequency_analysis, "Khoor Zruog")
if r:
    req = ["encoded","letter_counts","most_common_letter","guessed_shift","confidence","best_guess"]
    test("Returns a dict",                      isinstance(r, dict))
    test("Has all 6 required keys",             all(k in r for k in req))
    test("letter_counts is a dict",             isinstance(r["letter_counts"], dict))
    test("letter_counts values are ints",       all(isinstance(v,int) for v in r["letter_counts"].values()))
    test("letter_counts has no spaces or nums", all(k.isalpha() for k in r["letter_counts"]))
    test("most_common_letter is 1 UPPERCASE",   len(r["most_common_letter"])==1 and r["most_common_letter"].isupper())
    test("guessed_shift is int 0-25",           isinstance(r["guessed_shift"],int) and 0<=r["guessed_shift"]<=25)
    test("confidence is high/medium/low",       r["confidence"] in ("high","medium","low"))
    test("short message → confidence = low",    r["confidence"] == "low")
    test("best_guess has shift and decoded",    "shift" in r["best_guess"] and "decoded" in r["best_guess"])
    test("best_guess shift is int",             isinstance(r["best_guess"]["shift"],int))
    test("best_guess decoded is str",           isinstance(r["best_guess"]["decoded"],str))
long_enc = "Gur dhvpx oebja sbk whzcf bire gur ynml qbt. " * 4
r2 = safe(frequency_analysis, long_enc)
if r2:
    test("long message → high or medium confidence", r2["confidence"] in ("high","medium"))
    test("long ROT13 → guessed_shift = 13",          r2["guessed_shift"] == 13)

print(f"\n{'='*46}")
print(f"  Results: {passed} passed, {failed} failed")
if failed==0 and passed>0: print("  All tests passed! Ready to open your Pull Request.")
elif passed==0:             print("  No tests ran — implement your function first.")
else:                       print("  Fix failing tests before opening your Pull Request.")
print(f"{'='*46}\n")
