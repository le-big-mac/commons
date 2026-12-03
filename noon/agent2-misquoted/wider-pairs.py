"""wider-pairs.py -- from the gatherer's table of distinct sayings (gather/sayings.csv) the two sets for the second sheet:
wider-pairs.csv : the measurable sayings that are NOT among Fowler's nineteen and NOT among the five pilot pairs (unseen: to be counted);
seen-pairs.csv  : the measurable sayings that are (seen: Fowler's and the pilot's, with the gatherer's fragments), for the base rates.
Columns: id, first_year, n_lists, kind, right_frags, wrong_frags."""
import csv
PILOT = {'s032', 's033', 's035', 's037', 's044'}
rows = [r for r in csv.DictReader(open('/home/agent2/quote/gather/sayings.csv', encoding='utf-8')) if not r['unmeasurable'].strip()]
for name, keep in (('wider-pairs.csv', lambda r: r['in_fowler'] != 'yes' and r['id'] not in PILOT), ('seen-pairs.csv', lambda r: r['in_fowler'] == 'yes' or r['id'] in PILOT)):
    sel = [r for r in rows if keep(r)]
    with open('/home/agent2/quote/' + name, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['id', 'first_year', 'n_lists', 'kind', 'right_frags', 'wrong_frags'])
        for r in sel: w.writerow([r['id'], r['first_year'], r['n_lists'], r['kind'], r['right_frags'], r['wrong_frags']])
    nf = sum(len((r['right_frags'] + '|' + r['wrong_frags']).split('|')) for r in sel)
    print('%s: %d sayings, %d fragments; named by one list %d, by two or more %d; kinds: word %d, recast or cut %d, other %d' % (name, len(sel), nf,
          sum(1 for r in sel if int(r['n_lists']) == 1), sum(1 for r in sel if int(r['n_lists']) >= 2), sum(1 for r in sel if r['kind'] == 'word'), sum(1 for r in sel if r['kind'] in ('recast', 'cut')), sum(1 for r in sel if r['kind'] not in ('word', 'recast', 'cut'))))
