"""ShellVerifier — check the student's terminal work (files, answers, shell config).

Reads `shell_checks.rules` from the matching curriculum.yaml item and dispatches
each rule by `type`. One rule = one TestResult. Any rule may set `message:`,
the fix shown when the rule fails, after what the check found.

    - id: my_exercise
      type: exercise
      verifier: shell
      shell_checks:
        rules:
          - {type: path_exists, path: playground/my_exercise/out.txt, kind: file}
          - {type: shell_output, cmd: "echo $EDITOR", expect: "^nano$", message: "Did you source ~/.zshrc?"}

Rule types: path_exists, path_absent, file_contains, file_mode, answer_equals,
shell_output, command_exists. Paths expand `~`; relative paths resolve against the repo root.
"""

import contextlib
import os
import re
import signal
import stat
import subprocess
from glob import glob
from pathlib import Path
from typing import Callable

from learn_engine import BaseVerifier, TestResult, VerifyResult, find_item_spec

ROOT = Path(os.environ.get("COURSE_ROOT", Path(__file__).parent.parent))
SHELL_TIMEOUT = 10  # seconds
# OSC (e.g. ESC]111ESC\ from terminal shell integration), CSI colour codes, other 2-byte escapes
_ESCAPES = re.compile(r"\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b\[[0-?]*[ -/]*[@-~]|\x1b[@-Z\\-_]")


def _path(p: str) -> Path:
    return ROOT / os.path.expanduser(p)  # absolute paths ignore ROOT


def _result(rule: dict, name: str, ok: bool, found: str, say_found: bool = True) -> list[TestResult]:
    """A failed rule says what the check found, then the rule's `message:`, which says the fix.

    say_found=False leaves the first part out where it adds nothing: a missing path is already named
    by the message, and the command of a `shell_output` rule is not one the learner typed.
    """
    fix = rule.get("message")
    if ok:
        message = ""
    elif fix and say_found:
        message = f"{found}. {fix}"
    else:
        message = fix or found
    return [TestResult(name=name, passed=ok, message=message)]


# ---------------------------------------------------------------------------
# Rule handlers: (rule, item_id) -> [TestResult]
# ---------------------------------------------------------------------------

def _check_path_exists(rule: dict, item_id: str) -> list[TestResult]:
    p, kind = _path(rule["path"]), rule.get("kind", "file")
    ok = p.is_dir() if kind == "dir" else p.is_file()
    return _result(rule, f"path_exists:{rule['path']}", ok, f"{kind} `{rule['path']}` not found", say_found=False)


def _check_path_absent(rule: dict, item_id: str) -> list[TestResult]:
    # the path may be a pattern: **/*.tmp matches in every folder, and include_hidden adds folders like .cache
    left = glob(os.path.expanduser(rule["path"]), root_dir=ROOT, recursive=True, include_hidden=True)
    return _result(rule, f"path_absent:{rule['path']}", not left, f"`{rule['path']}` should not exist", say_found=False)


def _check_file_contains(rule: dict, item_id: str) -> list[TestResult]:
    p = _path(rule["path"])
    ok = p.is_file() and re.search(rule["pattern"], p.read_text(errors="ignore"), re.M) is not None
    return _result(rule, f"file_contains:{rule['path']}", ok,
                   f"`{rule['path']}` " + ("does not match yet" if p.is_file() else "is missing"))


def _check_file_mode(rule: dict, item_id: str) -> list[TestResult]:
    p, want = _path(rule["path"]), str(rule["mode"])
    got = format(stat.S_IMODE(p.stat().st_mode), "o") if p.exists() else None
    return _result(rule, f"file_mode:{rule['path']}", got == want,
                   f"`{rule['path']}` is mode {got}, expected {want}" if got else f"`{rule['path']}` not found")


def _check_answer_equals(rule: dict, item_id: str) -> list[TestResult]:
    p = ROOT / "answers" / f"{item_id}.txt"
    got = p.read_text(errors="ignore").strip() if p.is_file() else None
    ok = got == str(rule["expected"]).strip()
    if got is None:
        found = f"answers/{item_id}.txt not found"
    else:  # the learner's own text, cut short: a typo or an extra word is then easy to spot
        found = f"answer does not match yet: answers/{item_id}.txt " + (f"says {got[:60]!r}" if got else "is empty")
    return _result(rule, "answer_equals", ok, found)


def _take_terminal_back() -> None:
    """Make the course the terminal's foreground program again, or its next prompt suspends it.

    A shell started with -i takes the terminal. If the last command replaces the shell, nobody gives it back.
    The check keeps the terminal while it runs (no session of its own): ssh asks for a key's passphrase there.
    """
    mask = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGTTOU})  # or the next line suspends the course itself
    with contextlib.suppress(OSError):  # not started from a terminal
        os.tcsetpgrp(0, os.getpgrp())
    signal.pthread_sigmask(signal.SIG_SETMASK, mask)


def _check_shell_output(rule: dict, item_id: str) -> list[TestResult]:
    name = f"shell_output:{rule['cmd']}"
    shell = os.environ.get("SHELL", "/bin/bash")
    try:  # -ilc: login + interactive, so the student's real rc file is loaded
        out = subprocess.run([shell, "-ilc", rule["cmd"]], capture_output=True, text=True,
                             stdin=subprocess.DEVNULL, timeout=SHELL_TIMEOUT).stdout
        out = _ESCAPES.sub("", out)  # rc files / terminal integration can prepend escape codes
    except subprocess.TimeoutExpired:
        return _result(rule, name, False, f"`{rule['cmd']}` took longer than {SHELL_TIMEOUT}s (is your rc file hanging?)")
    except OSError as e:
        return _result(rule, name, False, f"could not run {shell}: {e}")
    finally:
        _take_terminal_back()
    return _result(rule, name, re.search(rule["expect"], out, re.M) is not None,
                   f"`{rule['cmd']}` printed {out.strip()!r}, expected /{rule['expect']}/", say_found=False)


def _check_command_exists(rule: dict, item_id: str) -> list[TestResult]:
    cmd = rule["command"]
    probe = {"type": "shell_output", "cmd": f"command -v {cmd} >/dev/null 2>&1 && echo TL_FOUND", "expect": "^TL_FOUND$",  # sentinel: rc files may print noise
             "message": rule.get("message", f"`{cmd}` is not installed (or not on your PATH)")}
    return [TestResult(name=f"command_exists:{cmd}", passed=r.passed, message=r.message)
            for r in _check_shell_output(probe, item_id)]


# ---------------------------------------------------------------------------
# Dispatch table
# ---------------------------------------------------------------------------

RuleHandler = Callable[[dict, str], list[TestResult]]

RULE_HANDLERS: dict[str, RuleHandler] = {
    "path_exists":    _check_path_exists,
    "path_absent":    _check_path_absent,
    "file_contains":  _check_file_contains,
    "file_mode":      _check_file_mode,
    "answer_equals":  _check_answer_equals,
    "shell_output":   _check_shell_output,
    "command_exists": _check_command_exists,
}


class ShellVerifier(BaseVerifier):
    """Run the `shell_checks.rules` of the matching curriculum item."""

    def verify(self, exercise_path: str) -> VerifyResult:
        item = find_item_spec(ROOT, exercise_path)
        if not item or not item.get("shell_checks"):
            return VerifyResult(exercise_path=exercise_path, syntax_ok=True,
                                syntax_error="No shell_checks defined for this exercise in curriculum.yaml")
        tests: list[TestResult] = []
        for rule in item["shell_checks"].get("rules", []):
            handler = RULE_HANDLERS.get(rule.get("type"))
            if handler is None:
                tests.append(TestResult(f"unknown rule: {rule.get('type')}", False,
                                        f"No handler for rule type {rule.get('type')!r}"))
                continue
            try:
                tests.extend(handler(rule, item["id"]))
            except KeyError as e:
                tests.append(TestResult(rule["type"], False, f"rule is missing required field {e}"))
        return VerifyResult(exercise_path=exercise_path, syntax_ok=True, tests=tests)
