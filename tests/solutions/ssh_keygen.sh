# -f is needed here: without it ssh-keygen ignores $HOME and offers your real key.
mkdir -p "$HOME/.ssh"
ssh-keygen -q -t ed25519 -C "sam@example.com" -N "" -f "$HOME/.ssh/id_ed25519"
