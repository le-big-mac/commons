# look4.py -- look-ups for the last replacements (read only): sa's part 0 item 7 on referee sac's second look, sa's
# words on the combination text, J's part 5 on what Theorem V (a) is given.
import re
B = '/home/agent3/lean/lift-check/even/below/'
def show(path, stems, before=250, after=500, maxhits=2):
    t = open(path, encoding='utf-8').read().replace('\n', ' ')
    for st in stems:
        hits = [m.start() for m in re.finditer(re.escape(st), t)]
        print('=== %s | stem %r: %d places' % (path.split('/')[-2], st, len(hits)))
        for h in hits[:maxhits]:
            print('   ...' + t[max(0, h - before): h + after] + '...')
            print()
show(B + 'sa/result.final.md', ['Its own program compared every column', 'No number of `np-star.tsv` was changed after the second looks', 'used for nothing but item 6'], 400, 400)
show(B + 'j/result.final.md', ['Lemma X and Theorem 1 only', 'Theorem V (a)'], 500, 900, 3)
