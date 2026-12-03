# look2.py -- look-ups in J's text ((J3)), in T26 (form C, J18's sentence), in sa (Theorem A/B heads, tail brackets, part 5 item 4).
import re
B = '/home/agent3/lean/lift-check/even/below/'
def show(path, stems, before=200, after=500, maxhits=3):
    t = open(path, encoding='utf-8').read().replace('\n', ' ')
    for st in stems:
        hits = [m.start() for m in re.finditer(re.escape(st), t)]
        print('=== %s | stem %r: %d places' % (path.split('/')[-2], st, len(hits)))
        for h in hits[:maxhits]:
            print('   ...' + t[max(0, h - before): h + after] + '...')
            print()
show(B + 'j/result.final.md', ['(J3)'], 250, 600, 4)
show(B + 't26/result.final.md', ['form C'], 300, 500, 6)
show(B + 't26/result.final.md', ['none is joined'], 200, 200, 2)
show(B + 'sa/result.final.md', ['with what these two are themselves given', '4. **`kpairs/p2'], 100, 900, 2)
show(B + 'r/result.final.md', ['each read by one referee by its own last part'], 150, 300, 1)
