#!/usr/bin/env python3
"""Number the theorem-like environments of the paper as amsart would.

Usage: python -I number.py PAPER_DIR
Reads main.tex for the \\input order; all of theorem, proposition, lemma,
corollary, definition, remark share one counter reset at each \\section.
maintheorem / maincorollary are lettered and unnumbered. Reads only; runs nothing.
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
main = (root / "main.tex").read_text(encoding="utf-8", errors="replace")
order = []
appendix_at = None
for m in re.finditer(r"\\(input\{([^}]+)\}|appendix\b)", main):
    if m.group(0).startswith("\\appendix"):
        appendix_at = len(order)
    elif m.group(2) != "macros.tex":
        order.append(m.group(2))

envs = "theorem|proposition|lemma|corollary|definition|remark"
sec = 0
long_lines = []
for idx, rel in enumerate(order):
    path = root / rel
    lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    cnt = 0
    secname = None
    for ln, line in enumerate(lines, 1):
        if len(line) > 2000:
            long_lines.append((rel, ln, len(line), line[-70:]))
        if re.match(r"\\section\{", line):
            sec += 1
            cnt = 0
            if appendix_at is not None and idx >= appendix_at:
                secname = "A" if sec - appendix_at_sec == 1 else chr(ord("A") + sec - appendix_at_sec - 1)
            else:
                secname = str(sec)
            print(f"\n== Section {secname}: {rel}:{ln} {line[:90]}")
        m = re.match(r"\\begin\{(" + envs + r")\}(\[[^\]]*\])?", line)
        if m:
            cnt += 1
            label = ""
            for look in lines[ln - 1: ln + 2]:
                lm = re.search(r"\\label\{([^}]+)\}", look)
                if lm:
                    label = lm.group(1)
                    break
            print(f"  {m.group(1).capitalize()} {secname}.{cnt}  [{label}]  {rel}:{ln}  {m.group(2) or ''}")
        m = re.match(r"\\begin\{(maintheorem|maincorollary)\}\{(\w)\}", line)
        if m:
            print(f"  {'Theorem' if m.group(1) == 'maintheorem' else 'Corollary'} {m.group(2)}  {rel}:{ln}")
    if appendix_at is not None and idx == appendix_at - 1:
        appendix_at_sec = sec

print("\nLines longer than 2000 characters (file, line, length, last 70 chars):")
for t in long_lines:
    print("  ", t)
