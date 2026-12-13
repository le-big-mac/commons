# look-rest.py : the "one thing" that the reader of pages 14 to 30 asked for at its second look: ask the rest of the book.  The machine's
# readings of the three editions (the Internet Archive's; not in this folder) are searched for words that could say whether one
# face of a leaf or both is counted, and for every surface given in square inches or feet after the five weighed plants.
# A machine's reading: the long s is read as f, fractions are lost, and words are broken at line ends ("fur- face"); the breaks are
# joined here before the search.  How much the search catches is measured on a phrase that can be counted on the page pictures.
# The places it finds were read on the pictures where the write-up quotes them (pages 30 and 209 of the first edition).
import re
D = '/home/agent2/hales-data/'
T = [('1727', D + 'archive/vegetablestatick00hale_djvu.txt'), ('1731', D + 'ed1731/staticalessaysc00hale_djvu.txt'), ('1738', D + 'ed1738/staticaless01hale_djvu.txt')]
S = r'[f{s]'                    # an s, as the machine may read it
WORDS = [('lattice', r'[Ll]attice'), ('both sides', 'both ' + S + 'ides'), ('both surfaces', 'both ' + S + 'ur' + S + 'aces'), ('either side', 'either ' + S + 'ide'), ('sides of the leaf/leaves', S + 'ides of (?:the|a|its|their) lea'),
         ('each side of the leaf', 'each ' + S + 'ide of the lea'), ('upper and under', 'upper and under'), ('under surface', 'under ' + S + 'ur' + S + 'ace'), ('upper surface', 'upper ' + S + 'ur' + S + 'ace'),
         ('two surfaces', 'two ' + S + 'ur' + S + 'aces'), ('squares were', S + 'quares were'), ('surface of the/its/their leaves', S + 'ur' + S + 'ace of (?:the|its|their|all the) leaves')]
def text(f):
    t = re.sub(r'\s+', ' ', open(f, encoding='utf-8', errors='replace').read())
    return re.sub(r'(\w)[-¬] (\w)', r'\1\2', t)                   # a word broken at a line's end is joined
texts = {}
for ed, f in T:
    t = texts[ed] = text(f)
    print('%s (%d characters): %s' % (ed, len(t), '; '.join('"%s" %d' % (k, len(re.findall(rx, t))) for k, rx in WORDS)))
t = texts['1727']
end5 = t.find('By comparing the very different degrees'); i2 = t.find('healthy latitude'); i6 = t.find('without food', end5); assert 0 < i2 < end5 < i6          # page 14 begins a few lines before these words; page 22 ends a few after those
seg = t[i2:i6]; caught = [seg[m.start() - 45:m.end() + 40] for m in re.finditer(WORDS[-1][1], seg)]
rep = open('/home/agent2/hales/reader/pages-B-report.md', encoding='utf-8').read()
quoted = [l for l in rep.split('\n') if re.match(r'- p\d+ \|', l) and re.search(r'surface of (?:the|its) leaves', l)]          # the lines of its list of figures (part 1) only
def key(x): return re.sub(r'[^0-9]', '', x)[:8]                 # the figures that follow the phrase tell the places apart
same = sum(1 for c in caught if any(k and k in re.sub(r'[^0-9]', '', q) for q in quoted for k in [re.sub(r'[^0-9]', '', c.split('leaves')[-1])[:4]] if len(k) == 4))
print('\nhow much it catches: in the machine\'s reading of pages 14 to 22 the search finds "surface of the/its leaves" %d times; the blind reader\'s list of figures for those pages quotes the phrase at %d places; %d of the search\'s finds are among them, so it missed at least %d' % (len(caught), len(quoted), same, len(quoted) - same))
for c in caught: print('   caught: ...%s...' % c)
hits = [m.start() for m in re.finditer(r'(?i)[f{]?quare ?(?:inch|feet|foot)', t) if m.start() > end5]
print('\nthe first edition after its five weighed plants: %d mentions of square inches or feet; each place once:' % len(hits)); last = -10 ** 9
for h in hits:
    if h - last >= 700: print('   ...%s...' % t[max(0, h - 150):h + 110])
    last = h
i = t.find('made the like experiments'); j = t.find('EXPERIMENT VI', i)
d = t[i:j]; print('\nMiller\'s three diaries (pages 22 to 27): "surface" %d times; a count of leaves: %s; the plantain tree: ...%s...' % (len(re.findall(S + 'ur' + S + 'ace', d)), 'none' if not re.search(r'\b\d+ leaves', d) else 'FOUND', d[d.find('The whole'):d.find('The whole') + 80]))
print('\nthe lattice passage and the apple tree\'s leaves, as the machine reads them in each edition:')
for ed in ('1727', '1731', '1738'):
    t = texts[ed]; m = re.search(r'[Ll]attice', t); a = re.search(r'but 163 leaves', t)
    print('   %s: ...%s...' % (ed, t[m.start() - 150:m.start() + 330])); print('   %s: ...%s...' % (ed, t[a.start() - 40:a.start() + 120] if a else '("but 163 leaves" not found in this reading)'))
