# Exercise: The final challenge

## Goal

A teammate left a project folder in a mess. Get it ready to hand over.

This page tells you **what** the folder must look like at the end. It does not tell you which commands to type. You know them all from stages 1 to 5.

## Before you start

Open a **second terminal tab**. Mac: **Cmd + T**. Windows: **Ctrl + Shift + T**, pick **Ubuntu**.

Everything happens inside `playground/final_challenge`. Nothing on your real computer changes. If something goes wrong, press `x` in the course window for a fresh copy, then do step 1 again.

## Steps

**1. Enter the project and look around.**

```bash
cd ~/learn_terminal/playground/final_challenge
```

Read `README.txt` first. Then look into every folder, the hidden ones too.

**2. Reach these four end states.** Any order, any commands.

- **The sales files are together.** A new folder `data` holds `sales_jan.csv`, `sales_feb.csv` and `sales_mar.csv`. Move them, do not copy them.
- **The junk is gone.** No file whose name ends in `.tmp` is left anywhere in the project, hidden folders included. Every other file is still there.
- **The report is built.** `make_report.sh` has mode `755`. A file `report.txt` in the project folder holds what `./make_report.sh` prints. The script tells you what it needs.
- **Two questions are answered.** How many lines in the two log files contain `ERROR` in capital letters? Which country has the most rows in the three sales files together? Join the two answers with a dash, like `7-Peru`, and write that into `answers/final_challenge.txt` in the course folder.

**3. Check as you go.** After each goal, look at the result before you start the next one.

**4.** Go back to the course window and press `v`. It lists what passes and what does not. Fix one line at a time, then press `v` again.

## What the verifier checks

- `data` holds the three sales files, and they are gone from their old places.
- No `.tmp` file is left in the project, hidden folders included. `notes/tmp_ideas.txt` is still there.
- `make_report.sh` has mode `755`.
- `report.txt` has an `Owner:` line with a name, and counts 3 sales files and 90 sales rows.
- `answers/final_challenge.txt` holds the number of `ERROR` lines, a dash and the country.

## If it fails

| What you see | Fix |
|--------------|-----|
| `./make_report.sh: Permission denied` | The file is not runnable yet. Stage 4 has the command. |
| `REPORT_OWNER is not set` | The script reads an environment variable. Stage 5 shows how to give one to a program. |
| `No sales files in data/` | Finish the first goal, then build the report again. |
| `report.txt does not match yet` | You built it too early. Build it again after the sales files are in `data`. |
| The number in your answer is too high | You also counted lines with a small `error`. Count `ERROR` in capitals only. |
| The country in your answer is wrong | Count the rows of all three files together, not of one file. |
| `answers/final_challenge.txt not found` | Write the answer from the course folder: `cd ~/learn_terminal` first. |
| You deleted too much, or `data` is a file | Press `x` in the course window, then start again at step 1. |
| You are stuck on one goal | Press `h` in the course window. It may show all three hints at once, with the full solution last. To solve it yourself, scroll up and read only Hint 1. It names the commands. |

## After you pass

You cleaned up a project with no recipe. That is what real work in the terminal looks like.

You have finished stage 5. Press `n` to continue. A short quiz comes next.
