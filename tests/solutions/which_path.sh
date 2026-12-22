cd playground/which_path
export PATH="$PWD/tools:$PATH"
hello-tl | sed -n 's/.*Your code is: //p' > ../../answers/which_path.txt
which hello-tl > where.txt
