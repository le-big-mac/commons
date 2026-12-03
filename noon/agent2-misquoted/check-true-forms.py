"""check-true-forms.py -- looks for the true words of each of the nineteen sayings (as Fowler prints them) in a scanned edition of the work
they come from, and prints the passage found.  Texts: the Internet Archive's OCR (untrusted, read only).  Letters only are compared
(case, marks, hyphens and line breaks dropped), so "sticking-place" matches "sticking place"."""
import re, os
D = os.path.expanduser('~/quote-data/sources/')
T = {'shak': 'completeworksofw00shakrich', 'kjv': 'pronouncingediti00will', 'kjv1611': 'holybibleexactre00oxfouoft', 'milton': 'completepoetical00milt', 'goldsmith': 'desertedvillage00goldrich',
     'butler': 'hudibras00butlrich', 'prior': 'poeticalworksofm01prio', 'lee': 'bim_eighteenth-century_the-rival-queens-or-th_lee-nathaniel_1768', 'lee1677': 'rivalqueensordea00leen'}
CHECK = [(1, 'kjv', ['in the sweat of thy face shalt thou eat bread'], 'Genesis 3:19'),
         (2, 'shak', ['to gild refined gold to paint the lily'], 'King John, IV. ii'),
         (3, 'kjv', ['pride goeth before destruction and an haughty spirit before a fall'], 'Proverbs 16:18'),
         (4, 'shak', ['screw your courage to the sticking place'], 'Macbeth, I. vii'),
         (5, 'shak', ['i will a round unvarnished tale deliver', "i will a round unvarnish d tale deliver"], 'Othello, I. iii'),
         (6, 'shak', ['an ill favoured thing sir but mine own', 'an ill favour d thing sir but mine own'], 'As You Like It, V. iv'),
         (7, 'kjv', ['let not him that girdeth on his harness boast himself as he that putteth it off'], '1 Kings 20:11'),
         (8, 'milton', ['that last infirmity of noble mind'], 'Lycidas'),
         (9, 'shak', ['make assurance double sure'], 'Macbeth, IV. i'),
         (10, 'milton', ['to morrow to fresh woods and pastures new'], 'Lycidas'),
         (11, 'shak', ['the devil can cite scripture for his purpose'], 'The Merchant of Venice, I. iii'),
         (12, 'shak', ['a goodly apple rotten at the heart'], 'The Merchant of Venice, I. iii'),
         (13, 'shak', ['chewing the food of sweet and bitter fancy'], 'As You Like It, IV. iii'),
         (14, 'kjv', ['i am escaped with the skin of my teeth'], 'Job 19:20'),
         (15, 'shak', ['like this insubstantial pageant faded leave not a rack behind', 'like this unsubstantial pageant faded leave not a rack behind'], 'The Tempest, IV. i'),
         (15, 'shak', ['like the baseless fabric of this vision'], 'The Tempest, IV. i (some lines earlier)'),
         (16, 'goldsmith', ['passing rich with forty pounds a year'], 'The Deserted Village'),
         (17, 'butler', ['he that complies against his will is of his own opinion still'], 'Hudibras, Part III, canto iii'),
         (18, 'prior', ['fine by degrees and beautifully less'], 'Henry and Emma'),
         (19, 'lee', ['when greeks joined greeks then was the tug of war', 'when greeks join d greeks then was the tug of war', 'when greeks joyn d greeks then was the tug of war'], 'The Rival Queens, IV')]
cache = {}
def norm(s): return re.sub(r'[^a-z]+', ' ', s.lower()).strip()
def text(k):
    if k not in cache:
        raw = open(D + T[k] + '.txt', encoding='utf-8', errors='replace').read(); cache[k] = (raw, norm(raw))
    return cache[k]
found = 0
for n, k, forms, where in CHECK:
    hit = None
    for kk in ([k, 'kjv1611'] if k == 'kjv' else [k, 'lee1677'] if k == 'lee' else [k]):
        raw, flat = text(kk)
        for f in forms:
            i = flat.find(norm(f))
            if i >= 0: hit = (kk, f, flat[max(0, i - 50):i + len(f) + 40]); break
        if hit: break
    found += hit is not None
    print('%2d %-38s %s' % (n, where, ('FOUND in %s: ...%s...' % (T[hit[0]][:28], hit[2])) if hit else 'NOT FOUND as ' + ' / '.join(forms)))
print('%d of %d passages found' % (found, len(CHECK)))
