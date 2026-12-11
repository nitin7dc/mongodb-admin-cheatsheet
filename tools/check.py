#!/usr/bin/env python3
"""Check that index.html is sound. Run before opening a pull request:

    python3 tools/check.py

Exits with an error if any of these fail:
  - every tag is closed, in the right order
  - no id is used twice, and every #link points at an id that exists
  - every section and sub-heading appears in the sidebar
  - every local file the page links to exists
  - tools/format.py has been run (it would change nothing)

Needs Python 3 and nothing else.
"""

import pathlib
import re
import subprocess
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
VOID = {"meta", "link", "br", "img", "hr", "input", "base", "source", "wbr"}


class Nesting(HTMLParser):
    def __init__(self):
        super().__init__()
        self.open = []
        self.problems = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.open.append((tag, self.getpos()[0]))

    def handle_endtag(self, tag):
        if not self.open or self.open[-1][0] != tag:
            expected = self.open[-1][0] if self.open else "nothing"
            self.problems.append("line %d: </%s> closes <%s>" % (self.getpos()[0], tag, expected))
        else:
            self.open.pop()


def main():
    html = PAGE.read_text(encoding="utf-8")
    problems = []

    nesting = Nesting()
    nesting.feed(html)
    problems += nesting.problems
    problems += ["line %d: <%s> is never closed" % (line, tag) for tag, line in nesting.open]

    ids = re.findall(r'\bid="([^"]+)"', html)
    problems += ["id used more than once: " + i for i in sorted({i for i in ids if ids.count(i) > 1})]

    anchors = set(re.findall(r'href="#([^"]+)"', html))
    problems += ["link to missing id: #" + a for a in sorted(anchors - set(ids))]

    nav = html[html.index("<nav") : html.index("</nav>")]
    in_nav = set(re.findall(r'href="#([^"]+)"', nav))
    headings = re.findall(r'<section id="([^"]+)"', html) + re.findall(r'<h3 id="([^"]+)"', html)
    problems += ["heading missing from the sidebar: #" + h for h in headings if h not in in_nav]
    problems += ["sub-heading without an id: " + h for h in re.findall(r"<h3>(.*?)</h3>", html)]

    for target in re.findall(r'(?:href|src)="([^"#:]+)"', html):
        if not (ROOT / target).exists():
            problems.append("linked file does not exist: " + target)

    formatted = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "format.py"), "--check"], capture_output=True, text=True
    )
    if formatted.returncode != 0:
        problems.append("tools/format.py has not been run: " + formatted.stdout.strip())

    rows = len(re.findall(r'<div class="cmd[ "]', html))
    if problems:
        print("%d problem(s) in index.html:" % len(problems))
        for problem in problems:
            print("  - " + problem)
        sys.exit(1)
    print("index.html is sound: %d command rows, %d ids, %d internal links" % (rows, len(ids), len(anchors)))


if __name__ == "__main__":
    main()
