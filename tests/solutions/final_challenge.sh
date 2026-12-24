cd playground/final_challenge
mkdir data
mv sales_jan.csv downloads/sales_feb.csv downloads/old/sales_mar.csv data/
find . -name "*.tmp" -delete
chmod 755 make_report.sh
export REPORT_OWNER="Sam Lee"
./make_report.sh > report.txt
errors=$(cat logs/app.log logs/archive/app_old.log | grep -c ERROR)
country=$(cat data/*.csv | cut -d, -f3 | sort | uniq -c | sort -rn | head -n 1 | awk '{print $2}')
echo "$errors-$country" > ../../answers/final_challenge.txt
