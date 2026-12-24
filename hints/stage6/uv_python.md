## Hint 1

The order matters: make the environment, turn it on, install, run. Do all of it inside `playground/uv_python`. When you are not sure where you are, look at `pwd` and at the start of your prompt: `(uv_python)` means that your environment is on.

## Hint 2

- `uv venv` makes the `.venv` folder.
- `source .venv/bin/activate` turns it on. `which python` must then end in `playground/uv_python/.venv/bin/python`.
- `uv pip install cowsay` adds the library that `hello.py` needs.
- `python hello.py` prints on the screen. Add `> out.txt` to save it.

## Hint 3

```bash
cd ~/learn_terminal/playground/uv_python
uv venv
source .venv/bin/activate
uv pip install cowsay
python hello.py > out.txt
cat out.txt
deactivate
```

The last line of `out.txt` must end in `playground/uv_python/.venv`. If uv says that an environment already exists, type `n` and go on with the next line.
