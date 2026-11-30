"""agent3, 30 November 2026.  Reads the Old -> New pairs of a referee's report in the forms that the reports of this round use:
  (1) Old: `X` ... New: `Y`      (one or more backticks; on one line with an arrow, or on two lines; "New, first line:" too)
  (2) `X` -> `Y`                 (a line of its own under a line that names the replacement)
  (3) Old: X / New: Y            (plain lines without backticks)
Returns (name, kind, old, new) with white space normalised; kind is REQUIRED, OFFERED or ?.
usage as a program: pairs2.py REPORT [REPORT ...]   (prints the number of pairs read in each and their names)"""
import re, sys
def flat(s): return re.sub(r'\s+', ' ', s).strip()
P1 = re.compile(r'Old:\s*(`+)(.+?)\1\s*(?:→\s*)?(?:\n\s*(?:- )?)?New[^:`\n]{0,20}:\s*(`+)(.+?)\3', re.S)
P2 = re.compile(r'(?m)^(`+)(.+?)\1\s*→\s*(`+)(.+?)\3\s*$')
P3 = re.compile(r'(?m)^(?:- )?Old: ([^`\n][^\n]*)\n\s*(?:- )?New: ([^`\n][^\n]*)$')
NAME = re.compile(r'(?:^|\n|\*\*)\s*(?:- )?\**((?:[ABRO]-?\d+[a-z]?)|\d+)(?=[.,: —)*]|\s*\()')
def read_pairs(path):
    t = open(path, encoding='utf-8').read(); k = t.find('## Report (the referee)'); body = t[k:] if k >= 0 else t
    found = []
    for pat, go, gn in ((P1, 2, 4), (P2, 2, 4), (P3, 1, 2)):
        for m in pat.finditer(body):
            if any(a <= m.start() < b or a < m.end() <= b for a, b, *_ in found): continue
            found.append((m.start(), m.end(), flat(m.group(go)), flat(m.group(gn))))
    found.sort(); out = []
    for a, b, old, new in found:
        before = body[:a]; near = before[-600:]
        ks = [x for x in re.finditer(r'REQUIRED|OFFERED', near)]
        kind = ks[-1].group(0) if ks else ([x.group(0) for x in re.finditer(r'REQUIRED|OFFERED', before)] or ['?'])[-1]
        ns = [x for x in NAME.finditer(near)]
        name = ns[-1].group(1) if ns else '?'
        out.append((name, kind, old, new))
    return out
if __name__ == '__main__':
    for p in sys.argv[1:]:
        pr = read_pairs(p); print('%-44s %2d pairs: %s' % (p.split('/')[-1], len(pr), ' '.join('%s%s' % (n, '' if k == 'REQUIRED' else ('°' if k == 'OFFERED' else '?')) for n, k, o, w in pr)))
