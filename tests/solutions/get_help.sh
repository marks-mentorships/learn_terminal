cd playground/get_help
biggest=$(ls -S boxes | head -n 1)
cat -n "boxes/$biggest" | awk '$1 == 97 {print $2}' > ../../answers/get_help.txt
