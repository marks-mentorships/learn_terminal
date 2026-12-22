cd playground/chmod_run_script
chmod 755 script.sh
./script.sh | sed -n 's/^Your code is: //p' > ../../answers/chmod_run_script.txt
