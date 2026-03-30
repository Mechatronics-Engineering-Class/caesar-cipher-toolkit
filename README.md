# Caesar Cipher Toolkit

> A collaborative Python project for 4 students learning Git branches and Pull Requests.
> Each student writes one function, merges it back using a Pull Request.

---

## What It Does

Julius Caesar shifted each letter forward a fixed number of positions to hide messages.
Your team builds a toolkit to encode, decode, and crack these ciphers.

```
Plain:   Hello World
Shift:   3
Encoded: Khoor Zruog

A→D  B→E  C→F ... X→A  Y→B  Z→C
```

---

## Student Assignments

| Student | Function | Branch |
|---------|----------|--------|
| Team leader (Student 1) | `encrypt()` | `feature/encrypt` |
| Student 2 | `decrypt()` | `feature/decrypt` |
| Student 3 | `brute_force()` | `feature/brute-force` |
| Student 4 | `frequency_analysis()` | `feature/frequency-analysis` |

---

## How This Repo Works — The Big Picture

```
TEACHER'S REPO (source — nobody pushes here after setup)
github.com/TEACHER/caesar-cipher-toolkit
          |
          |  Team leader FORKS it to their own GitHub account
          v
TEAM LEADER'S REPO (everyone on the team works here)
github.com/STUDENT1/caesar-cipher-toolkit
          |
          |-- Student 1 clones → writes encrypt()            → pushes → opens PR
          |-- Student 2 clones → writes decrypt()            → pushes → opens PR
          |-- Student 3 clones → writes brute_force()        → pushes → opens PR
          └-- Student 4 clones → writes frequency_analysis() → pushes → opens PR
                    |
                    Team leader reviews each PR and merges to main
```

---

## Step-by-Step Git Workflow

### Teacher — once before class

**Step 1 — Run the setup script**
```bash
bash create-caesar-cipher-toolkit.sh
```
Creates the repo on your GitHub. Your repo is the source — students never push to it.

**Step 2 — Post your repo URL where students can find it**
```
https://github.com/TEACHER_USERNAME/caesar-cipher-toolkit
```

---

### Team Leader (Student 1) — once for the whole team

**Step 1 — Fork the teacher's repo**

WHY: Forking makes a full copy of the teacher's repo in YOUR GitHub account.
Your whole team works in this copy. The teacher's original stays untouched
and can be reused for the next class. This is exactly how open-source
contributors work — they fork a project, make changes, and send a Pull Request back.

- Go to the teacher's repo on GitHub
- Click **Fork** (top right corner of the page)
- Click **Create fork**
- You now have: `https://github.com/YOUR_USERNAME/caesar-cipher-toolkit`

**Step 2 — Add your teammates as collaborators**

WHY: GitHub repos are private by default — only the owner can push.
Adding collaborators gives your teammates write permission so they
can push their branches to your repo.

- Go to YOUR forked repo → **Settings** → **Collaborators** → **Add people**
- Enter each teammate's GitHub username → **Add**
- Each teammate: check email → click **Accept invitation**

**Step 3 — Share YOUR repo URL with your team**

WHY: Everyone needs to clone from YOUR repo, not the teacher's.
Cloning from the wrong URL means they can't push their work back.

Post this in your group chat before anyone clones anything:
```
https://github.com/YOUR_USERNAME/caesar-cipher-toolkit
```

**Step 4 — Clone your fork to your laptop**

WHY: Cloning downloads the repo from GitHub to your computer.
You need a local copy to edit files and run Python.

```bash
git clone https://github.com/YOUR_USERNAME/caesar-cipher-toolkit.git
cd caesar-cipher-toolkit
```

**Step 5 — Create your feature branch**

WHY: A branch is your own private workspace inside the repo.
While you work on your branch, you cannot accidentally break
main or interfere with your teammates' branches. Every professional
development team uses branches — you never commit directly to main.

```bash
git checkout -b feature/encrypt
```

**Step 6 — Confirm you are on your branch (safety check)**

WHY: This is a 2-second check that saves a lot of trouble.
If you accidentally commit to main instead of your branch,
it creates a mess that is annoying to clean up.

```bash
git branch
# Output should show:  * feature/encrypt
# The * means you are currently on this branch
```

**Step 7 — Write your function**

WHY: This is where the actual programming happens!
Your function in cipher.py is your contribution to the team project.
Read the docstring carefully — it tells you exactly what to write
and shows you a concrete example of the return value.

```bash
code cipher.py
```
Find `encrypt()`, read the whole docstring, delete the `raise` line, write your code.

**Step 8 — Test your function**

WHY: Tests tell you if your code is correct BEFORE your teammates see it.
A PR with failing tests wastes the team leader's review time.
Run tests early and often while writing — not just at the end.

```bash
python tests/test_cipher.py
```
All tests for YOUR function must show [PASS].

**Step 9 — Run the full program**

WHY: Passing your isolated tests is not enough. You need to confirm
your function works correctly when main.py calls it alongside
the other functions. This catches issues that unit tests miss.

```bash
python main.py
```
Choose menu option 1 and test your encrypt function end to end.

**Step 10 — Stage your file**

WHY: Git tracks changes but does not automatically include them in
a commit. Staging is you telling git "include this file in my next commit."
Only stage cipher.py — never stage files you did not intentionally change.

```bash
git add cipher.py
git status    # cipher.py should appear in green under "Changes to be committed"
```

**Step 11 — Commit your staged changes**

WHY: A commit is a permanent snapshot saved in the repo history.
Every commit has a message — write it in present tense, describe
what your code does. Good commit messages help teammates understand
your changes without reading all the code.

```bash
git commit -m "Add encrypt() — shifts letters forward with case preservation and wrap-around"
```

**Step 12 — Push your branch to GitHub**

WHY: Your commit only exists on your laptop right now — it is invisible
to the rest of the team. Pushing uploads your branch to the team leader's
GitHub repo so it appears there and can be reviewed.

```bash
git push origin feature/encrypt
```

**Step 13 — Open a Pull Request on GitHub**

WHY: A Pull Request is a formal request for your code to be reviewed
and merged into main. It shows the team leader exactly what you changed,
lets them leave comments on specific lines, and creates a permanent
record of what was merged and why. This is the core workflow used by
every software company in the world.

- Go to the TEAM LEADER's repo on GitHub in your browser
- You will see a yellow banner: **"feature/encrypt had recent pushes"**
- Click **Compare & pull request**
- Fill in the PR template (describe what you did and confirm your tests pass)
- Click **Create pull request**

---

### Students 2, 3, and 4

Follow the same Steps 4–13 above using your own branch name:

```bash
git checkout -b feature/decrypt             # Student 2
git checkout -b feature/brute-force         # Student 3
git checkout -b feature/frequency-analysis  # Student 4
```

Only edit YOUR function in cipher.py.
Never edit main.py. Never edit another student's function.

---

### Team Leader — reviewing and merging Pull Requests

WHY: As team leader you are the gatekeeper. Before merging you verify
the code is correct, readable, and follows the return format that main.py
depends on. This mirrors the role of a tech lead or senior developer.

**When a PR arrives:**
1. Go to your repo → **Pull requests** tab → click the PR
2. Click **Files changed** to read the code
3. If something is wrong: click the **+** next to a line to leave a comment
4. Student fixes the issue and pushes again — the PR updates automatically
5. When satisfied: **Merge pull request** → **Confirm merge**

**After all 4 PRs are merged:**

WHY: Merging on GitHub updates the online repo but not your laptop.
You need to pull those changes down to get the complete working program.

```bash
git checkout main
git pull origin main
python main.py --demo     # runs the full finished program
```

---

## Running the Program

```bash
python main.py          # interactive menu
python main.py --demo   # built-in demo showing all 4 functions
```

---

## If Something Goes Wrong

```bash
git status              # what files did I change?
git branch              # which branch am I on?
git log --oneline       # what commits have I made?
git reset HEAD~1        # undo last commit (your code changes are kept)
git checkout -- cipher.py   # WARNING: throws away ALL changes to this file
```
