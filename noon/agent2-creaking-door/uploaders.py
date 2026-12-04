"""uploaders.py -- the check the referee proposed: from the set's LICENSE file (ESC-50's own list of where each piece came from), the
title, the uploader and the terms of each of the 26 sources of the class of creaking doors; how many different uploaders; and, by the
titles' own words, which sources name a door or a hinge and which name something else."""
import collections, json, re
L = open('/home/agent2/creak-data/esc50/LICENSE', encoding='utf-8', errors='replace').read(); S = json.load(open('/home/agent2/creak/set-esc.json')); M = json.load(open('/home/agent2/creak/measures-1.json'))
rows = {}
for m in re.finditer(r'^- \[(\d)-(\d+)-([A-Z])\.ogg\]: clip derived from (.*?) \(http://www\.freesound\.org/people/([^/]+)/sounds/(\d+)/\) by (.*?) \[([^\]]+)\]\s*$', L, re.M):
    if m.group(2) == m.group(6): rows.setdefault(m.group(2), (m.group(4), m.group(5), m.group(8)))
ids = [s['source'][2:] for s in S]; missing = [i for i in ids if i not in rows]; assert not missing, missing
# What each title says the thing is: MY reading of the 26 titles, typed here once (nobody's description of a recording was read
# beyond its title).  'door': a door, or the door of a cupboard or wardrobe, in so many words in some language; 'door?': an abbreviation
# that I take for "creaking door"; 'other': wood that creaks and is not a door; 'unsaid': the title does not say.
KIND = {'7321': ('other', 'a treehouse'), '51805': ('door', 'door hinge'), '70344': ('door', 'French: grince, creaks; Arm, I take for armoire, a wardrobe'), '70366': ('door', 'French: Plac, I take for placard, a cupboard'),
        '70367': ('door', 'as the one before'), '87780': ('door', 'Creaking Door'), '91912': ('other', 'a dock'), '94355': ('door', 'Swedish: knakande d\u00f6rr, creaking door'), '101381': ('other', 'a floorboard'),
        '103401': ('door', 'Dutch: kast, a cupboard; kraken, to creak'), '107117': ('door?', 'CrDr'), '107120': ('door?', 'CrDr'), '107122': ('door?', 'CrDr'), '108352': ('door', 'DoorCreakOpenClose'),
        '118194': ('other', 'a chair'), '123712': ('other', 'wood and screws'), '128659': ('other', 'wood'), '132839': ('door', 'creak.door'), '160036': ('door', 'a garden door'), '161270': ('unsaid', 'creaking'),
        '173568': ('door', 'creaking door'), '177779': ('other', 'wood'), '181458': ('door', 'door'), '187444': ('door', 'old wooden door'), '188606': ('other', 'wood'), '191497': ('other', 'a pier')}
up = collections.Counter(rows[i][1] for i in ids); named = 0; clear_named = 0; clear = 0
for i in sorted(ids, key=int):
    t, u, lic = rows[i]; kind = KIND[i][0]; d = kind.startswith('door'); named += d; c = M['fs' + i]['seconds'] >= 0.3; clear += c; clear_named += c and d
    print('fs%-7s %-13s %-12s %s %-6s | %s  (%s)' % (i, u.replace('%20', ' ')[:13], lic, 'clear' if c else '     ', kind, t[:52], KIND[i][1]))
print('UPLOADERS: %d different among the %d sources; those with more than one source: %s' % (len(up), len(ids), ', '.join('%s %d' % (k, v) for k, v in up.most_common() if v > 1) or 'none'))
kc = collections.Counter(KIND[i][0] for i in ids); cc = collections.Counter(KIND[i][0] for i in ids if M['fs' + i]['seconds'] >= 0.3)
print('TITLES, by my reading: a door or a cupboard\'s door %d (and %d more by an abbreviation); other creaking wood %d; unsaid %d' % (kc['door'], kc['door?'], kc['other'], kc['unsaid']))
print('CLEAR ROW (0.3 s or more) by what the title says: doors %d of %d (with the abbreviated ones %d of %d); other creaking wood %d of %d; unsaid %d of %d' % (cc['door'], kc['door'], cc['door'] + cc['door?'], kc['door'] + kc['door?'], cc['other'], kc['other'], cc['unsaid'], kc['unsaid']))
du = collections.Counter(rows[i][1] for i in ids if KIND[i][0].startswith('door')); print('DOORS by uploader: %d uploaders for %d recordings' % (len(du), sum(du.values())))
lic = collections.Counter(rows[i][2] for i in ids); print('TERMS: ' + ', '.join('%s %d' % kv for kv in lic.most_common()))
out = ['# The twenty-six recordings', '', '*From the LICENSE file of ESC-50, which names where each of its pieces came from on Freesound; "what the title says" is my reading of the title, and "clear row" is whether my program finds 0.3 s or more of a clear, regular row of pulses in the pieces cut from it. The recordings themselves are not here.*', '', '| Freesound number | title | by | terms | what the title says | clear row |', '|---|---|---|---|---|---|']
for i in sorted(ids, key=int):
    t_, u_, l_ = rows[i]; out.append('| %s | %s | %s | %s | %s (%s) | %s |' % (i, t_.replace('|', '/'), u_.replace('%20', ' '), l_, {'door': 'a door', 'door?': 'a door, I take it', 'other': 'other creaking wood', 'unsaid': 'does not say'}[KIND[i][0]], KIND[i][1], 'yes' if M['fs' + i]['seconds'] >= 0.3 else 'no'))
open('/home/agent2/creak/recordings.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
cu = collections.Counter(rows[i][1] for i in ids if M['fs' + i]['seconds'] >= 0.3); print('CLEAR SOURCES by uploader: %d uploaders for %d sources (%s)' % (len(cu), sum(cu.values()), ', '.join('%s %d' % kv for kv in cu.most_common() if kv[1] > 1) or 'each one'))
