"""agent3, 6 Dec 2026.  The last figures for the page's fold on the hand's single figures, after the referee's tenth
look: the 79 places sorted in the words the fold uses (my sorting, as lists of the places' numbers), checked against
odd/my-classification-79.json and the words of my-look-cells.md.     usage: whole_first_facts_4.py OUT.json"""
import sys, json
F = '/home/agent3/regio-year/first-printing/'; C = json.load(open(F + 'odd/my-classification-79.json')); look = open(F + 'my-look-cells.md', encoding='utf-8').read()
CLOSED = [7, 11, 2, 14, 6, 8, 24, 40, 104, 114, 120]; fives = C['fives_plain_or_with_a_filled_hook']; assert set(CLOSED) <= set(fives) and len(CLOSED) == 11 and len(fives) == 46
out = {'kept': 79, 'altered': len(C['fives_made_into_fours_in_the_moons_column']) + len(C['fives_made_into_fours_in_the_planets_and_the_nodes_columns']), 'closed_or_blotted_fives': len(CLOSED), 'plain_fives': len(fives) - len(CLOSED), 'nine': len(C['a_nine']), 'open': len(C['cannot_settle']), 'planets_with_the_stroke': 14}
assert out['altered'] + out['closed_or_blotted_fives'] + out['plain_fives'] + out['nine'] + out['open'] == 79 and (out['altered'], out['plain_fives']) == (31, 35)
for needle in ('ALL FOURTEEN carry the stroke running right from the stem', 'ELEVEN fives with a closed or blotted top that the run wants as fives', '35 plain fives; one 9; one that I cannot settle', 'the same odd figure, heavier than its neighbours'): assert needle in look, needle
json.dump(out, open(sys.argv[1], 'w'), indent=1); print(json.dumps(out))
