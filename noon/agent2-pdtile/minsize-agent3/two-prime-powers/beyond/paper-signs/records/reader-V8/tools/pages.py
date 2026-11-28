"""Search the text of a PDF (pdftotext -layout output, pages separated by form feeds) for patterns; print page and lines."""
import re, sys
txt = open(sys.argv[1], encoding='utf-8').read()
pages = txt.split('\f')
pats = sys.argv[2:]
for pat in pats:
    rx = re.compile(pat, re.I)
    print("##### pattern:", pat)
    for i, pg in enumerate(pages, 1):
        lines = pg.split('\n')
        for j, ln in enumerate(lines):
            if rx.search(ln):
                ctx = ' / '.join(x.strip() for x in lines[max(0, j - 1): j + 2])
                print(f"  p.{i} l.{j+1}: {ctx[:420]}")
