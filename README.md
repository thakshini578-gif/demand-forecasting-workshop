# VS Code guide: the same Day 1 workflow on a new project
Tested by Thakshini
Same steps as the workshop (create repo, clone, venv, run, test, branch, 3 commits, pull request, merge, sync), done in VS Code.
Commands are the same as in the workshop. Windows differences are marked.

## 0. One-time setup
1. Install: Python 3.10+, Git, VS Code.
2. In VS Code install two extensions (Extensions icon, Ctrl+Shift+X): **Python** (Microsoft) and **GitHub Pull Requests** (GitHub).
3. Tell Git who you are (once per computer), in the VS Code terminal:
```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```
Open a terminal in VS Code: **Terminal > New Terminal** (Ctrl+`).

## A. Create the empty repository on GitHub
github.com > **New repository** > name it e.g. `my-forecasting-project`. Leave README, .gitignore and licence **unticked**. Copy the HTTPS address.

## B. Clone it
In the VS Code terminal, go to the folder where you keep work, then:
```
git clone https://github.com/<your-username>/my-forecasting-project.git
cd my-forecasting-project
```
Then **File > Open Folder** and pick `my-forecasting-project`. Click **Yes, I trust the authors**.

## C. Copy the template files in (without .git)
Extract `demand-forecasting-template.zip`. Copy everything INSIDE the extracted folder into your cloned folder
(select the contents, not the folder itself). Hidden files (`.gitignore`, `.vscode`) must come too.
Or in the terminal:
```
robocopy "C:\path\to\demand-forecasting-template" . /E        # Windows
cp -R /path/to/demand-forecasting-template/. .                # Mac/Linux
```
Check with `dir` (Mac/Linux `ls -a`): you must see `main.py`, `requirements.txt`, `.gitignore`, `src`, `tests`, `data`.

## D. Python environment, install, run, test
```
python -m venv venv
venv\Scripts\activate              # Windows   (Mac/Linux: source venv/bin/activate)
python -c "import sys; print(sys.prefix)"
pip install -r requirements.txt
python main.py
pytest -q
```
- If VS Code asks "We noticed a new environment", click **Yes**. Otherwise press Ctrl+Shift+P, type
  **Python: Select Interpreter**, and choose the one inside `venv`.
- Windows "running scripts is disabled": run `Set-ExecutionPolicy -Scope Process Bypass`, then activate again.
- Expect: `MAE / MSE / R2 / MAPE %` printed, `Pipeline completed successfully`, and `3 passed`.
- Run with the Run button (top right) or F5 (uses `.vscode/launch.json`). Tests also appear in the beaker icon (Testing panel).

## E. Check Git ignores the right things
```
git status
```
`venv/`, `models/*.pkl`, `logs/` must NOT be listed. If `venv/` appears, `.gitignore` was not copied.

## F. First commit and push
```
git add .
git commit -m "Initial commit"
git branch -M main
git push -u origin main
```
VS Code way: **Source Control** icon (Ctrl+Shift+G) > type a message > **Commit** > **Sync Changes**.
GitHub may open a browser to sign in. Refresh GitHub to see the files.

## G. Create a feature branch (never work on main)
```
git switch -c feature/my-small-commits
git branch
```
VS Code way: click the branch name at the bottom-left > **Create new branch...**.

## H. Make three small commits (one idea each)
Before each commit: `python main.py`, `pytest -q`, `git status`. Then:

| # | Change | Commit message |
|---|--------|----------------|
| 1 | Add a comment line at the top of `src/config/config.py` | `Add a comment explaining the config file` |
| 2 | Add `Tested by <your name>` at the end of `README.md` (create it if missing) | `Note who tested the pipeline in the README` |
| 3 | Add a comment at the top of `src/main.py` | `Add a comment to the pipeline entry point` |

```
git add src/config/config.py
git commit -m "Add a comment explaining the config file"
```
(repeat with the other file each time; do not use `git add .`). Check: `git log --oneline` shows 3 messages above "Initial commit".
VS Code way: in Source Control click **+** beside only that file, write the message, **Commit**.

## I. Push the branch
```
git push -u origin feature/my-small-commits
```
(VS Code: **Publish Branch**.)

## J. Open the pull request
On GitHub click **Compare & pull request**. Check: base `main`, compare `feature/my-small-commits`.
Title: `Add small documented commits`. Describe what changed, what you tested, and the result. Click **Create pull request**.
(VS Code: GitHub Pull Requests icon > **Create Pull Request**.)

## K. Review
**Files changed** tab > click the blue **+** on a line > write one kind, specific comment > **Add single comment**.

## L. Merge, clean up, sync
1. **Merge pull request** > **Confirm merge** > **Delete branch**.
2. Terminal:
```
git switch main
git pull
git log --oneline
git branch -d feature/my-small-commits
```

---
# Using your OWN dataset

1. Put your CSV in `data/raw/` (replace `sales.csv`) and a future-dates CSV in `data/inference/future_data.csv`
   (same columns as training, but without the target column).
2. Edit ONLY `src/config/config.py`:
   - `DATE_COL` the date column name
   - `TARGET_COL` the number to predict
   - `CATEGORICAL_COLS` text columns (store, product, city ...)
3. Run `python main.py` and `pytest -q`.

How this template differs from the workshop starter:
- Split is by **time** (the newest 20% of dates is the test set), not random.
- Column names live in config, not hard-coded.
- Adds a `month` feature and MAPE to the output.
- Encoders are saved per column as `models/<column>_le.pkl`.

Common fixes: `python not recognised` > reinstall Python and tick "Add to PATH" (or try `py`).
`No module named sklearn` > venv not active; activate then `pip install -r requirements.txt`.
`push rejected` > `git pull --rebase origin main`, then push again.
`Author identity unknown` > run the two `git config` lines in section 0.
