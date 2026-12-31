# Course card: Learn Terminal

The terminal on Mac (zsh) and on Windows through WSL (bash), for learners who start from zero. The learner types commands in a second terminal tab. The course checks the end state: files in `playground/<id>/`, an answer in `answers/<id>.txt`, or the learner's real shell setup.

- **Command:** `terminal-learn`, installed in the course's `.venv`. From your shell, run it as `.venv/bin/terminal-learn`. If `.venv` is missing, the learner has not installed the course yet: send them to "Before you start" in `README.md`.
- **Stages and place:** `.venv/bin/terminal-learn list`. `>>` marks the item the course is on. Its id is the first line of `progress.txt` after the warning (no file yet: the first item).
- **Files of an item:** exercise page `exercises/stageN/<id>.md`, with the task under `## Goal`. Hints `hints/stageN/<id>.md`. Lesson pages `lessons/stageN/<id>.md` (not the `.html`). The learner's work is in `playground/<id>/` (built when the course screen shows the item) and in `answers/<id>.txt`.
- **The page gives the commands:** every exercise page lists them under `## Steps`. So ask the learner what a step will print before they type it, and why it printed that after.
- **Check:** `.venv/bin/terminal-learn verify`. It checks only the item the course is on. It exits with 0 on a fail too: read the `PASS` and `FAIL` lines. A pass is saved in the learner's progress. From Stage 5 the check reads the learner's real setup through their login shell; `github_ssh` and `gh_auth` also need GitHub and the internet.
- **See what the learner did:** you cannot see their terminal tab. Ask them to paste the command and what it printed. Look, with `ls` and `cat` only, in `playground/<id>/` and `answers/<id>.txt`. Do not read a secret word from the playground out to them.
- **Never do the work for them:** run no exercise command yourself. Never change `playground/`, `answers/`, their `~/.zshrc` or `~/.bashrc`, their Git config or `~/.ssh/`, and install nothing.
- **Must be running:** nothing.
- **Move to another item:** the learner types `terminal-learn --go <number from list>` in the course tab. Do not run it yourself: it opens the course screen. A jump is safe in Stages 1 to 4. From Stage 5 the exercises change the learner's real setup, and `github_ssh` needs the key from `ssh_keygen`: go in order there.
- **Skill map:** Stages 1 to 7 from `list`, one line each. Stage 0 is setup, with lessons only: leave it out.
- **Closed, never open:** `tests/` (the solutions are in `tests/solutions/`), `seed/` (the untouched playground files), `curriculum.yaml` (it holds the expected answers), and the `answer` and `explanation` lines in `quiz/`.
- **Your eyes only, never show or reword:** `hints/` (Hint 3 gives the commands) and the quiz prompts. Read prompts only with `grep "prompt:" quiz/stageN.yaml`, and change the details when you use one.
- **Open:** `README.md`, `GLOSSARY.md`, `lessons/`, `exercises/`, `playground/`, `answers/`.
