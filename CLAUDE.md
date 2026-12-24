# learn_terminal: authoring guide

An interactive, rustlings-style CLI course for the terminal (`terminal-learn`). It runs on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash). Learners start from zero. The next course is [learn_git_github](https://github.com/marks-mentorships/learn_git_github).

The CLI comes from the shared engine, [learn_engine](https://github.com/marks-mentorships/learn_engine), a git dependency pinned to a tag. This repo holds only the content, its own verifier (`verifier/shell.py`) and the settings in `cli/main.py`. Words are defined in [GLOSSARY.md](GLOSSARY.md). The course clone lives at `~/learn_terminal`. Learners do exercises in a second terminal tab inside `playground/<id>/`.

## The engine

Lessons, keys, quizzes, progress, `reset`, `lint`, `doctor` and `certificate` live in learn_engine, so fix or change them there, not here. `run()` in `cli/main.py` passes this course's settings; the engine README explains each one. `requires:` at the top of `curriculum.yaml` is what `doctor` checks.

To move to a new engine version:

1. Change the tag in `pyproject.toml`: `learn-engine @ git+https://github.com/marks-mentorships/learn_engine@v0.1.2`.
2. Run `uv lock` and `uv sync`.
3. Run `uv run pytest` and `uv run terminal-learn lint`.
4. Commit `pyproject.toml` and `uv.lock` together.

## Files for one item

| What | Path |
|---|---|
| Lesson page | `lessons/stageN/<id>.md` (every item has one) |
| Exercise page | `exercises/stageN/<id>.md` (exercises only) |
| Hints | `hints/stageN/<id>.md`: exactly 3 `## Hint N` sections. Hint 3 gives the commands. |
| Seed | `seed/<id>/`: starting files, copied to `playground/<id>/` (only exercises that need files) |
| Reference solution | `tests/solutions/<id>.sh` (exercises that can be checked offline) |
| Quiz | `quiz/stageN.yaml` (`quiz/stageN_mac.yaml` or `quiz/stageN_wsl.yaml` for a `platform:` item) |
| Drawings | `drawings/src/stageN/<id>/NN_name.js`, rendered to `images/stageN/<id>/NN_name.png` |

After writing Markdown, build the HTML: `uv run python build_lessons.py lessons/stageN/<id>.md exercises/stageN/<id>.md`. Commit both. Never edit `.html` by hand.

## Item format (`curriculum.yaml`)

Items run in file order. IDs are descriptive, with no number prefix.

```yaml
- id: my_lesson            # also the name of its hints, seed, playground and answer file
  title: "My lesson"
  type: lesson             # lesson | exercise
  file: lessons/stage1/my_lesson.html

- id: my_exercise
  title: "My exercise"
  type: exercise
  platform: mac            # optional: mac | wsl. Leave it out to show the item everywhere.
  lesson:   lessons/stage1/my_exercise.html
  exercise: exercises/stage1/my_exercise.html
  hints:    hints/stage1/my_exercise.md
  verifier: shell
  quiz: quiz/stage1.yaml   # on one item per stage; see Quizzes for Mac-only and WSL-only questions
  shell_checks:
    rules:
      - {type: path_exists, path: playground/my_exercise/out.txt, kind: file, message: "Run touch out.txt"}
```

### Check rules

The handlers are in `verifier/shell.py`. Relative paths start at the course root and `~` is expanded.

| Type | Fields | Passes when |
|---|---|---|
| `path_exists` | `path`, `kind` (`file` default, or `dir`) | the file or folder exists |
| `path_absent` | `path`, or a pattern such as `playground/my_exercise/**/*.tmp` | nothing exists at the path, or nothing matches the pattern (it looks in hidden folders too) |
| `file_contains` | `path`, `pattern` | the multi-line regex matches the file |
| `file_mode` | `path`, `mode` | the permission bits equal the mode, such as `"755"` |
| `answer_equals` | `expected` | `answers/<id>.txt` equals the value |
| `shell_output` | `cmd`, `expect` | the regex matches the output of `cmd` in the learner's login shell |
| `command_exists` | `command` | the command is on the learner's PATH |

- Every rule has a `message` that says the fix in one sentence. A failed check prints what it found first (`answers/<id>.txt not found`, or what the answer file says), then the message.
- Check the end state, not the commands. Learners may get there another way.
- A playground exercise must fail on a fresh seed.
- Keep regexes anchored so a check cannot pass by accident.

## Writing style

Read `lessons/stage7/git_config.md`, `exercises/stage7/git_config.md` and `hints/stage7/git_config.md` first and match them.

- Short, plain sentences. Active voice. One idea per sentence. Bold a term the first time you define it, and add it to `GLOSSARY.md`.
- Show the command, then say what each part does. Show real output in code blocks.
- Where Mac and WSL differ, write both, as `**Mac:** ...` and `**WSL:** ...`.
- No filler words and no hype.

**Lesson page:** `# Title`, short `##` sections, drawings next to the text they explain (usually 5), `## Common mistakes`, and a last line that tells the learner to press `n`.

**Exercise page:** `# Exercise: ...`, then `## Goal`, `## Before you start`, `## Steps` (numbered, last step "Go back to the course window and press `v`."), `## What the verifier checks`, `## If it fails` (a table: What you see | Fix) and `## After you pass`.

**Safety:** stages 5 to 7 change the learner's real setup (`~/.zshrc`, installed tools, SSH keys). Say so on the page and show how to back up first.

## Quizzes

One file per stage, attached to one item of the stage. Copy the format of `quiz/stage7.yaml`.

A question about a Mac-only or WSL-only item goes in `quiz/stageN_mac.yaml` or `quiz/stageN_wsl.yaml`, attached to an item with that `platform:`. The other platform then never sees it. A test checks this.

- `multiple_choice` with four options `a` to `d`, an `explanation`, and a `related_item` that names an item id.
- The correct option is not the longest one. Spread correct answers across `a`, `b`, `c` and `d`.
- Wrong options must be clearly wrong, not just less common ways that also work.
- The engine shuffles the options each learner sees. In an `explanation`, write "option b" for the option with key `b`; the engine changes it to the letter shown. Never write "(b)", "the first option" or "all of the above".

## Drawings

One JS file per drawing. The first line is `// size: 2000x800` (width x height), the second says what the reader should understand. Helpers come from `drawings/helpers.js`; end every drawing with `signature();`.

```bash
cd drawings && npm ci && cd ..      # once; also needs Google Chrome
uv run python drawings/render.py drawings/src/stageN/<id>/01_name.js
```

Open every PNG and check that no text is cut off or overlaps. Link it as `![what the picture shows](../../images/stageN/<id>/01_name.png)`.

## Tests

```bash
uv run pytest                                              # everything
uv run pytest tests/test_engine_smoke.py -k "grep or alias"
uv run terminal-learn lint                                 # curriculum.yaml, files and quizzes agree
```

`tests/test_engine_smoke.py` loads the course through learn_engine. For each offline exercise it checks three things: the checks fail on the fresh seed, `tests/solutions/<id>.sh` exits 0, and the checks then pass. It uses a temp course folder, a temp HOME and bash, so your own rc file, Git config and SSH keys are never touched. Exercises that need GitHub or an installed app are in its `LIVE` list with the reason, and are skipped. `uv_python` does run: it needs the internet, because it installs one small library.

A solution script runs from the course root. Get the answer from the seeded files, as a learner would; do not write the expected value into the script. For the rc file, use `"$HOME/.$(basename "$SHELL")rc"`.

CI (`.github/workflows/ci.yml`) runs all of `tests/` and the lint.
