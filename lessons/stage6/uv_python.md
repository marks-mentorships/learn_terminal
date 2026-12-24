# uv: Python without the pain

## What is uv?

**Python** is the language used by learn_dbt, learn_airflow and learn_spark. Installing the right Python, and keeping each project's libraries apart, is where many beginners get stuck.

**uv** is one fast tool that does all of it:

| Command | What it does |
|---------|--------------|
| `uv --version` | Shows it is installed |
| `uv python install` | Downloads a Python for you. No system changes, no `sudo` |
| `uv venv` | Makes a virtual environment: a private folder of libraries for one project |
| `uv pip install requests` | Installs a Python library into that environment |

![uv in the middle with three arms: uv python install gives you a Python, uv venv makes a .venv folder, and uv pip install requests adds libraries. None of it needs sudo.](../../images/stage6/uv_python/01_uv_does_all.png)

You already used it. If you followed the README to set up this course, you typed these three lines:

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
```

The READMEs of the next courses, **learn_git_github**, **learn_dbt** and **learn_spark**, start with these lines too. learn_dbt adds `--python 3.12` to the first one, to pick the version of Python. **learn_airflow** uses `uv sync`, which makes the environment for you. This lesson explains what each line does.

## One environment per project

A **library** is code that somebody else wrote and that your program uses. Two projects often need different versions of the same library. If they share one folder of libraries, one of them breaks.

So each project gets its own **virtual environment**: a folder named `.venv` inside the project. It holds a Python and the libraries of that project. Other projects do not see it.

![Two project folders, learn_dbt and learn_airflow, each with its own .venv folder holding different libraries: dbt-core in one and apache-airflow in the other.](../../images/stage6/uv_python/02_venv_per_project.png)

## Make it: `uv venv`

Go into the project folder first. Then:

```bash
$ uv venv
Using CPython 3.14.7
Creating virtual environment at: .venv
Activate with: source .venv/bin/activate
```

The name `.venv` starts with a dot, so only `ls -a` shows the folder. The last line of the output is your next command.

## Turn it on: `source .venv/bin/activate`

Turning an environment on is called **activating** it:

```bash
$ source .venv/bin/activate
(uv_python) $ which python
/Users/sam/learn_terminal/playground/uv_python/.venv/bin/python
```

You know both parts of this command already:

- `source` (stage 5) runs the lines of a file in the window you are in.
- The file `activate` puts the folder `.venv/bin` at the front of your `PATH` (stage 4).

The shell searches `PATH` from left to right, and the first match wins. So `python` is now the one in `.venv`.

![PATH before and after. Before, it starts with /usr/local/bin and /usr/bin. After source .venv/bin/activate, the folder .venv/bin comes first, so python is found there.](../../images/stage6/uv_python/06_activate.png)

The prompt changes too. `(uv_python)` is the name of the project folder. It tells you which environment is on.

`source` changes only the window you type it in. A new tab starts with the environment off. That is why you type `source .venv/bin/activate` again each time you come back to a project.

## Add a library: `uv pip install`

```bash
(uv_python) $ uv pip install cowsay
 + cowsay==6.1
```

The library goes into `.venv` and nowhere else. If you forget this step, your program stops with this error:

```
ModuleNotFoundError: No module named 'cowsay'
```

Read it as: "the Python you are using does not have this library". Check that the right environment is on, then install the library.

In `uv pip install -e .`, the dot is the folder you are in. It installs the project in that folder, with every library it needs.

## Turn it off: `deactivate`

```bash
(uv_python) $ deactivate
$
```

`PATH` is back to what it was. The `.venv` folder stays, ready for the next time.

## How uv got on your computer

The official command from [docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/), the same on Mac and WSL:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

How to read it: `curl` downloads the script (`-LsSf` means: follow redirects, stay quiet, fail loudly). The `|` pipe feeds it straight into `sh`, which runs it.

![The command curl -LsSf with the astral.sh URL piped into sh. curl downloads the script as text, the pipe feeds it to sh, and sh runs it. Only use a URL from the official site.](../../images/stage6/uv_python/03_curl_pipe.png)

> **Security note.** `curl ... | sh` runs a script from the internet without you reading it first. Only do this with a URL from the tool's **official** site. Never use one from a random post, chat or video. If you want to read it first, open `https://astral.sh/uv/install.sh` in a browser.

The installer puts uv in `~/.local/bin` and adds that folder to your PATH in your shell config. A tab that was already open does not know about it, so open a new one after an install.

![PATH is searched left to right and starts with ~/.local/bin, where the uv program lives. uv keeps its own Python in ~/.local/share/uv/python and leaves the system Python in /usr/bin untouched.](../../images/stage6/uv_python/04_where_it_lives.png)

## Get a newer Python

`uv venv` uses a Python that is on your computer. If there is none, it downloads one. To download the latest one yourself:

```bash
uv python install
```

It goes into uv's own folder. Your system Python is not touched. To see every Python that uv can use:

```bash
uv python list --only-installed
```

## Common mistakes

- **`command not found: python`.** The environment is off. Run `source .venv/bin/activate`.
- **Installing before `uv venv`.** `uv pip install` looks for a `.venv` in the folders above you too. Your library can end up in another project. Make the environment first.
- **Running `uv venv` in the wrong folder.** Check with `pwd`. If uv asks to replace an environment you still need, answer `n`.
- **`command not found: uv`.** The terminal was open before the install. Open a new tab, or run `source ~/.zshrc` (Mac) or `source ~/.bashrc` (WSL).
- **Using `sudo` with the installer.** Do not. uv installs into your home folder.

![A tab opened before the install says zsh: command not found: uv, while a new tab opened after the install prints the uv version. You can also run source ~/.zshrc on Mac or source ~/.bashrc on WSL.](../../images/stage6/uv_python/05_new_tab.png)

Press `n` and do the exercise.
