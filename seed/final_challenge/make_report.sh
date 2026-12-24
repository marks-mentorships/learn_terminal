#!/bin/bash
# Builds the handover report from the sales files in data/.
# Run it from the project folder and save what it prints:  ./make_report.sh > report.txt

if [ -z "$REPORT_OWNER" ]; then
  echo "REPORT_OWNER is not set. Export it with your name, then run me again." >&2
  exit 1
fi

if ! ls data/sales_*.csv > /dev/null 2>&1; then
  echo "No sales files in data/. Move them there first, then run me again." >&2
  exit 1
fi

echo "Handover report"
echo "Owner: $REPORT_OWNER"
echo "Sales files: $(ls data/sales_*.csv | wc -l | tr -d ' ')"
echo "Sales rows: $(cat data/sales_*.csv | grep -vc '^order_id')"
