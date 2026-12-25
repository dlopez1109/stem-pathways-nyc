"""Loads styles/redesign.css, the look of the whole site since December 2026.

The older styles in app.py use "!important" almost everywhere, with very long
selectors. To win without repeating that, the redesign goes in a CSS layer:
an "!important" rule inside a layer beats every "!important" rule outside one,
whatever its selector. redesign.css is written as plain CSS, and
``strengthen`` adds the "!important" here.

Left plain on purpose: custom properties, @keyframes, @font-face, and rules
that start with ".sp-js" (the starting state of animations, which has to give
way to the animation).
"""

from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

STYLE_PATH = Path(__file__).resolve().parent / "styles" / "redesign.css"
_PLAIN_BLOCKS = ("@keyframes", "@font-face", "@property")


def strengthen(css):
    """Add "!important" to every declaration that needs it."""

    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    out, stack, text, quote = [], [], "", ""

    def declaration(part):
        if (
            ":" not in part
            or "!important" in part
            or part.strip().startswith("--")
            or any(block.startswith(_PLAIN_BLOCKS) or block.startswith(".sp-js") for block in stack)
        ):
            return part
        return part.rstrip() + " !important"

    for char in css:
        if quote:
            text += char
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
            text += char
        elif char == "{":
            stack.append(text.strip())
            out.append(text + "{")
            text = ""
        elif char in ";}":
            out.append(declaration(text) + char)
            text = ""
            if char == "}" and stack:
                stack.pop()
        else:
            text += char
    return "".join(out) + text


@lru_cache(maxsize=1)
def redesign_css():
    css = STYLE_PATH.read_text(encoding="utf-8")
    return "\n@layer sp-redesign {\n" + strengthen(css) + "\n}\n"
