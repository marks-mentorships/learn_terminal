# Learn Terminal

![learn-terminal cover: a terminal window running cd projects and ls, the title, and the 8 stages from setup to git and ssh](images/readme/readme_cover.png)

An interactive, rustlings-style course for learning the terminal. It starts at `cd` and `ls` and works up to aliases, PATH, Homebrew or apt, Git and SSH keys. It works on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash).

This is the course to take before learn_dbt, learn_airflow and learn_spark. Those courses expect you to be comfortable in a terminal.

## What you'll be able to do

- Move around your computer with `pwd`, `ls` and `cd`, using absolute and relative paths
- Create, copy, move, delete and read files, and redirect output with `>` and `>>`
- Search with `grep` and `find`, and chain commands with pipes `|`
- Make scripts executable with `chmod`, and understand `PATH` and "command not found"
- Customize your shell: `~/.zshrc` / `~/.bashrc`, `alias`, `export`, `source`
- Edit commands fast with keyboard shortcuts like Ctrl + R, Ctrl + W and Ctrl + A
- Install tools with Homebrew (Mac) or apt (WSL), set up VSCode's `code` command and uv
- Speed up daily work with zoxide, eza, lazygit and lzop
- Configure Git, create an SSH key, and connect to GitHub

## Before you start

You need a terminal before you can run the course. Follow the steps for your computer, in order. Type each command, then press **Enter**.

![Two paths from no terminal to terminal-learn: on Mac, open Terminal, run xcode-select --install, install uv, clone the repo. On Windows, open PowerShell as admin, run wsl --install, reboot, open Ubuntu, install uv, clone the repo. Both end at the same course.](images/readme/readme_setup.png)

### Mac

**1. Open Terminal.** Press **Cmd + Space**, type `Terminal`, press **Enter**.

**2. Install Apple's developer tools.** This gives you `git`. A pop-up appears. Click **Install** and wait for it to finish.

```bash
xcode-select --install
```

If it says the tools are already installed, that's fine. Go to step 3.

**3. Install uv.** uv is a Python tool that installs this course.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then **close Terminal and open it again** so it can find `uv`.

**4. Download and install the course.** It goes in your home folder.

```bash
cd ~
git clone https://github.com/marks-mentorships/learn_terminal.git
cd learn_terminal
uv venv
source .venv/bin/activate
uv pip install -e .
```

**5. Start.**

```bash
terminal-learn
```

### Windows (WSL)

WSL lets you run a real Linux (Ubuntu) inside Windows. Every command in this course runs in Ubuntu, not in PowerShell.

**1. Install WSL.** Click Start, type `PowerShell`, right-click it and choose **Run as administrator**. Then run:

```powershell
wsl --install
```

**2. Restart your computer** when it asks you to.

**3. Create your Linux user.** After the restart, Ubuntu opens by itself. If it doesn't, open **Ubuntu** from the Start menu. Pick a username and a password.

- The password doesn't show while you type. That's normal.
- Remember the password. You'll need it for `sudo` later.

**4. Install the tools.** Run these inside the Ubuntu window:

```bash
sudo apt update && sudo apt install -y git curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then **close Ubuntu and open it again** so it can find `uv`.

**5. Download and install the course.** It goes in your Linux home folder, **not** under `/mnt/c`. Files there are much faster for Linux tools.

```bash
cd ~
git clone https://github.com/marks-mentorships/learn_terminal.git
cd learn_terminal
uv venv
source .venv/bin/activate
uv pip install -e .
```

**6. Start.**

```bash
terminal-learn
```

> Tip: install **Windows Terminal** from the Microsoft Store. It's a nicer window for Ubuntu, with tabs. Stage 0 covers it.

### Coming back later

Each time you open a new terminal, start the course again:

```bash
cd ~/learn_terminal
source .venv/bin/activate
terminal-learn
```

The course remembers where you stopped.

To get the newest version of the course, update it and install it again. Your progress stays.

```bash
git pull
uv pip install -e .
```

## How it works

![Two terminal tabs side by side. In tab 1 the course window, you press l to read the lesson, v to check, n for next. In tab 2 you do the exercise. If the check fails, fix it in tab 2 and press v again. If it passes, press n.](images/readme/readme_loop.png)

The course runs in one terminal window. **Do the exercises in a second window or tab.** On Mac, press **Cmd + T**. In Windows Terminal, press **Ctrl + Shift + T**.

- **Lessons**: press `l` to open the lesson in your browser. Read it, then press `n`.
- **Exercises**: read the lesson with `l`. Do the task in your second terminal, then press `v` to check your work. Once it passes, press `n` to move on.
- **Your workspace**: practice files go in `playground/<exercise>/`. Delete or break anything in there. Press `x` to get a fresh copy.
- **Your answers**: some exercises ask you to write an answer into `answers/<exercise>.txt`.
- **Your computer**: stages 5–7 change your real setup (`~/.zshrc`, Homebrew, SSH keys). Each lesson tells you how to back up first.

### Keys

![Hand-drawn keycaps for l lesson, v verify, h hint, n next, p previous, c curriculum, x reset exercise, q quit, pressed in the course window.](images/readme/readme_keys.png)

| Key | Action |
| --- | --- |
| `l` | Open the lesson in your browser |
| `v` | Check your work |
| `h` | Show hints |
| `n` | Next item (an exercise must pass first) |
| `s` | Skip this exercise if you already know it. `list` marks it skipped until it passes |
| `p` | Previous item |
| `c` | Open the full curriculum in your browser |
| `x` | Reset this exercise's playground folder |
| `r` | Start over from the first item |
| `q` | Quit |

### Commands

```bash
terminal-learn                  # start the interactive course
terminal-learn list             # see every item and your progress
terminal-learn quiz             # take the quiz questions
terminal-learn reset-progress   # start over; keeps your playground files
terminal-learn reset            # start over AND wipe playground/ and answers/; asks first
terminal-learn doctor           # check that Python, uv and git are installed
terminal-learn certificate      # make your certificate once every exercise passes
terminal-learn lint             # for contributors: check the course files for mistakes
```

`reset` asks before it deletes anything. `terminal-learn reset --yes` skips the question. An exercise you skipped does not count for the certificate until it passes. To see a sample first, run `terminal-learn certificate --preview`.

`reset` never touches your home folder, your `~/.zshrc` or `~/.bashrc`, or your SSH keys.

## Study with an AI tutor

If you use an AI coding agent (Claude Code, Codex, Copilot, Cursor or Gemini CLI), the course has a tutor for it. Open the agent in the course folder and type:

```
tutor me
```

- The tutor asks a few questions to see what you already know. Then it teaches with one question at a time.
- Say `I'm stuck` when an exercise does not pass. The tutor checks your work with the course's own check and helps you find the mistake. It does not hand you the solution.
- Say `resume` next time. The tutor keeps your skill map in `tutor-state.md`, a private file that git ignores.
- Say `just tell me` if you want the answer to one question anyway.

You do not need an agent for the course. Everything works without one.

## Curriculum

| Stage | Topics |
| --- | --- |
| 0 Setup | What a terminal, a shell and a prompt are · Terminal.app (Mac) · Installing WSL (Windows) |
| 1 Navigate | `pwd` `ls` `cd` · absolute and relative paths · hidden files · command line shortcuts |
| 2 Files | `mkdir` `touch` `cp` `mv` `rm` · `cat` `less` `head` `tail` · `>` and `>>` |
| 3 Search & Pipes | `grep` · `find` · `wc` `sort` `uniq` and `\|` |
| 4 Permissions & Processes | `chmod` and running scripts · `which` and `PATH` · `ps` `kill` Ctrl-C |
| 5 Shell Config | `~/.zshrc` / `~/.bashrc` · `alias` · `export` · adding to `PATH` · `source` |
| 6 Tools | Homebrew (Mac) / apt (WSL) · Oh My Zsh · zoxide, eza, lazygit, lzop · terminal apps · VSCode `code` · WSL files · uv |
| 7 Git & SSH | `git config` · `ssh-keygen` · GitHub SSH · `gh auth login` · daily `gh` commands |

## Next course

Finished? The next course on the path is [learn_git_github](https://github.com/marks-mentorships/learn_git_github). It teaches Git and GitHub, the tools teams use to work on the same files.

Terms you forgot are in the [glossary](GLOSSARY.md).

## For contributors

- The commands and keys come from [learn_engine](https://github.com/marks-mentorships/learn_engine), the engine all our courses share. This repo holds the content, the checks in `verifier/shell.py` and the settings in `cli/main.py`.
- [CLAUDE.md](CLAUDE.md) is the authoring guide: files per item, item format, writing style.
- Lessons and exercise pages are written in Markdown. To regenerate the HTML: `uv run python build_lessons.py [file.md ...]`
- The full curriculum is in `curriculum.yaml`. Exercise checks are declared there under `shell_checks.rules`; see `verifier/shell.py`.
- Run the tests: `uv run pytest`. Check the course files: `uv run terminal-learn lint`
- Lesson drawings: the source of each one is a small JS file in `drawings/src/<stage>/<lesson>/`, rendered to `images/` with rough.js. To redraw: `cd drawings && npm ci && cd .. && uv run python drawings/render.py [file.js ...]`. This needs Google Chrome; set `CHROME=/path/to/chrome` if it isn't in the default Mac location.
