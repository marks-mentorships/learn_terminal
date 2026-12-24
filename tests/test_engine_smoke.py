"""Load the course through learn_engine and check every item and every offline exercise.

Each offline exercise is seeded, must fail untouched, and must pass after tests/solutions/<id>.sh.
Runs in a temp course root with a temp HOME and bash, so the tests never touch your own rc file,
Git config or SSH keys.
Run some of them: `uv run pytest tests/test_engine_smoke.py -k "grep or alias"`.
"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from learn_engine import Course, curriculum
from learn_engine.exercises import seed_exercise
from learn_engine.quiz import load_topics
from learn_engine.session import run_verifier
from typer.testing import CliRunner

from cli import main
from verifier import shell

ROOT = main.ROOT
SOLUTIONS = ROOT / "tests" / "solutions"
LIVE = {
    "homebrew": "needs Homebrew, tree and jq installed on this computer",
    "apt": "needs tree and jq installed with apt on this computer",
    "vscode_code_cmd": "needs VS Code installed on this computer",
    "uv_python": "needs uv on the login shell's PATH; there is no unsolved state to check",
    "github_ssh": "needs GitHub: logs in with the learner's real SSH key",
    "gh_auth": "needs GitHub: checks the learner's gh login",
}
STAGES = yaml.safe_load((ROOT / "curriculum.yaml").read_text())["stages"]
EXERCISES = [i["id"] for s in STAGES for i in s["items"] if i["type"] == "exercise"]


def _load(root: Path) -> Course:
    return Course(root, name="terminal-learn", verifiers={"shell": shell.ShellVerifier}, playground=True)


@pytest.fixture
def course(tmp_path, monkeypatch) -> Course:
    croot, home = tmp_path / "course", tmp_path / "home"
    home.mkdir()
    (home / ".bashrc").touch()
    (home / ".bash_profile").write_text(". ~/.bashrc\n")  # what Ubuntu's ~/.profile does
    for k, v in {"HOME": str(home), "SHELL": "/bin/bash", "GIT_CONFIG_NOSYSTEM": "1"}.items():
        monkeypatch.setenv(k, v)
    for k in ("COURSE_ROOT", "XDG_CONFIG_HOME", "GIT_CONFIG_GLOBAL", "LEARN_TERMINAL_NAME"):
        monkeypatch.delenv(k, raising=False)
    (croot / "answers").mkdir(parents=True)
    shutil.copy(ROOT / "curriculum.yaml", croot)
    shutil.copytree(ROOT / "seed", croot / "seed")
    monkeypatch.setattr(shell, "ROOT", croot)
    return _load(croot)


@pytest.mark.parametrize("platform", ["mac", "wsl"])
def test_every_item_resolves(platform, monkeypatch):
    monkeypatch.setattr(curriculum, "detect_platform", lambda: platform)
    course = _load(ROOT)
    assert {i.platform for i in course.items} == {"", platform}
    for item in course.items:
        assert item.lesson_path.is_file(), item.id
        if item.type == "exercise":
            assert item.exercise_path.is_file(), item.id
            assert len(item.hints) == 3, item.id
            assert item.verifier in course.verifiers, item.id
    for topic in load_topics(course.items):
        for question in topic.questions:  # a Mac learner was never shown the apt lesson, and so on
            assert course.get_item(question.related_item), f"{question.id} asks about an item hidden on {platform}"


def test_list_command(tmp_path, monkeypatch):
    monkeypatch.setenv("STATE_DIR", str(tmp_path))
    result = CliRunner().invoke(main.app, ["list"])
    assert result.exit_code == 0 and "Welcome to the terminal" in result.output


def test_progress_from_a_second_terminal_is_kept(tmp_path, monkeypatch):
    monkeypatch.setenv("STATE_DIR", str(tmp_path))
    progress = tmp_path / "progress.txt"
    progress.write_text("alias\nwelcome\n")
    keys = iter(["p", "q"])

    def answer():
        key = next(keys)
        if key == "p":  # the other terminal saves while this one waits
            progress.write_text("alias\nwelcome\nverified:alias\n")
        return key

    monkeypatch.setattr("builtins.input", answer)
    CliRunner().invoke(main.app, [])
    assert "verified:alias" in progress.read_text()


def test_missing_engine_says_how_to_install_it():
    run = subprocess.run([sys.executable, "-c", "import sys; sys.modules['learn_engine'] = None; import cli.main"],
                         cwd=ROOT, capture_output=True, text=True)
    assert run.returncode == 1
    assert "uv pip install -e ." in run.stderr and "Traceback" not in run.stderr


@pytest.mark.parametrize("item_id", [
    pytest.param(i, marks=pytest.mark.skip(reason=LIVE[i])) if i in LIVE else i for i in EXERCISES])
def test_solution(item_id, course):
    item = course.get_item(item_id)
    seeded = seed_exercise(course, item)
    assert seeded == (ROOT / "seed" / item_id).is_dir()  # rc file, Git and SSH exercises have no seed

    before = run_verifier(course, item)
    assert before.tests and not before.passed, "checks pass before the exercise is done"

    run = subprocess.run(["bash", "-e", str(SOLUTIONS / f"{item_id}.sh")], cwd=course.root,
                         capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=60)
    assert run.returncode == 0, f"solution failed:\n{run.stdout}\n{run.stderr}"

    after = run_verifier(course, item)
    failed = [f"{t.name}: {t.message}" for t in after.failed_tests]
    assert after.passed, "checks fail after the solution:\n" + "\n".join(failed)
