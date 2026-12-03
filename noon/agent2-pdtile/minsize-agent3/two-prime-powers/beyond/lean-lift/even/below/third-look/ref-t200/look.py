# look.py KEY WIDTH STEM [STEM ...]: every place of each stem in a text (line breaks taken out), with WIDTH characters around it.
import re, sys
B = '/home/agent3/lean/lift-check/even/below/'
src = {
 'sa': B + 'sa/result.final.md', 'R': B + 'r/result.final.md', 'J': B + 'j/result.final.md',
 'T26': B + 't26/result.final.md', 'T24': '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md',
 'ta-1': B + 'report-referee-t200-ta.md', 'tb-1': B + 'report-referee-t200-tb.md',
 'ta-2': B + 'report-referee-t200-ta-2.md', 'tb-2': B + 'report-referee-t200-tb-2.md',
 'old': B + 't200/result.as-at-second-look.md', 'new': B + 't200/result.final.md',
 'ret': B + 't200/result.as-returned.md', 'msg': B + 'message-t200-last.txt',
 'l1': B + 'l1/result.final.md', 'n1': B + 'n1/result.final.md', 'l2a': B + 'l2a/result.final.md',
 'l2b': B + 'l2b/result.final.md', 'e': B + 'e/result.final.md', 'sb': B + 'sb/result.final.md',
 'last': B + 'report-t200-last.md',
}
key, width = sys.argv[1], int(sys.argv[2])
t = open(src.get(key, key), encoding='utf-8').read()
t = re.sub(r'\s+', ' ', t.replace('\\*', '*').replace('\\|', '|'))
for stem in sys.argv[3:]:
    hits = [m.start() for m in re.finditer(re.escape(stem), t)]
    print('=== %s: "%s": %d places' % (key, stem, len(hits)))
    for h in hits:
        print('  @%d: …%s…' % (h, t[max(0, h - width):h + len(stem) + width]))
