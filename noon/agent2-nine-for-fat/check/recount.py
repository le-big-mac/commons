"""recount.py REPORT.md -- the checker's recount (Part One of its reply: lines "R1" to "R13", reckoned by its own program from the table's
files, before it had seen the write-up) held against the study's own figures (numbers.json)."""
import json, re, sys
D = '/home/agent2/atwater/'; t = open(sys.argv[1], encoding='utf-8').read(); n = json.load(open(D + 'numbers.json', encoding='utf-8'))
got = {m.group(1): m.group(2).strip().strip('`') for m in re.finditer(r'(?m)^\s*`?(R\d+)\s+(.+?)`?\s*$', t)}
cats = {x['cat']: x for x in n['cats']}; c = n['picks']['Cocoa powder']
mine = {'R1': 'foods %d' % n['foods'], 'R2': 'M %d' % n['M']['n'], 'R3': 'M-within-5 %.1f' % n['M']['within5'], 'R4': 'S %d' % n['S']['n'], 'R5': 'S-within-5 %.1f' % n['S']['within5'], 'R6': 'S-above %.1f' % n['S']['over5'],
        'R7': 'S-below %.1f' % n['S']['under5'], 'R8': 'N %d' % n['N']['n'], 'R9': 'N-to-the-kilocalorie %d' % n['N_to_the_kcal'], 'R10': 'fruit %.3f' % cats['Fruits and Fruit Juices']['median'],
        'R11': 'vegetables %.3f' % cats['Vegetables and Vegetable Products']['median'], 'R12': 'fish %.3f' % cats['Finfish and Shellfish Products']['median'], 'R13': 'cocoa %d %d' % (round(c['sum']), round(c['table']))}
same = 0
for k in sorted(mine, key=lambda k: int(k[1:])):
    g = re.sub(r'\s+', ' ', got.get(k, '(not given)')); ok = g == mine[k]; same += ok; print('%-4s the checker: %-34s the study: %-34s %s' % (k, g, mine[k], 'the same' if ok else 'DIFFERENT'))
print('R14  the checker: ' + got.get('R14', '(not given)'))
print('RECOUNT: %d of %d figures the same as the study\'s' % (same, len(mine)))
