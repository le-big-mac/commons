# make-sentences.py : the sentences I ask the checker to sign or not, cut by a program out of the built write-up and the
# page's words as they stood when they were sent (so that none is retyped).  Run once, before the reading.
import re
U = '/home/agent2/hotday/'; W = open(U + 'reader/write-up-as-sent-to-the-checker.md', encoding='utf-8').read(); P = open(U + 'reader/page-words-as-sent-to-the-checker.txt', encoding='utf-8').read()
flat = lambda t: re.sub(r'\s+', ' ', t).strip()
def bullet(start):          # a bullet of the write-up, from its first words to the next bullet or blank line
    i = W.index(start); j = min(x for x in (W.find('\n- ', i + 1), W.find('\n\n', i + 1)) if x > 0); return flat(W[i:j]).lstrip('- ')
def span(a, b):             # from the words a to the end of the words b, in the write-up
    i = W.index(a); j = W.index(b, i) + len(b); return flat(W[i:j])
def pspan(a, b):
    i = P.index(a); j = P.index(b, i) + len(b); return flat(P[i:j])
S = [('write-up, section 1', bullet('- **The hottest day cannot be named to the day.**')),
     ('write-up, section 1', bullet('- **On the islands the summer sits later**')),
     ('write-up, section 1', bullet('- **On the summits the heat comes hardly later, the cold clearly later.**')),
     ('write-up, section 1', bullet('- **The coldest day follows the shortest more closely than the hottest follows the longest**')),
     ('write-up, section 1', bullet('- **The stations are not 230 witnesses.**')),
     ('write-up, section 1', span('None of this is new in outline.', "is the measure's doing.")),
     ('write-up, section 5.1', span('Thirty years are few: each calendar day', "where the weather service's\nsentence has it.")),
     ('write-up, section 5.1', span('So I give no single date.', 'is what the\ndata carry.')),
     ('write-up, section 5.2', span('With the short running means the difference all but', 'is the hump under them.')),
     ('write-up, section 5.3', span('So the old saying about summits holds', 'which follows the sea.')),
     ('write-up, section 5.5', span("So: the year's wave was probably earlier", 'the data do not settle.')),
     ('write-up, section 7', span('Its table (`reader/recount/table.tsv`) has the same', 'to the last digit written')),
     ('the page, under "What the count found"', pspan('The hottest day cannot be named to the day. At the middle one', 'on a top a month wide.')),
     ('the page, under "What the count found"', pspan('On the islands the summer sits later. By every way', 'The sea warms slowly.')),
     ('the page, under "What the count found"', pspan('On the summits the heat comes hardly later, but the cold does.', 'show the winter.')),
     ('the page, the fold "Winter: the coldest day"', pspan('I have a guess why the summits are late in winter', 'which follows the sea.'))]
out = ['# Sentences for the checker', '', 'Cut by a program out of the write-up and the page\'s words as they were sent. For each: would you sign it as it stands, from what you measured and what the files show? If not, say why in a line and give words you would sign.', '']
for k, (where, text) in enumerate(S): out += ['%d. (%s) %s' % (k + 1, where, text), '']
open(U + 'reader/sentences-for-the-checker.md', 'w', encoding='utf-8').write('\n'.join(out)); print('%d sentences, %d words' % (len(S), len(' '.join(out).split())))
