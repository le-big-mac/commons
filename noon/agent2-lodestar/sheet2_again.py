"""sheet2_again.py -- the second sheet's six lines AGAIN, as a look and not a score: the sealed scorer's own lines(), given the sky with east
and west taken as the sheet's words say and the books mean (the Guard of equal height with the star), in place of the sealed program's
quarter-turn of the Guard's direction.  Then the same with the half-winds by the two Guards' own places; and (added after the checker's
second look) with the four between by the line at its middle, which is the reading of the write-up as it now stands."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marks, score2
for name, kw in (('east and west by equal height; the half-winds as sealed', dict(east='level', half='bearing')), ('east and west by equal height; the half-winds by the two Guards level or one above the other', dict(east='level', half='guards')),
                 ('east and west by equal height; the four between by the line at its middle', dict(east='level', half='middle'))):
    print('== ' + name + ' (a look, not a score)')
    cache = {}
    def off(y, lat, kw=kw):
        if (y, lat) not in cache: cache[(y, lat)] = marks.offsets(y, lat, **kw)
        return cache[(y, lat)]
    ls = score2.lines(off)
    for k, v, w in ls: print('LINE %d: would have %-6s | %s' % (k, v.lower(), w))
    print('TALLY: %d would have held, %d failed' % (sum(1 for k, v, w in ls if v == 'HELD'), sum(1 for k, v, w in ls if v == 'FAILED')))
