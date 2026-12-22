# learn_terminal: authoring guide

An interactive, rustlings-style CLI course for the terminal (`terminal-learn`). It runs on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash). Learners start from zero. The next course is [learn_git_github](https://github.com/marks-mentorships/learn_git_github).

The course clone lives at `~/learn_terminal`. Learners do exercises in a second terminal tab inside `playground/<id>/`. The engine (`cli/`, `quiz/*.py`) is shared with the other courses: do not change it for one lesson.

## Files for one item

| What | Path |
|---|---|
| Lesson page | `lessons/stageN/<id>.md` (every item has one) |
| Exercise page | `exercises/stageN/<id>.md` (exercises only) |
| Hints | `hints/stageN/<id>.md`: exactly 3 `## Hint N` sections. Hint 3 gives the commands. |
| Seed | `seed/<id>/`: starting files, copied to `playground/<id>/` (only exercises that need files) |
| Quiz | `quiz/stageN.yaml` |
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
  quiz: quiz/stage1.yaml   # only on one item per stage
  shell_checks:
    rules:
      - {type: path_exists, path: playground/my_exercise/out.txt, kind: file, message: "Run touch out.txt"}
```

### Check rules

The handlers are in `verifier/shell.py`. Relative paths start at the course root and `~` is expanded.

| Type | Fields | Passes when |
|---|---|---|
| `path_exists` | `path`, `kind` (`file` default, or `dir`) | the file or folder exists |
| `path_absent` | `path` | nothing exists at the path |
| `file_contains` | `path`, `pattern` | the multi-line regex matches the file |
| `file_mode` | `path`, `mode` | the permission bits equal the mode, such as `"755"` |
| `answer_equals` | `expected` | `answers/<id>.txt` equals the value |
| `shell_output` | `cmd`, `expect` | the regex matches the output of `cmd` in the learner's login shell |
| `command_exists` | `command` | the command is on the learner's PATH |

- Every rule has a `message` that says the fix in one sentence.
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

One file per stage, attached to one item only, or the quiz runs twice. Copy the format of `quiz/stage7.yaml`.

- `multiple_choice` with four options `a` to `d`, an `explanation`, and a `related_item` that names an item id.
- The correct option is not the longest one. Spread correct answers across `a`, `b`, `c` and `d`.
- Wrong options must be clearly wrong, not just less common ways that also work.
- Do not refer to an option by its letter in an explanation.

## Drawings

One JS file per drawing. The first line is `// size: 2000x800` (width x height), the second says what the reader should understand. Helpers come from `drawings/helpers.js`; end every drawing with `signature();`.

```bash
cd drawings && npm ci && cd ..      # once; also needs Google Chrome
uv run python drawings/render.py drawings/src/stageN/<id>/01_name.js
```

Open every PNG and check that no text is cut off or overlaps. Link it as `![what the picture shows](../../images/stageN/<id>/01_name.png)`.

## Tests

```bash
uv run pytest
```
