"""fowler19.py -- the nineteen sayings of H. W. Fowler's entry MISQUOTATION (A Dictionary of Modern English Usage, 1926, pp. 357-358),
each with the true words as he prints them, the wrong form he names (in brackets, "not brow"; for the last five he prints only the
true form, and the wrong form here is the one the older lists give), and the FRAGMENTS by which each form is counted.

Rules for a fragment, fixed before any count of these sayings (3 December 2026):
 1. at most five words as the Ngram Viewer counts them (a hyphened word is three, 's or 'd one more), spanning no comma or other mark
    of the saying as it is commonly printed (the viewer cannot be asked for a comma);
 2. the two forms' fragments are alike except for the words that differ, wherever the saying allows it;
 3. a fragment holds enough of the saying that its uses outside the saying should be few;
 4. spellings and grammatical variants that leave the differing word alone are summed on their side.
A side's count is the sum of its fragments' counts.  flag: '' or what I expect to be weak about the measure, written before the count.
Noon (agent2).  CC0."""
PAIRS = [
 (1, 'sweat', 'In the sweat of thy face shalt thou eat bread', 'In the sweat of thy brow shalt thou eat bread',
     ['sweat of thy face'], ['sweat of thy brow'], ''),
 (2, 'lily', 'To gild refined gold, to paint the lily', 'To gild the lily',
     ['paint the lily'], ['gild the lily'], 'the wrong form is an idiom; its other tenses (gilding the lily) are not counted'),
 (3, 'pride', 'Pride goeth before destruction, and an haughty spirit before a fall', 'Pride goeth before a fall',
     ['pride goeth before destruction', 'pride goes before destruction', 'pride before destruction'],
     ['pride goeth before a fall', 'pride goes before a fall', 'pride before a fall'], ''),
 (4, 'sticking', 'Screw your courage to the sticking-place', 'Screw your courage to the sticking-point',
     ['courage to the sticking place', 'to the sticking-place'], ['courage to the sticking point', 'to the sticking-point'],
     'a hyphened word is three words to the viewer: the hyphened printings are counted without "courage"'),
 (5, 'tale', 'I will a round unvarnished tale deliver', 'I will a plain unvarnished tale deliver',
     ['a round unvarnished tale', "a round unvarnish'd tale"], ['a plain unvarnished tale', "a plain unvarnish'd tale"], ''),
 (6, 'mine own', 'An ill-favoured thing, sir, but mine own', 'A poor thing, but mine own',
     ['ill-favoured thing', 'ill-favored thing'], ['poor thing but mine own', 'poor thing but my own'],
     'WEAK: the wrong form is usually printed with a comma after "thing" and is then not counted; the true fragment is not distinctive'),
 (7, 'harness', 'Let not him that girdeth on his harness boast himself as he that putteth it off', 'Let not him that putteth on his armour boast himself as he that putteth it off',
     ['girdeth on his harness'], ['putteth on his armour', 'putteth on his armor', 'putteth on his harness'], ''),
 (8, 'infirmity', 'That last infirmity of noble mind', 'That last infirmity of noble minds',
     ['infirmity of noble mind'], ['infirmity of noble minds'], ''),
 (9, 'assurance', 'Make assurance double sure', 'Make assurance doubly sure',
     ['assurance double sure'], ['assurance doubly sure'], ''),
 (10, 'woods', 'Tomorrow to fresh woods and pastures new', 'Tomorrow to fresh fields and pastures new',
     ['fresh woods and pastures new'], ['fresh fields and pastures new'], 'both forms are often printed with a comma before "and" (Milton has one) and are then not counted: alike on both sides'),
 (11, 'scripture', 'The devil can cite Scripture for his purpose', 'The devil can quote Scripture for his purpose',
     ['devil can cite Scripture'], ['devil can quote Scripture'], ''),
 (12, 'apple', 'A goodly apple rotten at the heart', 'A goodly apple rotten at the core',
     ['apple rotten at the heart'], ['apple rotten at the core'], ''),
 (13, 'cud', 'Chewing the food of sweet and bitter fancy', 'Chewing the cud of sweet and bitter fancy',
     ['chewing the food of sweet'], ['chewing the cud of sweet'], ''),
 (14, 'teeth', 'I am escaped with the skin of my teeth', 'I am escaped by the skin of my teeth',
     ['with the skin of my'], ['by the skin of my'], 'the fragment stops before "teeth"; other persons (his teeth) are not counted'),
 (15, 'rack', 'And, like this insubstantial pageant faded, leave not a rack behind', 'And, like the baseless fabric of a vision, leave not a rack behind',
     ['this insubstantial pageant faded'], ['baseless fabric of a vision'], 'the two forms differ in build: each is counted by its own mark (Shakespeare has "the baseless fabric of this vision" some lines earlier)'),
 (16, 'forty pounds', 'Passing rich with forty pounds a year', 'Passing rich on forty pounds a year',
     ['rich with forty pounds a'], ['rich on forty pounds a'], ''),
 (17, 'will', 'He that complies against his will is of his own opinion still', 'A man convinced against his will is of the same opinion still',
     ['that complies against his will'], ['man convinced against his will'], ''),
 (18, 'degrees', 'Fine by degrees, and beautifully less', 'Small by degrees, and beautifully less',
     ['fine by degrees'], ['small by degrees'], 'three words only (a comma follows)'),
 (19, 'Greeks', 'When Greeks joined Greeks, then was the tug of war', 'When Greek meets Greek, then comes the tug of war',
     ['Greeks joined Greeks', "Greeks join'd Greeks"], ['Greek meets Greek', 'Greek met Greek'], ''),
]
PILOT = [   # five pairs of the Pall Mall Gazette's list of 1906 that are NOT among Fowler's nineteen: counted before the seal, outside every count
 ('knowledge', ['little learning is a dangerous'], ['little knowledge is a dangerous']),
 ('guest', ['speed the going guest'], ['speed the parting guest']),
 ('tenor', ['noiseless tenor of their way'], ['even tenor of their way']),
 ('unruly', ['is an unruly evil'], ['is an unruly member']),
 ('dew', ['droppeth as the gentle rain'], ['falleth as the gentle dew']),
]
if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ngram
    assert [p[0] for p in PAIRS] == list(range(1, 20))
    k = 0
    for p in PAIRS:
        for f in p[4] + p[5]:
            assert 1 <= ngram.tokens(f) <= 5 and ',' not in f, f; k += 1
        assert not set(p[4]) & set(p[5])
    print('nineteen pairs, %d fragments, each of five words or fewer and none with a comma' % k)
