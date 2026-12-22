cd playground/find
cat "$(find . -name "*.key")" > ../../answers/find.txt
find . -name "*.tmp" -delete
