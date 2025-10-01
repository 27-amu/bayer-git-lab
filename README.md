# Bayer Git/GitHub Practical Lab

A hands-on lab to practice day‑to‑day Git/GitHub workflow (branches → commits → PRs → conflicts → CI).  
Technologies inside are minimal Python so the CI can run on GitHub Actions, but the Git flow applies to any stack (Flask, Node, Frappe, etc.).

---

## Prereqs
- Git installed (`git --version`)
- Python 3.10+ (3.11 recommended)
- VS Code
- GitHub account (and optionally GitHub CLI `gh`)

## 0) Local setup
```bash
git init
git add -A
git commit -m "chore: bootstrap lab"
# Create a GitHub repo (via website or gh CLI)
# gh repo create bayer-git-lab --public --source=. --remote=origin --push
# If you created remote via website:
git remote add origin <your-github-repo-url>
git push -u origin main
```
> If `main` doesn't exist yet, run: `git branch -M main` before pushing.

## 1) Feature-branch workflow
1. Create a branch:
   ```bash
   git switch -c feat/fringe-calculation
   ```
2. Open `app/calc.py` and complete/modify the `fringe()` function if needed.
3. Run tests locally:
   ```bash
   python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   pytest -q
   flake8 app tests
   ```
4. Commit & push:
   ```bash
   git add -A
   git commit -m "feat(calc): implement fringe calculator with rounding"
   git push -u origin feat/fringe-calculation
   ```
5. Open a Pull Request on GitHub (a PR template is provided). CI must pass.

## 2) Keeping up to date (rebase flow)
Before merging your PR:
```bash
git fetch origin
git rebase origin/main
# Resolve conflicts in VS Code → stage →
git rebase --continue
git push --force-with-lease
```

## 3) Intentional conflict exercise (5–10 min)
Create **two** branches that change the **same line** differently.

```bash
# Branch A
git switch -c feat/discount-rounding
echo "# A: change behavior" >> NOTES.md
# Edit `fringe()` to round to 0 decimals (int)  --> clearly different behavior
git add -A && git commit -m "feat(calc): round to integer"
git push -u origin feat/discount-rounding
# Merge Branch A on GitHub (Squash & merge)

# Branch B
git switch -c feat/discount-precision origin/main
# Edit `fringe()` to round to 2 decimals and add a new param precision=2
git add -A && git commit -m "feat(calc): add precision param, round to 2 dp"
git push -u origin feat/discount-precision
# Rebase B to trigger conflict
git fetch origin
git rebase origin/main   # expect conflict in calc.py
# Resolve in VS Code → keep the preferred version → tests pass
git add -A && git rebase --continue
git push --force-with-lease
```

## 4) Merge vs. Rebase
- **Rebase** keeps history linear; great for small feature branches.
- **Merge** preserves the branch graph; friendlier for beginners on long‑running branches.

Try the same update using `git merge origin/main` to see the difference in history (`git log --oneline --graph`).

## 5) Stash & revert quick wins
```bash
git stash               # save WIP
git stash pop           # restore later
git revert <sha>        # safe “undo” on shared branches
```

## 6) Release tag (optional)
```bash
git tag -a v0.1.0 -m "first lab tag"
git push origin v0.1.0
```

---

## Files included
- `app/calc.py` – toy function used by tests
- `tests/test_calc.py` – minimal pytest suite
- `.github/workflows/ci.yml` – CI for lint + tests
- `.github/pull_request_template.md` – prompts for good PRs
- `CODEOWNERS` – example owners to auto‑request reviews
- `.gitignore` – Python & common artifacts

> Tip: update `CODEOWNERS` with real GitHub handles (e.g., `@org/data-team`).

## Optional: Git quality-of-life
```bash
git config --global rerere.enabled true          # remembers conflict resolutions
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --global alias.lg "log --oneline --graph --decorate --all -n 30"
```

Happy shipping!
