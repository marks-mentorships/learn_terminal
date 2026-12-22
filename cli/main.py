"""terminal-learn: interactive course for the terminal on Mac (zsh) and Windows (WSL)."""

from pathlib import Path

try:
    from learn_engine import run
except ModuleNotFoundError:  # a clone from before the shared engine, updated with `git pull` only
    raise SystemExit("This update needs one more step. In the course folder, run:\n\n"
                     "  uv pip install -e .\n\nYour progress is kept.")
from verifier.shell import ShellVerifier

ROOT = Path(__file__).resolve().parent.parent

app = run(
    ROOT,
    name="terminal-learn",
    verifiers={"shell": ShellVerifier},
    cover="images/readme/readme_cover.png",
    playground=True,
    workspace_state_dir=".course",
)

if __name__ == "__main__":
    app()
