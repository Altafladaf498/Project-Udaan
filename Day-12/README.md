# Day 12 - Git Workflow and .gitignore

## What I practiced

- Working tree, staging area and commits
- Checking tracked and untracked files with `git status`
- Staging specific files and removing files from the staging area
- Comparing working and staged changes
- Viewing commit history and restoring files
- Pulling remote changes and pushing local commits
- Ignoring unnecessary files before pushing to GitHub

## Git commands

| Command | Purpose |
| --- | --- |
| `git status` | Check the current state of the repository |
| `git add <file>` | Stage a file |
| `git diff` | See unstaged changes |
| `git diff --cached` | See staged changes |
| `git restore --staged <file>` | Unstage a file without deleting its changes |
| `git restore <file>` | Discard unstaged changes to a tracked file |
| `git commit -m "message"` | Save a snapshot of staged changes |
| `git log --oneline -5` | View the latest five commits |
| `git pull --rebase origin main` | Integrate remote changes |
| `git push origin main` | Publish local commits |

## .gitignore

I added a [root .gitignore](../.gitignore) to keep local and generated files out of version control:

- `.venv/` - Python virtual environment
- `__pycache__/` - Python cache
- `.env` - environment variables and local secrets
- `output/` - generated output files

Files already tracked by Git are not automatically untracked by adding them to .gitignore.

## Key observations

- A commit contains the staged version of a file, not changes made after staging.
- Git commit saves changes locally; Git push sends commits to GitHub.
- Review changes before staging and avoid committing credentials or unnecessary files.
- If remote changes cause a conflict, resolve it before pushing.

## Next step

Continue with JSON data handling on Day 13.
