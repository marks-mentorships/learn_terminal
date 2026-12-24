# The final challenge: no recipe this time

## What changes

Most exercises so far told you which commands to type. Real work does not. A teammate says "tidy this folder before Friday", and you decide how.

The last exercise of stage 5 works the same way. You get a messy project and four end states. The commands are up to you.

![Two cards. Most exercises so far: the page gives the steps, type this command, then this one, press v. The final challenge: the goal is a tidy project, and you choose the commands.](../../images/stage5/final_challenge/01_recipe_vs_goal.png)

## Your toolbox

You already know every command you need:

| I want to... | Commands | Stage |
|--------------|----------|-------|
| See where I am and what is here | `pwd`, `ls -la`, `cat` | 1 |
| Make, move, copy and delete | `mkdir`, `mv`, `cp`, `rm` | 2 |
| Save output in a file | `>` and `>>` | 2 |
| Search inside files | `grep` | 3 |
| Search for files by name | `find` | 3 |
| Count, sort and pick a column | `wc`, `sort`, `uniq`, `cut`, joined with pipes | 3 |
| Make a script runnable and run it | `chmod`, `./script.sh` | 4 |
| Give a value to a program | `export NAME=value` | 5 |

Forgot how one of them works? Press `c` in the course window. It opens a list of every lesson.

## The project

The folder is a small sales project. The sales files are scattered, junk files are everywhere, and the report script does not run.

![Before and after. Before: sales_jan.csv sits in the project folder, the other two sales files are under downloads, and three .tmp files are spread around, one in a hidden folder. After: a data folder holds the three sales files, report.txt exists next to make_report.sh, and no .tmp files are left.](../../images/stage5/final_challenge/02_messy_to_tidy.png)

## How to work without a recipe

1. **Look first.** Run `ls -la` and read the README before you change anything.
2. **Do one thing.** Pick one goal and finish it.
3. **Check it.** `ls` after a move. `cat` after you write a file. `find` after you delete.
4. **Press `v`.** The check lists every goal as PASS or FAIL. Press it as often as you like.

![A loop of four boxes: look first with ls -la and cat README.txt, do one thing, check it with ls, cat and find, then press v, which shows PASS or FAIL for each goal. In the middle: one goal at a time.](../../images/stage5/final_challenge/03_work_loop.png)

When a command fails, read the error message before you try something else. It often names the fix.

## Safe to break

The project is a copy in `playground/final_challenge`. If you delete the wrong file, press `x` in the course window and you get a fresh copy. Then `cd` into the folder again: your tab still sits in the old copy, and it looks empty. Your real files are not touched.

![The original project is kept by the course. playground/final_challenge is your copy, and you can break it freely. Press x in the course window for a fresh copy.](../../images/stage5/final_challenge/04_fresh_copy.png)

## Common mistakes

- **Moving before the folder exists.** With no folder named `data`, `mv sales_jan.csv data` renames the file to `data`. Make the folder first.
- **Copying instead of moving.** `cp` leaves the old file behind. The folder is not tidy until the old one is gone.
- **Deleting by hand.** Three junk files are easy. Three hundred are not. Let `find` do it.
- **Forgetting hidden folders.** Plain `ls` does not show them. `ls -la` and `find` do.
- **Building the report too early.** A report shows the project as it was at that moment. Build it again after you move the files.
- **Counting `error` and `ERROR` together.** `grep` cares about capital letters unless you tell it not to.

Press `n` and open the exercise.
