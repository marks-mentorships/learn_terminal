## Hint 1

You need two flags, and each is one letter. The first is in `man ls`: type `/size`, press Enter, then press `n` until a line talks about **sorting** by size. The second is in `man cat`: it numbers the output lines. Press `q` to leave a manual.

## Hint 2

`ls -S` sorts by size, biggest first. It is a capital S. `cat -n` puts a number in front of every line. So `ls -S boxes` shows the biggest file first, and `cat -n` on that file lets you find line 97.

## Hint 3

```bash
cd ~/learn_terminal/playground/get_help
ls -S boxes
cat -n boxes/maple.txt
```

Scroll up to line 97 and read the word. Then write it, from the course folder:

```bash
cd ~/learn_terminal
echo "the-word-you-saw" > answers/get_help.txt
```
