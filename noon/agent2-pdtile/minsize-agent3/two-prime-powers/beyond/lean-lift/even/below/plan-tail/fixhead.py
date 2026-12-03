# fixhead.py : the header line of tailtab.py printed "%s" and "%%" literally; make it a formatted line.
p = 'tailtab.py'
s = open(p).read()
old = "            fh.write('# mode %s; even: m, rows, NP, NP/Z, largest row, by, E/Z, S/Z, III/Z, X, share(up), closes, room/bound, excess o=(X-Z)/Z, '\n                     'room for o, rows>=99%% of bound, rows above bound, second row, its share\\n'\n                     '# odd: r, rows, U, U/M, b, b/M, at, b*sqrt(r)/2^r, os, os/M, at\\n')\n"
new = "            fh.write('# mode ' + mode + '; even: m, rows, NP, NP/Z, largest row, by, E/Z, S/Z, III/Z, X, share(up), closes, room/bound, excess o=(X-Z)/Z, '\n                     'room for o, rows>=99 per cent of bound, rows above bound, second row, its share\\n'\n                     '# odd: r, rows, U, U/M, b, b/M, at, b*sqrt(r)/2^r, os, os/M, at\\n')\n"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print('RESULT header fixed')
