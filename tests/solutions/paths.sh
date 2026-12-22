cd playground/paths
word() { sed -n 's/^Word .* secret code: //p' "$1"; }
code="$(word camp/fire/note1.txt)-$(word river/bridge/note2.txt)-$(word cabin/note3.txt)"
cd ../..
echo "$code" > answers/paths.txt
