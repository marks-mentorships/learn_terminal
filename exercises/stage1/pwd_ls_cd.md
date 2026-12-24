# Exercise — Find the treasure

## Goal

Use `pwd`, `ls` and `cd` to walk through a pretend computer, find a file called `treasure.txt`, and write the secret word inside it to an answer file.

You do not need to know anything else. Take your time.

## Before you start

The course window is busy waiting for your keys. **Open a second terminal window** to do the exercise:

- **Mac:** press **Cmd + T** inside Terminal (opens a new tab), or **Cmd + N** (opens a new window).
- **Windows (WSL):** in Windows Terminal press **Ctrl + Shift + T**, and make sure the new tab is **Ubuntu**.

Keep the course window open. You will come back to it at the end.

## Steps

**1. Go to the course folder.**

A new terminal starts in your home folder. The course folder is the `learn_terminal` folder you downloaded during setup. If you downloaded it into your home folder, type:

```bash
cd learn_terminal
```

Check where you are:

```bash
pwd
```

The path it prints should end with `learn_terminal`. If you get `no such file or directory`, the folder is somewhere else. Run `ls` to look around and `cd` until you find it.

**2. Enter the playground.**

```bash
cd playground/pwd_ls_cd
ls
```

You should see folders called `documents`, `music` and `photos`, and a file called `README.txt`. This is your pretend computer.

**3. Find `treasure.txt`.**

Use `ls` to look inside a folder and `cd` to step into one. Repeat until you see `treasure.txt`. If you walk into the wrong folder, `cd ..` takes you back up. Hint: it lives inside a folder about school, nested several levels deep.

**4. Read the file.**

```bash
cat treasure.txt
```

`cat` prints what is inside a file. You will learn more about it in a later stage. The secret word is printed on the screen.

**5. Write your answer.**

Go back to the course folder. You are several folders deep now, so the `cd learn_terminal` from step 1 would fail here. Start the path at `~`, your home folder. That works from anywhere:

```bash
cd ~/learn_terminal
```

Is your course folder somewhere else? Put that path after `cd` instead.

Then type the secret word into the answer file. Replace `SECRET-WORD` with what you read:

```bash
echo "SECRET-WORD" > answers/pwd_ls_cd.txt
```

The `>` means "send the output into this file".

**6.** Go back to the course window and press `v` to verify.

## What the verifier checks

- The file `answers/pwd_ls_cd.txt` contains the secret word from `treasure.txt`.

## If it fails

| What you see | Fix |
|--------------|-----|
| `cd: no such file or directory` | Run `ls` to see the real names. Check your spelling. Tab completion helps. |
| `answers/pwd_ls_cd.txt not found` | You wrote the file in the wrong folder. Run `pwd`: you must be in `learn_terminal` when you type the `echo` command. |
| `answer does not match yet` | Check for typos. Run `cat treasure.txt` again and copy the word exactly, including the dashes and the number. |
| You messed up the playground | Press `x` in the course window to reset it. |

## After you pass

Press `n` to move on to the next item.
