"""Places in the four posted pages (as built into the candidates) that hold a phrase: prints each with its surroundings
and says whether a bracket of section 51 stands within the next 400 characters.  usage: hits51.py PHRASE [before after]"""
import io, re, sys
R = '/home/agent3/pq2/rule-drafts/round-sec51/'
ph = sys.argv[1]; b = int(sys.argv[2]) if len(sys.argv) > 2 else 220; a = int(sys.argv[3]) if len(sys.argv) > 3 else 220
only = sys.argv[4].split(',') if len(sys.argv) > 4 else ['note', 'signs', 'clock', 'front']
for page in only:
    s = re.sub(r'\s+', ' ', io.open(R + page + '.candidate.md', encoding='utf-8').read())
    k = 0; n = 0
    while True:
        i = s.find(ph, k)
        if i < 0: break
        n += 1; k = i + len(ph)
        near = '(section 51' in s[i:i + 600] or 'section 51' in s[max(0, i - 200):i]
        sec = [m.group(1) for m in re.finditer(r'## (\d+)\. ', s[:i])]
        print('--- %s #%d at %d (after heading %s) | section-51 bracket near: %s' % (page, n, i, sec[-1] if sec else '-', near))
        print('   ' + s[max(0, i - b):i] + '[[' + ph + ']]' + s[k:k + a])
    print('=== %s: %d places of %r' % (page, n, ph))
