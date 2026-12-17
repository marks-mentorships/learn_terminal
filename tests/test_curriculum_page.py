"""The curriculum page must use relative links: on WSL a Windows browser opens it
and cannot resolve file:///home/... URIs."""

import re

from cli import main


def test_curriculum_page_links_are_relative_and_resolve(monkeypatch):
    opened = []
    monkeypatch.setattr(main.webbrowser, "open", opened.append)
    main.curriculum()

    page = (main.ROOT / "curriculum.html").read_text(encoding="utf-8")
    assert "file://" not in page
    refs = [a or b for a, b in re.findall(r'(?:href|src)="([^"]+)"|url\("([^"]+)"\)', page)]
    assert len(refs) > 2  # lessons + cover + font
    for ref in refs:
        assert (main.ROOT / ref).exists(), ref
    assert opened == [(main.ROOT / "curriculum.html").resolve().as_uri()]
