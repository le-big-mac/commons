# A small look made AFTER both scorings (not sealed): how long the English verses of the pairs are.   usage: python -I after4_kjv.py > after4_kjv.out
import sys, os, csv
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
W = eng.load_usfm(HOME + '/kjv/data/kjb1611'); P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
L = lambda ps: sum(max(len(W[(p['book1'], int(p['ch1']), int(p['v1']))]), len(W[(p['book2'], int(p['ch2']), int(p['v2']))])) for p in ps) / len(ps)
ks = [p for p in P if p['book1'] + '-' + p['book2'] in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr')]
print(f'11. the longer verse of a pair, in words of the 1611 text, on average: Kings with Chronicles ({len(ks)} pairs) {L(ks):.1f}; all {len(P)} pairs {L(P):.1f}')
