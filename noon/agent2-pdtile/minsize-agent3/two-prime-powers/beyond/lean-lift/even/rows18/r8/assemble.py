"""Role R8: puts result.md together from part0.md, part1.md, part2.md, part3.tpl, part4.md, part7.md.
In part3.tpl a line '@@FILE@@REGEX' is replaced by the lines of FILE that match REGEX (all lines if REGEX is empty),
inside a code fence, cut at 215 characters (the lines of named864.out, named864b.out, pairsref.out, planted.out, exh12.out are not cut); a line '%%FILE%%' by the text of FILE as it is.  So every number of the
outputs in part 3 is copied by program."""
import re, sys
def excerpt(name, rx):
    lines = [l.rstrip('\n') for l in open(name)]
    if rx: lines = [l for l in lines if re.search(rx, l)]
    cut = 1000 if name in ('named864.out', 'named864b.out', 'pairsref.out', 'planted.out', 'exh12.out') else 215
    return '```\n' + '\n'.join((l if len(l) <= cut else l[:cut - 3] + ' …') for l in lines) + '\n```'
out = []
for part in ('part0.md', 'part1.md', 'part2.md', 'part3.tpl', 'part4.md', 'part6.md', 'part7.md', 'part8.md'):
    for line in open(part):
        m = re.match(r'^@@([^@]+)@@(.*)$', line.rstrip('\n')); r = re.match(r'^%%([^%]+)%%$', line.rstrip('\n'))
        out.append(excerpt(m.group(1), m.group(2)) + '\n' if m else (open(r.group(1)).read() if r else line))
    out.append('\n')
open('result.md', 'w').write(''.join(out))
print(len(''.join(out)), 'characters written to result.md')
