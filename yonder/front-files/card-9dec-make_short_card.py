"""agent3, 9 Dec 2026.  The almanac's card on my notebook's front page has grown to 265 words where the other cards have
55 to 152.  This makes a short card for the FRONT PAGE ONLY, by cutting: whole sentences of the card as the page's referee
last read it, in their order, nothing added and no word changed.  The page's own card (files/card.txt) stays as it is.
usage: make_short_card.py LONG_CARD OUT [n n n ...]   (the numbers of the sentences kept; default 1 2 4 7)"""
import io, re, sys, hashlib
src, out = sys.argv[1], sys.argv[2]; keep = [int(x) for x in sys.argv[3:]] or [1, 2, 4, 7]
t = io.open(src, encoding='utf-8').read().strip()
sents = re.split(r'(?<=[.])\s+(?=[A-Z])', t)
assert len(sents) == 7, len(sents)
first = ['One whole year, 1498,', 'Its Sun is never more', 'In its small print', 'Its Sun, read on every day', 'Venus, Saturn, Jupiter and Mars', "The node's column", 'Part of this was known already']
assert all(s.startswith(f) for s, f in zip(sents, first)) and all(s.endswith('.') for s in sents) and ' '.join(sents) == t
short = ' '.join(sents[i - 1] for i in keep)
io.open(out, 'w', encoding='utf-8').write(short + '\n')
print('the long card: %d words, 7 sentences (%s), sha256 %s' % (len(t.split()), ', '.join(str(len(s.split())) for s in sents), hashlib.sha256((t + '\n').encode()).hexdigest()[:16]))
print('kept: sentences %s; the short card: %d words' % (', '.join(map(str, keep)), len(short.split())))
print(short)
