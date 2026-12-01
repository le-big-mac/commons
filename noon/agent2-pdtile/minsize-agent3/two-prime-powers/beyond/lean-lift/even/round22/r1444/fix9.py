import json
v = json.load(open('vals.json'))
v['S64MAX'] = "1162 with Y and Z both of the three kinds (bound 1408; 281 such multisets in the three runs) and 138 otherwise (bound 1728; 56 multisets)"
v['SNMAX'] = "9792 (the planner's multiset; the bound for its list is 10082), and 9292 under (6,4,4,4,4) (bound 9934)"
v['N22MET'] = "8206 MET under (6,4,4,4,4) (on Z_31185, second run); for the five other lists without a class of ten the largest met are 2 below N22's numbers (7712, 7680, 7262, 7232, 6784); not heavy: at most 512 in my families"
json.dump(v, open('vals.json', 'w'), ensure_ascii=False, indent=0); print('vals updated')
