# Glossary

The terms of this course, in plain words.

## The window

- **Terminal**: the app that gives you the text window. It only shows text and takes your typing.
- **Shell**: the program inside the terminal that reads your command, runs it and prints the answer. Mac uses zsh, Ubuntu on WSL uses bash.
- **Prompt**: the short text at the start of the line that says the shell is ready. It usually ends with `%` (zsh) or `$` (bash).
- **Command**: a line you type and run with Enter, such as `ls -la`.
- **Option (flag)**: an extra word starting with `-` that changes what a command does, such as `-a` in `ls -a`.
- **Manual page (man page)**: the help text that comes with a command. `man ls` opens the one for `ls`. Press `q` to close it.
- **WSL**: Windows Subsystem for Linux. It runs a real Linux (Ubuntu) inside Windows.

## Files and folders

- **Folder (directory)**: a place that holds files and other folders.
- **Home folder**: your own folder, written `~`.
- **Root**: the folder at the very top of the computer, written `/`.
- **Path**: the address of a file or folder, with the folders separated by `/`.
- **Absolute path**: a path that starts at `/` or `~`. It works from any folder.
- **Relative path**: a path that starts at the folder you are in now.
- **Hidden file**: a file whose name starts with a dot. Plain `ls` does not show it; `ls -a` does.

## Input and output

- **Output**: the text a command prints.
- **Redirection**: sending output into a file. `>` replaces the file, `>>` adds to the end.
- **Pipe**: `|`, which sends the output of one command into the next command.

## Permissions and processes

- **Permission**: the rule for who may read, write or run a file. `chmod` changes it.
- **Script**: a text file of commands that you can run.
- **Process**: a program that is running now.
- **PID**: the number that identifies a process. `kill` uses it.

## Shell settings

- **rc file**: the file your shell reads when a window opens: `~/.zshrc` or `~/.bashrc`.
- **Alias**: a short name you give to a longer command.
- **Environment variable**: a named value that the shell passes to the programs it starts. `export` creates one.
- **PATH**: the variable that lists the folders where the shell looks for commands.
- **source**: the command that makes the current window read a file of settings again.

## Tools, Git and GitHub

- **Package manager**: a tool that installs other programs: Homebrew on Mac, apt on Ubuntu.
- **Library**: code that somebody else wrote and that your program uses. `uv pip install` adds one.
- **Virtual environment**: a folder named `.venv` with a Python and the libraries of one project. `source .venv/bin/activate` turns it on, `deactivate` turns it off.
- **Git**: a tool that records the history of your project.
- **Commit**: a saved snapshot of your project in Git.
- **Repository (repo)**: a project folder together with its Git history.
- **SSH key**: a pair of files that proves who you are. You give the public one (`.pub`) to GitHub and never share the private one.
- **gh**: GitHub's command line tool.
- **Pull request (PR)**: a request on GitHub to merge the changes of one branch into another.
