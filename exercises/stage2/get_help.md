# Exercise: Look it up

## Goal

Find two flags in the manual, use them, and read one word from a long file. Write the word into an answer file.

This page does not tell you the flags. The manual does.

## Before you start

Open a **second terminal tab**:

- **Mac:** **Cmd + T**.
- **Windows (WSL):** **Ctrl + Shift + T**, in an **Ubuntu** tab.

## Steps

**1. Enter the playground.**

```bash
cd ~/learn_terminal/playground/get_help
ls boxes
```

You see eight files, from `alder.txt` to `willow.txt`. One of them is bigger than the others.

**2. Find the flag that sorts by size.**

```bash
man ls
```

You are inside the manual now. Type `/size` and press **Enter**. Press **n** to jump from match to match, until you reach the flag that **sorts** by size. Read its line, then press **q**.

**WSL:** `ls --help` prints the same flags without a viewer. Use the one you like.

**3. Use the flag.** Run `ls` on the `boxes` folder again, with the flag you found. The biggest file is now first. Remember its name.

**4. Find the flag that numbers the lines.**

```bash
man cat
```

This page is short. Read the list of flags and find the one that puts a number in front of every line. Press **q**.

**5. Print the biggest file with line numbers.** Use `cat`, your new flag and the file from step 3. The output is long. Scroll up and find line **97**. The word on that line looks like `brave-otter-12`.

**6. Write the word.** Go back to the course folder first. Replace `THE-WORD` with what you read:

```bash
cd ~/learn_terminal
echo "THE-WORD" > answers/get_help.txt
```

**7.** Go back to the course window and press `v`.

## What the verifier checks

- `answers/get_help.txt` contains the word on line 97 of the biggest file in `boxes`.

## If it fails

| What you see | Fix |
|--------------|-----|
| The manual does not close | Press `q`. |
| `Pattern not found` after `/size` | Type the word in small letters, then press Enter. |
| **WSL:** `man: command not found` or `No manual entry for ls` | Use `ls --help` and `cat --help`. They list the same flags. |
| The file has no line 97 | It is not the biggest file. Check the flag: a small letter and a capital letter are two different flags. Did you turn `ls` into `eza` in stage 6? Then type `command ls` in place of `ls`. |
| `answers/get_help.txt not found` | You wrote the file in the wrong folder. `cd ~/learn_terminal`, then run `echo` again. |
| `answer does not match yet` | Check three things: you sorted by **size**, you printed the **first** file of that list, and you read line **97**. Copy the whole word, with both dashes. |
| You messed up the playground | Press `x` in the course window to reset it. |

## After you pass

Press `n` to move on. When a later lesson shows a flag you do not know, look it up with `man`.
