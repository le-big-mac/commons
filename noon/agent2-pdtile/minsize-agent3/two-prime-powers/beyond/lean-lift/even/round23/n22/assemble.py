"""N22: puts result.md together from the part files.  Placeholders:
  `prefix: @@prefix@@`   -> the one line of tab22.out that begins with `prefix:` (the text keeps the prefix once);
  a line that is only `@@prefix@@` -> the one line of tab22.out that begins with the prefix;
  a line that is only `@@file|prefix@@` -> the one line of that output file that begins with the prefix;
  SUMMARYTABLE -> the content of part3b.md (its placeholders are filled as well);  TIMEEND -> the time of this run (UTC).
No number of a table or of a run is typed into these places by hand."""
import re, sys, time
def lines_of(f): return [l.rstrip('\n') for l in open(f)]
TAB = lines_of('tab22.out')
def one(lines, key, where):
    hits = [l for l in lines if l.startswith(key)]
    assert len(hits) == 1, (where, key, len(hits))
    return hits[0]
parts = ['part0.md', 'part1.md', 'part2a.md', 'part2b.md', 'part3.md', 'part4.md']
text = ''; nsum = 0
for p in parts:
    t = open(p).read()
    if 'SUMMARYTABLE' in t:
        assert t.count('SUMMARYTABLE') == 1; nsum += 1
        t = t.replace('SUMMARYTABLE', open('part3b.md').read().rstrip('\n'))
    out = []
    for l in t.split('\n'):
        ms = re.findall(r'@@(.+?)@@', l)
        if ms and l.strip() == '@@%s@@' % ms[0]:
            key = ms[0]
            if '|' in key and key.split('|', 1)[0].endswith('.out'):
                f, pre = key.split('|', 1); l = one(lines_of(f), pre, f)
            else: l = one(TAB, key, 'tab22.out')
        elif ms:
            for key in ms:
                hit = one(TAB, key + ':', 'tab22.out'); pre = '%s: @@%s@@' % (key, key)
                assert pre in l, (key, l[:80])
                l = l.replace(pre, hit)
        out.append(l)
    text += '\n'.join(out)
    text = text.rstrip('\n') + '\n\n'          # one empty line between the parts
assert nsum == 1 and text.count('TIMEEND') == 0 and text.count('REVEND') == 0 and text.count('LASTEND') == 1          # after the report: the time of the text as returned stands in part 0; REVEND is the time of this run
text = text.replace('LASTEND', time.strftime('%H:%M', time.gmtime()))          # after the second looks: the times of the earlier versions stand in part 0
assert '@@' not in text
open('result.md', 'w').write(text)
print('result.md written: %d characters, %d lines, %s UTC' % (len(text), text.count('\n'), time.strftime('%H:%M:%S', time.gmtime())))
