# Exercise: Your own virtual environment

## Goal

Make a virtual environment, turn it on, install one library in it, and run a small Python program with it. The program's output goes into `out.txt`.

## Before you start

Open a **second terminal tab**. Mac: **Cmd + T**. Windows: **Ctrl + Shift + T**, pick **Ubuntu**.

Step 5 downloads a very small library, so you need to be online. Everything stays inside `playground/uv_python`.

## Steps

**1. Enter the playground.**

```bash
cd ~/learn_terminal/playground/uv_python
pwd
cat hello.py
```

The path must end in `playground/uv_python`, because `uv venv` works on the folder you are in. `hello.py` is a small Python program. The line `import cowsay` says that it needs a library named `cowsay`.

**2. Make the environment.**

```bash
uv venv
ls -a
```

There is a new hidden folder: `.venv`.

**3. Turn it on.**

```bash
source .venv/bin/activate
which python
```

Your prompt now starts with `(uv_python)`. The path that `which` prints ends in `playground/uv_python/.venv/bin/python`.

**4. Run the program. It fails, and that is right.**

```bash
python hello.py
```

The last line says `ModuleNotFoundError: No module named 'cowsay'`. Your environment is new and has no libraries yet.

**5. Install the library.**

```bash
uv pip install cowsay
```

The last line starts with `+ cowsay`.

**6. Run it again, then save the output.**

```bash
python hello.py
python hello.py > out.txt
```

A cow says hello. The line under it, `I ran in:`, names the environment that ran the program. It is the one you made.

**7. Turn it off.**

```bash
deactivate
which python
```

`(uv_python)` is gone from your prompt, and `which` does not find the `python` in `.venv` any more.

**8.** Go back to the course window and press `v`.

## What the verifier checks

- A new terminal window finds the `uv` command.
- `playground/uv_python/.venv/pyvenv.cfg` exists. `uv venv` writes that file.
- `out.txt` holds the output of `hello.py`, and the program ran in `playground/uv_python/.venv`.

## If it fails

| What you see | Fix |
|--------------|-----|
| `command not found: python` | The environment is off. Run `source .venv/bin/activate`, then try again. |
| `no such file or directory: .venv/bin/activate` | You are in another folder, or `.venv` is not there yet. Do steps 1 and 2 again. |
| `A virtual environment already exists` | Type `n`. Then run `pwd`. In `playground/uv_python` you already did step 2, so go on with step 3. In any other folder, go back to step 1. |
| `No module named 'cowsay'` after step 5 | You installed it into another environment. Do steps 3 and 5 again. |
| `command not found: uv` | Open a new tab. Still missing? Run `ls ~/.local/bin` to see if uv is there, then `source ~/.zshrc` (Mac) or `source ~/.bashrc` (WSL). |
| `command not found: terminal-learn` | You replaced the environment of the course itself. Run `cd ~/learn_terminal`, `source .venv/bin/activate` and `uv pip install -e .`. Your progress is kept. |
| You want to start again | Run `deactivate`, then press `x` in the course window. It deletes `.venv` and `out.txt`. Start at step 1. |

## After you pass

Stage 6 is done. The README of the next course, **learn_git_github**, starts with the same three commands: `uv venv`, `source .venv/bin/activate` and `uv pip install`. So do the READMEs of **learn_dbt** and **learn_spark**.

Press `n` to continue. A short quiz comes next.
