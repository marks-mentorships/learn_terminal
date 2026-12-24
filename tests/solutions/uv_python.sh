cd playground/uv_python
uv venv
source .venv/bin/activate
uv pip install cowsay
python hello.py > out.txt
deactivate
