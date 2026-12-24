## Hint 1

Work on one goal at a time, and look before you act. The commands for each goal:

- Sales files: `find` to see where they are, then `mkdir` and `mv`.
- Junk: `find` with `-name`, then the same command with `-delete`.
- Report: `chmod`, then `export` for the variable the script asks for, then `>`.
- Answers: `grep -c` for the count. `cut`, `sort` and `uniq -c` for the country.

## Hint 2

- `find . -name "sales_*.csv"` shows where the three files are. Make `data` with `mkdir`, then `mv` each file into it.
- `find . -name "*.tmp"` lists the junk, hidden folders included. Add `-delete` when the list looks right.
- `./make_report.sh` fails until the file has mode 755 and `REPORT_OWNER` is exported. Send what it prints to `report.txt` with `>`.
- For the count, `cat` both log files into one `grep -c ERROR`. For the country, `cat` the three sales files into `cut -d, -f3`, then `sort | uniq -c | sort -rn`.

## Hint 3

A full solution:

```bash
cd ~/learn_terminal/playground/final_challenge
mkdir data
mv sales_jan.csv downloads/sales_feb.csv downloads/old/sales_mar.csv data/
find . -name "*.tmp" -delete
chmod 755 make_report.sh
export REPORT_OWNER="Your Name"
./make_report.sh > report.txt
cat report.txt
```

Now the two answers:

```bash
cat logs/app.log logs/archive/app_old.log | grep -c ERROR
cat data/*.csv | cut -d, -f3 | sort | uniq -c | sort -rn | head -n 3
```

The first command prints the number. The top line of the second one names the country. Write both from the course folder, joined with a dash:

```bash
cd ~/learn_terminal
echo "NUMBER-Country" > answers/final_challenge.txt
```
