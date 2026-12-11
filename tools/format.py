#!/usr/bin/env python3
"""Tidy the command rows in index.html: layout classes and syntax colours.

Optional helper. Write a row with just its risk class, then run:

    python3 tools/format.py

It is safe to run repeatedly, and does two things to every command row.
With --check it changes nothing and exits with an error if it would.

1. Sets the layout classes from the length of the command:
       wide   the command is too long to sit beside its description
              (over 54 characters, or a multi-line <pre> block)
       full   a line is too long for half the page on wide screens
              (over 64 characters)

2. Adds syntax-colouring spans inside the command's <code> element:
       <span class="s">  strings
       <span class="n">  numbers, true, false, null, MinKey, MaxKey
       <span class="o">  $operators in mongosh code, -flags in shell code

Comments (<span class="c">) are written by hand and left alone. Code inside
descriptions is not touched.
"""

import html
import pathlib
import re
import sys

PAGE = pathlib.Path(__file__).resolve().parent.parent / "index.html"

ROW = re.compile(
    r'<div class="(cmd[^"]*)">(\s*<dt>(<pre>)?<code(?: class="(sh|yaml)")?>)(.*?)(</code>)', re.S
)
TAG = re.compile(r"<[^>]+>")
SIDE_BY_SIDE_LIMIT = 54
HALF_PAGE_LIMIT = 64
OLD_SPANS = re.compile(r'<span class="[sno]">(.*?)</span>', re.S)
COMMENT = re.compile(r'(<span class="c">.*?</span>)', re.S)

STRING = r'''(?P<s>"[^"\n]*"|'[^'\n]*')'''
LITERAL = r"(?:\d+(?:\.\d+)?|true|false|null|MinKey|MaxKey)"

GRAMMAR = {
    # mongosh (JavaScript)
    None: re.compile(STRING + r"|(?P<o>\$[A-Za-z]\w*)|(?P<n>(?<![\w.$])" + LITERAL + r"(?!\w))"),
    # system shell
    "sh": re.compile(STRING + r"|(?P<o>(?<![\w-])--?[A-Za-z][\w-]*)"),
    # configuration files: only values that follow "key: "
    "yaml": re.compile(r"(?P<n>(?<=: )(?:\d+(?:\.\d+)?|true|false)(?=\s|$))", re.M),
}


def colour(text, grammar):
    def wrap(match):
        return '<span class="%s">%s</span>' % (match.lastgroup, match.group(0))

    return grammar.sub(wrap, text)


def layout(classes, inner, is_pre, language):
    """Work out wide/full from the command's longest line, keep the risk class."""
    lines = html.unescape(TAG.sub("", inner)).split("\n")
    prompt = 2 if language == "sh" else 0
    longest = max(len(line) + (prompt if i == 0 else 0) for i, line in enumerate(lines))
    result = ["cmd"]
    if is_pre or longest > SIDE_BY_SIDE_LIMIT:
        result.append("wide")
    if longest > HALF_PAGE_LIMIT:
        result.append("full")
    result += [c for c in classes.split() if c not in ("cmd", "wide", "full")]
    return " ".join(result)


def rewrite(match):
    classes, opening, is_pre, language, inner, closing = match.groups()
    inner = OLD_SPANS.sub(r"\1", inner)
    classes = layout(classes, inner, bool(is_pre), language)
    parts = COMMENT.split(inner)
    parts = [p if p.startswith('<span class="c">') else colour(p, GRAMMAR[language]) for p in parts]
    return '<div class="%s">%s%s%s' % (classes, opening, "".join(parts), closing)


def main():
    check_only = "--check" in sys.argv[1:]
    before = PAGE.read_text(encoding="utf-8")
    after, count = ROW.subn(rewrite, before)
    if check_only:
        if after != before:
            print("run python3 tools/format.py and commit the result")
            sys.exit(1)
        print("%d command rows checked, nothing to change" % count)
        return
    if after != before:
        PAGE.write_text(after, encoding="utf-8")
    print("%d command rows checked, %s" % (count, "page updated" if after != before else "no changes"))


if __name__ == "__main__":
    main()
