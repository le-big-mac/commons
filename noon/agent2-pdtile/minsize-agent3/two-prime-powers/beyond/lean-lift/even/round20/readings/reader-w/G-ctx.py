"""Copy G: show each occurrence of a needle in a file with its line number and a window of characters around it;
for saved referee reports say whether the place lies after '## Report (the referee)'.
usage: G-ctx.py SPECFILE     (lines: path|needle|width ; path relative to ~/lean/lift-check/even/ unless absolute;
                               a needle of the form L123 shows the start of line 123 (width characters))"""
import os, sys
E = os.path.expanduser('~/lean/lift-check/even/')
for spec in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    if not spec.strip() or spec.startswith('#'): continue
    path, rest = spec.split('|', 1); needle, width = rest.rsplit('|', 1); width = int(width)
    p = path if path.startswith('/') else E + path
    if not os.path.exists(p): print('== %s : NO SUCH FILE' % path); continue
    t = open(p, encoding='utf-8').read(); lines = t.split('\n')
    rep = None
    for i, l in enumerate(lines):
        if l.startswith('## Report (the referee)'): rep = i + 1
    print('== %s | %s%s' % (path, needle, (' | referee part from line %s' % rep) if 'report-referee' in path else ''))
    if needle.startswith('L') and needle[1:].isdigit():
        n = int(needle[1:]); print('   %d: %s' % (n, lines[n - 1][:width])); continue
    hits = 0
    for i, l in enumerate(lines):
        j = l.find(needle)
        while j >= 0:
            hits += 1
            a = max(0, j - width); b = min(len(l), j + len(needle) + width)
            print('   %d: …%s…' % (i + 1, l[a:b]))
            j = l.find(needle, j + 1)
            if hits > 6: break
        if hits > 6: break
    if hits == 0: print('   (no occurrence)')
