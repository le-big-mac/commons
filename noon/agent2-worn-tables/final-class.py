"""final-class.py WAYKEY OUT.md NEED.csv KEY=REPORT[,REPORT...] ... -- a copy counts only if a fresh instance classed the four table pages of ITS
FINAL sheet (after every move and every dropped leaf) as pages of the main table.  From every classing so far (each KEY says which six leaves a
sheet showed, each REPORT has the classers' lines) this takes, for every sheet of WAYKEY, the line given for exactly that copy and those six
leaves, and writes them in WAYKEY's numbers (OUT.md); the sheets that no one has classed yet go to NEED.csv."""
import csv, re, sys
waykey, out, need = sys.argv[1:4]; LINES = {}
for pair in sys.argv[4:]:
    key, reps = pair.split('='); K = {int(r['sheet']): r for r in csv.DictReader(open(key))}
    for rep in reps.split(','):
        for m in re.finditer(r'^sheet (\d\d): (a=. b=. c=. d=. e=. f=. \|.*)$', open(rep, encoding='utf-8').read(), re.M):
            r = K[int(m.group(1))]; LINES[(r['identifier'],) + tuple(r[k] for k in 'abcdef')] = m.group(2)
W = sorted(csv.DictReader(open(waykey)), key=lambda r: int(r['sheet'])); n = 0
with open(out, 'w', encoding='utf-8') as f, open(need, 'w') as g:
    g.write('sheet,half,identifier,a,b,c,d,e,f\n')
    for r in W:
        t = (r['identifier'],) + tuple(r[k] for k in 'abcdef')
        if t in LINES: f.write('sheet %02d: %s\n' % (int(r['sheet']), LINES[t])); n += 1
        else: g.write(','.join(r[k] for k in ('sheet', 'half', 'identifier', 'a', 'b', 'c', 'd', 'e', 'f')) + '\n')
print('%d sheets of %d have a line; %d still to be classed' % (n, len(W), len(W) - n))
