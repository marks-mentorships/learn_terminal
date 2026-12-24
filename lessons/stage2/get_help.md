# Get help: error messages, `man` and `--help`

## Nobody remembers every flag

`ls` alone has more than 40 flags. People who use the terminal every day still look them up. What they know is **where to look**:

1. The **error message**. It often says what went wrong.
2. The **manual**: `man ls`.
3. The tool's own summary: `uv --help`.

![A puzzled person asks "which flag was it?" Three arrows point to three places to look: 1. the error message, which says what went wrong, 2. man ls, the manual on your computer, and 3. uv --help, the short summary of a tool.](../../images/stage2/get_help/01_where_to_look.png)

## Read the error message first

Do not skip the error. Read it word by word.

```bash
$ ls photoz
ls: photoz: No such file or directory
```

It has three parts, split by colons:

- `ls`: the program that is talking.
- `photoz`: what it was working on.
- `No such file or directory`: what went wrong.

So `ls` found nothing named `photoz`. Check the spelling. You do not need a new command.

- **Mac:** `ls: photoz: No such file or directory`
- **WSL:** `ls: cannot access 'photoz': No such file or directory`

![A terminal shows the command ls photoz and the error ls: photoz: No such file or directory. Arrows label its three parts: ls is who is talking, photoz is about what, and No such file or directory is what went wrong.](../../images/stage2/get_help/02_error_parts.png)

Another message you will see a lot:

- **Mac:** `zsh: command not found: ehco`
- **WSL:** `Command 'ehco' not found, did you mean: command 'echo' ...`

This time the shell is talking. It does not know the word `ehco`. You made a typo (`echo`), or the tool is not installed. Ubuntu also names packages you could install. Check your spelling before you install one.

## `man`: the manual

Almost every command comes with a **manual page**. Open it with `man` and the name of the command:

```bash
$ man ls
```

The manual takes over the window. You are inside a viewer now, not at the prompt. The last line of the window tells you so:

- **Mac:** a colon, `:`
- **WSL:** `Manual page ls(1) line 1 (press h for help or q to quit)`

Five keys are enough:

| Key | What it does |
|-----|--------------|
| **Space** | Next page |
| **b** | Back one page |
| `/word`, then **Enter** | Search for `word` |
| **n** | Jump to the next match |
| **q** | Quit and go back to the prompt |

![Left: the screen of man ls with the headings NAME and SYNOPSIS and a colon at the bottom, which means you are inside the manual. Right: the keys space for next page, b for back a page, /word to search, n for the next match, and q to quit.](../../images/stage2/get_help/03_man_keys.png)

## What a manual page says

The top of `man ls` on a Mac:

```
NAME
     ls – list directory contents

SYNOPSIS
     ls [-@ABCFGHILOPRSTUWabcdefghiklmnopqrstuvwxy1%,] [--color=when] [-D format] [file ...]

DESCRIPTION
     For each operand that names a file of a type other than directory, ls displays its name ...
```

- **NAME**: one line that says what the command does. The manual says **directory** where this course says folder.
- **SYNOPSIS**: the shape of the command. Square brackets mean "you may leave this out". Three dots mean "one or more". The long run of letters is every one-letter flag `ls` knows.
- **DESCRIPTION**: each flag with one or two lines about it. This is the long part.

**WSL:** the SYNOPSIS looks different, and it changes with your Ubuntu version. The brackets and dots mean the same.

![The SYNOPSIS line of ls taken apart: ls is the command, the square brackets with -a -l -h hold the flags and may be left out, and the square brackets with file and three dots are what to list, one or more.](../../images/stage2/get_help/04_synopsis.png)

## Find one flag fast

Do not read the whole page. Search it.

Say `ls -l` shows a size like `5242880` and you want a size a person can read. Open `man ls`, type `/sizes` and press **Enter**. The viewer jumps to the first place with that word. Press **n** until you reach a flag that fits:

- **Mac:** `-h      When used with the -l option, use unit suffixes: Byte, Kilobyte, Megabyte, ...`
- **WSL:** `-h, --human-readable`, which prints sizes such as `1K` and `234M`.

Press **q**, then try it:

```bash
$ ls -lh
```

## `--help`: the short version

Many tools print a summary when you add `--help`. Try it with `uv`, the tool you installed during setup:

```bash
$ uv --help
An extremely fast Python package manager.

Usage: uv [OPTIONS] <COMMAND>

Commands:
  auth       Manage authentication
  run        Run a command or script
  init       Create a new project
  ...
```

There is no viewer this time. The text prints and you are back at the prompt. Scroll up to read it.

`--help` also works on one part of a tool. `uv venv --help` explains only `uv venv`.

## Mac vs WSL

The everyday commands, such as `ls`, `cat` and `cp`, come from two families. A Mac has the BSD family. Ubuntu follows the GNU family. The flags in this course work in both. `--help` does not:

| You type | Mac | WSL (Ubuntu) |
|----------|-----|--------------|
| `man ls` | Opens the manual | Opens the manual |
| `ls --help` | ``ls: unrecognized option `--help'``, then one `usage:` line | Prints every flag |
| `uv --help`, `git --help` | Prints the help | Prints the help |

![Two terminal windows run ls --help. On the Mac it prints ls: unrecognized option and only one usage line. On WSL it prints the full list of flags. Below both: man ls works on both.](../../images/stage2/get_help/05_mac_vs_wsl.png)

So on a Mac, use `man` for the commands that came with the computer. Tools you install yourself, such as `uv` and `git`, understand `--help` on both.

A flag from a web page may not exist on your computer. The manual on **your** computer is right for your computer.

## Still stuck?

Copy the exact error message and search the web for it, with quotes around it. When you ask a person, send three things: the command you typed, the full error, and what you expected to happen.

## Common mistakes

- **Stuck inside the manual.** Press **q**. Do not close the window.
- **`Pattern not found`.** On a Mac the search is picky about capital letters: `/number` does not find `Number`. Search for a part of the word instead, such as `/umber`.
- **`No manual entry for ...`.** Not every command has a page. Try the command with `--help`.
- **`ls man` instead of `man ls`.** `man` comes first, then the command you want to read about.
- **One dash: `-help`.** Many tools read that as four one-letter flags. Type two dashes.

Press `n` and do the exercise.
