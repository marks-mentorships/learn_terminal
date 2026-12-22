cd playground/pipes
cut -d, -f3 orders.csv | tail -n +2 | sort | uniq -c | sort -rn | head -1 | awk '{print $2}' > ../../answers/pipes.txt
cut -d, -f2 orders.csv | tail -n +2 | sort | uniq | wc -l > unique_customers.txt
