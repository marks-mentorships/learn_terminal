cd playground/read_files
word=$(head -n 1 server.log | sed 's/.*: *//')
number=$(tail -n 1 server.log | sed 's/.*: *//')
echo "$word-$number" > ../../answers/read_files.txt
