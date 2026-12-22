rc="$HOME/.$(basename "$SHELL")rc"
touch "$rc"
cp "$rc" "$rc.bak"
echo '# learn_terminal was here' >> "$rc"
