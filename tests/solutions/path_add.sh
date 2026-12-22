mkdir -p ~/tl-bin
cp playground/path_add/learn-hello ~/tl-bin/
echo 'export PATH="$HOME/tl-bin:$PATH"' >> "$HOME/.$(basename "$SHELL")rc"
