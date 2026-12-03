"""make-data.py -- the page's data, from the mended fragments' series in the books (../books-mended.json, ../mended-pairs.csv), the sayings'
words (../fowler19.py).
For each of the nineteen: the true words and the wrong form as Fowler has them, a short name of each, where the true words stand, the two
forms' frequency decade by decade (1800s to 2010s, in thousand-millionths, to three decimals), the wrong and the true frequency in 1900 to
1925 and in 2000 to 2019 (unrounded means: the page rounds a share once), a note where the
saying is counted badly or its wrong form is not Fowler's own (and whether the sentence on its decades follows it), a mark for the table, the order in which the page asks
them ("double sure" first, the others drawn once by a seeded program), and which form stands on the first button (the true form ten times of
nineteen, by a fixed pattern along the order of play in which no three alike follow one another).  Writes data.json."""
import csv, json, os, random, sys
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here); sys.path.insert(0, up)
from fowler19 import PAIRS
SHORT = {1: ('sweat of thy brow', 'sweat of thy face'), 2: ('gild the lily', 'paint the lily'), 3: ('pride … before a fall', 'pride … before destruction'), 4: ('sticking-point', 'sticking-place'),
         5: ('plain unvarnished tale', 'round unvarnished tale'), 6: ('a poor thing, but mine own', 'an ill-favoured thing'), 7: ('putteth on his armour', 'girdeth on his harness'), 8: ('noble minds', 'noble mind'),
         9: ('doubly sure', 'double sure'), 10: ('fresh fields', 'fresh woods'), 11: ('quote Scripture', 'cite Scripture'), 12: ('rotten at the core', 'rotten at the heart'), 13: ('chewing the cud', 'chewing the food'),
         14: ('by the skin of my teeth', 'with the skin of my teeth'), 15: ('baseless fabric of a vision', 'insubstantial pageant faded'), 16: ('rich on forty pounds', 'rich with forty pounds'),
         17: ('convinced against his will', 'complies against his will'), 18: ('small by degrees', 'fine by degrees'), 19: ('Greek meets Greek', 'Greeks joined Greeks')}
WHO = {1: 'Genesis 3:19, in the Bible of 1611', 2: 'Shakespeare, King John', 3: 'Proverbs 16:18, in the Bible of 1611', 4: 'Shakespeare, Macbeth', 5: 'Shakespeare, Othello', 6: 'Shakespeare, As You Like It',
       7: '1 Kings 20:11, in the Bible of 1611', 8: 'Milton, Lycidas', 9: 'Shakespeare, Macbeth', 10: 'Milton, Lycidas', 11: 'Shakespeare, The Merchant of Venice', 12: 'Shakespeare, The Merchant of Venice',
       13: 'Shakespeare, As You Like It', 14: 'Job 19:20, in the Bible of 1611', 15: 'Shakespeare, The Tempest', 16: 'Goldsmith, The Deserted Village', 17: 'Butler, Hudibras', 18: 'Prior, Henry and Emma', 19: 'Lee, The Rival Queens'}
NOTE = {   # what must be said of a saying besides its figures: (words, whether the sentence on its decades follows)
 5: ('Fowler gives only the original here, and no older list I have names a wrong wording: “plain” is my own. It is often printed “a plain, unvarnished tale”, with a comma that this count cannot cross.', False),
 6: ('Counted badly: this wrong wording is nearly always printed with its comma, which the count cannot cross. It is Fowler’s own example of a wrong wording more used than the original.', False),
 15: ('Counted loosely: the wrong wording here is the bare phrase, which is often quoted without “leave not a rack behind”.', False),
 16: ('Fowler gives only the original here; the wrong wording is taken from older lists of misquotations.', True), 17: ('Fowler gives only the original here; the wrong wording is taken from older lists of misquotations.', True),
 19: ('Fowler gives only the original here; the wrong wording is taken from older lists of misquotations.', True)}
MARK = {5: 'wrong form not Fowler’s; counted badly', 6: 'counted badly', 15: 'counted loosely', 16: 'wrong form not Fowler’s', 17: 'wrong form not Fowler’s', 19: 'wrong form not Fowler’s'}
S = json.load(open(os.path.join(up, 'books-mended.json'))); F = {int(r['n']): (r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(os.path.join(up, 'mended-pairs.csv'), encoding='utf-8'))}
def mean(fr, a, b): return sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in fr) / (b - a + 1) * 1e9
rng = random.Random(1926); rest = [i for i in range(19) if i != 8]; rng.shuffle(rest); seq = [8] + rest      # the order of play: "double sure" first, the others as drawn
PATTERN = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0]              # along the order of play: 0 = the true form on the first button (ten times), never three alike running
assert PATTERN.count(0) == 10 and all(len(set(PATTERN[k:k + 3])) > 1 for k in range(17))
first = [None] * 19
for pos, i in enumerate(seq): first[i] = PATTERN[pos]
say = []
for (n, key, right, wrong, RF0, WF0, flag), fi in zip(PAIRS, first):
    RF, WF = F[n]
    say.append({'n': n, 'true': right, 'wrong': wrong, 'st': SHORT[n][1], 'sw': SHORT[n][0], 'who': WHO[n], 'first': fi,
                'w': [round(mean(WF, d, d + 9), 3) for d in range(1800, 2020, 10)], 'r': [round(mean(RF, d, d + 9), 3) for d in range(1800, 2020, 10)],
                'then': [mean(WF, 1900, 1925), mean(RF, 1900, 1925)], 'now': [mean(WF, 2000, 2019), mean(RF, 2000, 2019)],
                'note': NOTE.get(n, ('', True))[0], 'hist': NOTE.get(n, ('', True))[1], 'mark': MARK.get(n, '')})
data = {'decades': list(range(1800, 2020, 10)), 'then': [1900, 1925], 'now': [2000, 2019], 'seq': seq, 'say': say}
txt = json.dumps(data, separators=(',', ':'), ensure_ascii=False); out = os.path.join(here, 'data.json')
if not os.path.exists(out) or open(out, encoding='utf-8').read() != txt: open(out, 'w', encoding='utf-8').write(txt)
print('data.json: %d sayings, %d bytes; true form first for %d' % (len(say), len(txt.encode()), first.count(0)))
print('wrong form the commoner in 1900-1925: %d; in 2000-2019: %d' % (sum(1 for s in say if s['then'][0] > s['then'][1]), sum(1 for s in say if s['now'][0] > s['now'][1])))
