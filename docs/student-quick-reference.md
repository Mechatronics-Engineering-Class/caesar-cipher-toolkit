# Student Quick Reference Card

## Your 5-step workflow every time
```
1.  git checkout -b feature/YOUR-BRANCH
2.  Edit cipher.py — write your function, delete the raise line
3.  python tests/test_cipher.py    ← all YOUR tests must pass
4.  git add cipher.py
    git commit -m "Add your_function() — brief description"
    git push origin feature/YOUR-BRANCH
5.  Open Pull Request on GitHub → fill template → submit
```

## Alphabet positions
```
A=0  B=1  C=2  D=3  E=4  F=5  G=6  H=7  I=8  J=9  K=10 L=11 M=12
N=13 O=14 P=15 Q=16 R=17 S=18 T=19 U=20 V=21 W=22 X=23 Y=24 Z=25
```

## Shifting one letter — copy this pattern
```python
if char.isalpha():
    pos     = ord(char.upper()) - ord('A')   # letter → 0-25
    new_pos = (pos + shift) % 26             # shift forward
    # or for decrypting:
    new_pos = (pos - shift) % 26             # shift backward
    new_char = chr(new_pos + ord('A'))        # 0-25 → letter
    if char.islower():
        new_char = new_char.lower()          # restore case
else:
    new_char = char                          # not a letter — keep as is
```

## Counting letters (Student 4 only)
```python
counts = {}
for char in encoded.upper():
    if char.isalpha():
        counts[char] = counts.get(char, 0) + 1
most_common = max(counts, key=counts.get)
```

## Building a list of dicts (Student 3 only)
```python
attempts = []
for shift in range(1, 26):    # 1, 2, 3 ... 25
    decoded = ...
    attempts.append({"shift": shift, "decoded": decoded})
```

## Git cheat sheet
```bash
git status                            # what changed?
git add cipher.py                     # stage your file
git commit -m "your message"          # save checkpoint
git push origin feature/YOUR-BRANCH  # send to GitHub
git branch                            # which branch am I on?
git reset HEAD~1                      # undo last commit (keeps code)
git checkout -- cipher.py            # discard changes (careful!)
```
