"""One pass + one fail test per ShellVerifier rule type."""

import os
import pty
import sys

import pytest

from verifier import shell
from verifier.shell import RULE_HANDLERS


@pytest.fixture(autouse=True)
def root(tmp_path, monkeypatch):
    monkeypatch.setattr(shell, "ROOT", tmp_path)
    return tmp_path


def run(rule, item_id="demo"):
    (res,) = RULE_HANDLERS[rule["type"]](rule, item_id)
    return res


def test_path_exists_pass(root):
    (root / "d").mkdir()
    (root / "d" / "f.txt").write_text("x")
    assert run({"type": "path_exists", "path": "d/f.txt"}).passed
    assert run({"type": "path_exists", "path": "d", "kind": "dir"}).passed


def test_path_exists_fail_and_message(root):
    (root / "d").mkdir()
    r = run({"type": "path_exists", "path": "d", "kind": "file", "message": "make it a file"})
    assert not r.passed and r.message == "make it a file"
    assert not run({"type": "path_exists", "path": "nope"}).passed


def test_path_exists_expands_tilde(root, monkeypatch):
    monkeypatch.setenv("HOME", str(root))
    (root / "a.txt").write_text("x")
    assert run({"type": "path_exists", "path": "~/a.txt"}).passed


def test_path_absent(root):
    (root / "gone.txt").write_text("x")
    assert not run({"type": "path_absent", "path": "gone.txt"}).passed
    (root / "gone.txt").unlink()
    assert run({"type": "path_absent", "path": "gone.txt"}).passed
    (root / "gone.txt").symlink_to("nowhere")
    assert not run({"type": "path_absent", "path": "gone.txt"}).passed  # a broken link is still there


def test_path_absent_takes_a_pattern(root):
    rule = {"type": "path_absent", "path": "p/**/*.tmp"}
    (root / "p" / ".cache").mkdir(parents=True)
    (root / "p" / "tmp_ideas.txt").write_text("x")
    assert run(rule).passed
    for left in ("p/top.tmp", "p/.cache/hidden.tmp"):
        (root / left).write_text("x")
        assert not run(rule).passed, left
        (root / left).unlink()


def test_file_contains(root):
    (root / "rc").write_text("alias ll='ls -l'\n")
    assert run({"type": "file_contains", "path": "rc", "pattern": r"^alias ll="}).passed
    assert not run({"type": "file_contains", "path": "rc", "pattern": r"^alias la="}).passed
    assert not run({"type": "file_contains", "path": "missing", "pattern": "x"}).passed


def test_file_mode(root):
    f = root / "run.sh"
    f.write_text("#!/bin/sh\n")
    f.chmod(0o644)
    assert not run({"type": "file_mode", "path": "run.sh", "mode": "755"}).passed
    f.chmod(0o755)
    assert run({"type": "file_mode", "path": "run.sh", "mode": "755"}).passed
    assert not run({"type": "file_mode", "path": "missing", "mode": "755"}).passed


def test_answer_equals(root):
    rule = {"type": "answer_equals", "expected": "42"}
    assert not run(rule).passed  # no answer file yet
    (root / "answers").mkdir()
    (root / "answers" / "demo.txt").write_text("41\n")
    assert not run(rule).passed
    (root / "answers" / "demo.txt").write_text("  42\n\n")
    assert run(rule).passed


def test_a_failed_check_says_what_it_found_before_the_fix(root):
    (root / "answers").mkdir()
    answer = {"type": "answer_equals", "expected": "42", "message": "Write the number."}
    assert run(answer).message == "answers/demo.txt not found. Write the number."
    (root / "answers" / "demo.txt").write_text("41\n")
    assert run(answer).message == "answer does not match yet: answers/demo.txt says '41'. Write the number."
    (root / "answers" / "demo.txt").write_text("\n")
    assert run(answer).message == "answer does not match yet: answers/demo.txt is empty. Write the number."

    text = {"type": "file_contains", "path": "out.txt", "pattern": "^ok$", "message": "Run it again."}
    assert run(text).message == "`out.txt` is missing. Run it again."
    (root / "out.txt").write_text("no\n")
    assert run(text).message == "`out.txt` does not match yet. Run it again."

    (root / "out.txt").chmod(0o644)
    mode = {"type": "file_mode", "path": "out.txt", "mode": "755", "message": "Run chmod 755 out.txt"}
    assert run(mode).message == "`out.txt` is mode 644, expected 755. Run chmod 755 out.txt"


@pytest.fixture
def fake_home(root, monkeypatch):
    """Real bash, but with HOME pointing at a temp dir holding a fake rc file."""
    (root / ".bash_profile").write_text("export TL_TEST=hello\nexport PATH=\"$HOME/bin:$PATH\"\n")
    (root / "bin").mkdir()
    (root / "bin" / "mytool").write_text("#!/bin/sh\n")
    (root / "bin" / "mytool").chmod(0o755)
    monkeypatch.setenv("HOME", str(root))
    monkeypatch.setenv("SHELL", "/bin/bash")


def test_shell_output(fake_home):
    assert run({"type": "shell_output", "cmd": "echo $TL_TEST", "expect": "^hello$"}).passed
    r = run({"type": "shell_output", "cmd": "echo $TL_TEST", "expect": "^bye$", "message": "rc not loaded"})
    assert not r.passed and r.message == "rc not loaded"


def test_shell_output_timeout(fake_home, monkeypatch):
    monkeypatch.setattr(shell, "SHELL_TIMEOUT", 1)
    r = run({"type": "shell_output", "cmd": "sleep 5", "expect": ".", "message": "Add the alias."})
    assert not r.passed and "took longer" in r.message and r.message.endswith(". Add the alias.")


def test_shell_output_leaves_the_terminal_to_the_course(fake_home, monkeypatch):
    """A shell started with -i takes the terminal, and the course is suspended if it does not give it back."""
    monkeypatch.setenv("SHELL", "/bin/zsh" if sys.platform == "darwin" else "/bin/bash")  # the learners' shells
    pid, _ = pty.fork()
    if pid == 0:  # stands in for the course, in a terminal of its own
        try:
            # an external command comes last, like gh: the shell is gone before it can give the terminal back
            assert run({"type": "shell_output", "cmd": "/bin/echo hi", "expect": "^hi$"}).passed
            os._exit(0 if os.tcgetpgrp(0) == os.getpgrp() else 1)
        finally:
            os._exit(2)  # the check itself broke
    assert os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]) == 0


def test_command_exists(fake_home):
    assert run({"type": "command_exists", "command": "mytool"}).passed
    r = run({"type": "command_exists", "command": "no_such_tool_xyz"})
    assert not r.passed and "no_such_tool_xyz" in r.message


def test_escape_noise_is_stripped(fake_home, root):
    # some terminals' shell integration prints ESC]111ESC\ before output
    with open(root / ".bash_profile", "a") as f:
        f.write("printf '\\033]111\\033\\\\'\n")
    assert run({"type": "command_exists", "command": "mytool"}).passed
    assert run({"type": "shell_output", "cmd": "echo $TL_TEST", "expect": "^hello$"}).passed


def test_verify_dispatch_end_to_end(root):
    (root / "curriculum.yaml").write_text(
        "stages:\n- id: s\n  title: S\n  items:\n  - id: demo\n    type: exercise\n"
        "    exercise: ex/demo.html\n    verifier: shell\n    shell_checks:\n      rules:\n"
        "        - {type: path_exists, path: f.txt}\n        - {type: bogus}\n        - {type: file_mode, path: f.txt}\n"
    )
    (root / "ex").mkdir()
    (root / "ex" / "demo.html").write_text("")
    res = shell.ShellVerifier().verify(str(root / "ex" / "demo.html"))
    assert [t.passed for t in res.tests] == [False, False, False]
    assert "unknown rule: bogus" in res.tests[1].name
    assert "missing required field" in res.tests[2].message
