"""
=============================================================
  CAESAR CIPHER TOOLKIT  —  main.py  (Manager file — do not edit)
=============================================================
Student assignments in cipher.py:
  Student 1 (team leader) → encrypt()            branch: feature/encrypt
  Student 2               → decrypt()            branch: feature/decrypt
  Student 3               → brute_force()        branch: feature/brute-force
  Student 4               → frequency_analysis() branch: feature/frequency-analysis

Run:
  python main.py          interactive menu
  python main.py --demo   built-in demo of all four functions
=============================================================
"""
import sys
from cipher import encrypt, decrypt, brute_force, frequency_analysis

def print_header():
    print("\n" + "="*56)
    print("   CAESAR CIPHER TOOLKIT")
    print("   Encode it. Decode it. Crack it.")
    print("="*56 + "\n")

def print_encrypt_result(r):
    # main.py reads: r["original"], r["shift"], r["encoded"]
    print(f"\n  {'─'*50}\n   ENCRYPTED\n  {'─'*50}")
    print(f"   Original : {r['original']}")
    print(f"   Shift    : {r['shift']}")
    print(f"   Encoded  : {r['encoded']}\n  {'─'*50}\n")

def print_decrypt_result(r):
    # main.py reads: r["encoded"], r["shift"], r["decoded"]
    print(f"\n  {'─'*50}\n   DECRYPTED\n  {'─'*50}")
    print(f"   Encoded  : {r['encoded']}")
    print(f"   Shift    : {r['shift']}")
    print(f"   Decoded  : {r['decoded']}\n  {'─'*50}\n")

def print_brute_force_result(r):
    # main.py reads: r["encoded"], r["attempts"] — list of {shift, decoded}
    print(f"\n  {'─'*50}\n   BRUTE FORCE — ALL 25 SHIFTS\n  {'─'*50}")
    print(f"   Encoded: {r['encoded']}\n")
    print(f"   {'Shift':<8} Decoded\n   {'─'*44}")
    for a in r["attempts"]:
        print(f"   Shift {a['shift']:<3}  {a['decoded']}")
    print(f"\n   One line above should look like readable English.\n   That shift number is the secret key.\n")

def print_frequency_result(r):
    # main.py reads: r["encoded"], r["letter_counts"], r["most_common_letter"],
    #                r["guessed_shift"], r["confidence"], r["best_guess"]
    print(f"\n  {'─'*50}\n   FREQUENCY ANALYSIS\n  {'─'*50}")
    print(f"   Encoded: {r['encoded'][:60]}{'...' if len(r['encoded'])>60 else ''}\n")
    counts = r["letter_counts"]
    if counts:
        total = sum(counts.values())
        for letter, count in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            pct = count / total * 100
            print(f"   {letter}  {'█'*int(pct/2):<25} {count} ({pct:.1f}%)")
        print()
    print(f"   Most common letter : {r['most_common_letter']}")
    print(f"   Expected (English) : E")
    print(f"   Guessed shift      : {r['guessed_shift']}")
    print(f"   Confidence         : {r['confidence'].upper()}")
    print(f"\n   Best guess: \"{r['best_guess']['decoded']}\"")
    if r["confidence"] == "low":
        print(f"\n   NOTE: Low confidence. Message may be too short.")
        print(f"   Run brute force to verify.")
    print(f"  {'─'*50}\n")

def show_menu():
    print("  Choose an operation:\n")
    print("  1)  Encrypt   2)  Decrypt   3)  Brute force")
    print("  4)  Frequency analysis      5)  Full pipeline")
    print("  0)  Quit\n")
    return input("  Enter choice: ").strip()

def get_msg(prompt="  Enter message: "):
    while True:
        m = input(prompt).strip()
        if m: return m
        print("  Cannot be empty.\n")

def get_shift():
    while True:
        r = input("  Enter shift (1-25): ").strip()
        if r.isdigit() and 1 <= int(r) <= 25: return int(r)
        print("  Enter a number 1-25.\n")

def run_demo():
    print("\n  === DEMO MODE ===\n")
    msg = "The quick brown fox jumps over the lazy dog"; shift = 13
    long_msg = ("To be or not to be that is the question whether tis nobler "
                "in the mind to suffer the slings and arrows of outrageous fortune "
                "or to take arms against a sea of troubles and by opposing end them") * 2
    print(f"  Message: \"{msg}\"  |  Shift: {shift}\n")
    enc = encrypt(msg, shift)
    print("STEP 1 — Encrypt:"); print_encrypt_result(enc)
    dec = decrypt(enc["encoded"], shift)
    print("STEP 2 — Decrypt with correct shift:"); print_decrypt_result(dec)
    bf = brute_force(enc["encoded"])
    print("STEP 3 — Brute force (no key needed):"); print_brute_force_result(bf)
    long_enc = encrypt(long_msg, shift)["encoded"]
    fa = frequency_analysis(long_enc)
    print("STEP 4 — Frequency analysis on long message:"); print_frequency_result(fa)
    print("  Frequency analysis cracked it!\n" if fa["best_guess"]["decoded"].lower() == long_msg.lower()
          else "  Frequency analysis missed — try longer message.\n")

if __name__ == "__main__":
    args = sys.argv[1:]
    print_header()
    if "--demo" in args:
        run_demo()
    else:
        while True:
            c = show_menu()
            if c == "0": print("\n  Goodbye!\n"); break
            elif c == "1": print_encrypt_result(encrypt(get_msg("  Message to encrypt: "), get_shift()))
            elif c == "2": print_decrypt_result(decrypt(get_msg("  Encoded message: "), get_shift()))
            elif c == "3": print_brute_force_result(brute_force(get_msg("  Encoded message to crack: ")))
            elif c == "4": print_frequency_result(frequency_analysis(get_msg("  Encoded message to crack: ")))
            elif c == "5":
                msg = get_msg("  Message to encode: "); shift = get_shift()
                enc = encrypt(msg, shift); print_encrypt_result(enc)
                print_frequency_result(frequency_analysis(enc["encoded"]))
                print_brute_force_result(brute_force(enc["encoded"]))
            else: print("\n  Invalid. Enter 0-5.\n")
