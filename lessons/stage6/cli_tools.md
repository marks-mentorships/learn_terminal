# CLI tools: zoxide, eza, lazygit and lzop

**This lesson is optional.** There is no exercise. Everything you learned still works without these tools. They make the terminal faster and cleaner once you use it every day.

You install each one with the package manager from earlier in this stage: `brew` on Mac, `apt` on WSL. Two of them (zoxide and eza) also need a line in your rc file, `~/.zshrc` (Mac) or `~/.bashrc` (WSL). Make a backup before you edit it:

```bash
$ cp ~/.zshrc ~/.zshrc.bak      # Mac
$ cp ~/.bashrc ~/.bashrc.bak    # WSL
```

## zoxide: a smarter `cd`

**zoxide** remembers every folder you visit. Later you type part of a name and it jumps to the folder you use most that matches.

Say you are in your dbt project and want to open your Airflow project. There is no `airflow` folder here. Plain `cd airflow` fails. With zoxide, `cd airflow` takes you straight to `~/work/airflow`.

![You type cd airflow inside ~/work/dbt. There is no airflow folder there, but zoxide remembers the folders you have been to, ~/work/dbt, ~/work/airflow, ~/projects/dbt-Fundamental and ~/Downloads, and jumps to ~/work/airflow.](../../images/stage6/cli_tools/01_zoxide_jump.png)

**Install:**

```bash
$ brew install zoxide             # Mac
$ sudo apt install -y zoxide      # WSL
```

**Turn it on.** Add one line to the **bottom** of your rc file:

```bash
eval "$(zoxide init zsh --cmd cd)"     # Mac, in ~/.zshrc
eval "$(zoxide init bash --cmd cd)"    # WSL, in ~/.bashrc
```

`--cmd cd` makes zoxide take over `cd`. You keep typing `cd` like before. Then run `source ~/.zshrc` (Mac) or `source ~/.bashrc` (WSL).

**Use it:**

- `cd projects/learn_terminal` still works like normal `cd`. Real paths always win.
- `cd learn` jumps to the best match zoxide has seen, from anywhere.
- `cd dbt fund` uses two words when one name is not enough.
- `cd ~`, `cd ..` and `cd -` all work as before.

zoxide only knows folders you have visited **since you installed it**. Use `cd` normally for a day and it learns your favorites.

## eza: a nicer `ls`

**eza** is a modern `ls`. It has clearer colors, and it can list folders before files, so you see the structure of a project at a glance.

![The same dbt project listed twice. Plain ls mixes README.md, dbt_project.yml, macros, models, packages.yml and tests in alphabetical order. ls aliased to eza lists the folders macros, models and tests first, then the files.](../../images/stage6/cli_tools/02_eza_folders_first.png)

**Install:**

```bash
$ brew install eza              # Mac
$ sudo apt install -y eza       # WSL (Ubuntu 24.04 or newer)
```

On older Ubuntu, apt does not have eza. Follow the install steps on eza's GitHub page instead, or skip it.

**Turn it on.** Add three aliases to the bottom of your rc file, like in the alias lesson:

```bash
alias ls="eza --group-directories-first"
alias ll="eza -l --group-directories-first"
alias la="eza -la --group-directories-first"
```

Run `source` on your rc file. Now:

| You type | You get |
|----------|---------|
| `ls` | Folders first, then files |
| `ll` | The long list, with sizes and dates |
| `la` | The long list plus hidden files |

These aliases hide the real `ls`. When you need the original, for example to follow a guide exactly, type `command ls -la`.

## lazygit: git with a screen

**lazygit** is a terminal app for git. It shows your changed files, branches, commits and the diff in one window. The steps you do with four `git` commands become one key each.

![On the left, the steps by hand: git status, git add models/fct_orders.sql, git commit -m "fix fct_orders" and git push. On the right, the lazygit window with panels for files, branches, commits and the diff, and the keys space to stage, c to commit and P to push.](../../images/stage6/cli_tools/03_lazygit_keys.png)

**Install:**

```bash
$ brew install lazygit              # Mac
$ sudo apt install -y lazygit       # WSL (Ubuntu 25.10 or newer)
```

On older Ubuntu, follow the install steps on lazygit's GitHub page.

**Use it.** `cd` into any git project and run `lazygit`.

| Key | Does |
|-----|------|
| Arrow keys | Move between panels and lines |
| **space** | Stage or unstage the file (`git add`) |
| **c** | Commit. Type the message, press Enter |
| **P** (capital) | Push |
| **p** | Pull |
| **?** | Show every key for the panel you are in |
| **q** | Quit |

Learn the real `git` commands first. The next course, learn_git_github, teaches them. lazygit is easier once you know what each key does behind the scenes.

## lzop: fast compression

**lzop** shrinks files, like `gzip` or a zip file. It is built for speed: it compresses much faster than gzip, and the file comes out a bit bigger. Pick it when speed matters more than size, for example a large CSV export you want to move or back up now.

![export.csv goes two ways. gzip makes export.csv.gz, a smaller file but slower. lzop makes export.csv.lzo, faster but a bit bigger. lzop export.csv makes export.csv.lzo and lzop -d export.csv.lzo gives back export.csv.](../../images/stage6/cli_tools/04_lzop_vs_gzip.png)

**Install:**

```bash
$ brew install lzop              # Mac
$ sudo apt install -y lzop       # WSL
```

**Use it:**

```bash
$ lzop export.csv                    # makes export.csv.lzo
$ lzop -d export.csv.lzo             # gives back export.csv
$ lzop -dc export.csv.lzo | head     # read it without unpacking
```

Unlike `gzip`, lzop **keeps the original file**. Delete it yourself with `rm` once you have the `.lzo` file. `-dc` means "decompress to the screen", so you can pipe it into `head`, `grep` or `wc` from stage 3.

## Common mistakes

- **`command not found` right after the install.** Open a new tab, or run `source` on your rc file.
- **`cd airflow` says `no match found`.** zoxide has not seen that folder yet. Go there once with the full path. After that, the short name works.
- **`zoxide: command not found` every time a tab opens.** The `eval` line is in your rc file, but zoxide is not installed. Install it, or delete the line.
- **`ls` looks different in a guide than on your screen.** That is your eza alias. Use `command ls` to get the original.
- **lazygit says it is not in a git repository.** `cd` into a project folder that has a `.git` folder first.

Press `n` to continue.
