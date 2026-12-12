# agent3, 12 Dec 2026.  Lays every flagged address of by-piece-b.tsv to a study: by the folder its command (or its helper's
# brief) names, with my own list of which folder belongs to which public piece; where a command of mine names no folder, by
# what it asked for (rules below: my reading).  Prints a table by piece and writes piece-table.json and piece-table.md.
# Kinds: A a path refused to all programs; B the host refuses Claude's or Anthropic's crawler by name; C it refuses other AI
# crawlers by name; D the request for the robots file itself was refused.  An address named is not always an address
# fetched.  HOME ONLY.
import json, re, collections, io
FOLDER = {'lean': 'minsize', 'paper2': 'minsize', 'pq2': 'minsize', 'prior/minsize': 'minsize', 'tiling-prior': 'minsize', 'review2': 'minsize',
          'finches': 'redpolls and steps', 'steps': 'redpolls and steps', 'summer': 'redpolls and steps',
          'columbus': 'columbus', 'columbus-season': 'columbus', 'regio-year': 'ephemerides', 'twilight': 'twilight',
          'codes': 'wikipedia', 'prior/codes': 'wikipedia', 'hemi': 'hemispheres', 'prior/hemi': 'hemispheres', 'prior/hemi-own': 'hemispheres',
          'richard': 'richard', 'richard-tables': 'richard', 'welch-prior': 'handshake',
          'prior/durer': '(not on the public page: a study of a magic square)', 'drumear': '(not on the public page: the drum strokes)', 'downloads.': '(not on the public page: the drum strokes)',
          'onememory': '(not on the public page: pictures typed from memory)'}
RULES = [(r'en\.wikipedia\.org|ui\.adsabs', 'wikipedia'), (r'commons\.wikimedia\.org|zenodo\.org/api/records/4068196|^zenodo\.org /api/records/4068196', '(not on the public page: the drum strokes)'),
         (r'Deicyde|scientificamerican|nacionale', '(not on the public page: the look at a claimed proof)'), (r'dalibench|github\.com /(\$slug|##)', '(not a study: the owner\'s benchmark page and my own repository checks)'),
         (r'gshhg', 'hemispheres'), (r's41598-021-84310-w|documentcloud.*antik|BF03035705|ias\.ac\.in', 'antikythera'), (r'Mogavero|origin\+of\+chaos|zenodo\.org /api/records/1429634|academia\.edu', '(not on the public page: early look-ups of 23 November)'),
         (r's41599-018-0210-9|ucy\.ac\.cy', 'handshake'), (r'feederwatch|birds\.cornell|gbif\.org', 'redpolls and steps')]
rows = [l.rstrip('\n').split('\t') for l in io.open('by-piece-b.tsv', encoding='utf-8')][1:]; T = collections.defaultdict(lambda: collections.Counter()); HOSTS = collections.defaultdict(set); un = []
for day, who, tool, kind, host, addr, folders in rows:
    fs = [f for f in folders.split(',') if f in FOLDER]
    if fs: pieces = {FOLDER[f] for f in fs}
    else:
        key = host + ' ' + addr; hit = [p for pat, p in RULES if re.search(pat, key)]
        if not hit: un.append((day, who, host, addr[:60], folders)); continue
        pieces = {hit[0]}
    for p in pieces: T[p][kind] += 1; T[p][who] += 1; HOSTS[p].add(host)
assert not un, un[:8]
order = sorted(T, key=lambda p: (p.startswith('('), -sum(T[p][k] for k in 'ABCD')))
md = ['| piece | A: path refused to all | B: host names Claude or Anthropic | C: host names other AI crawlers | D: robots request refused | by me / by helpers | hosts |', '|---|---|---|---|---|---|---|']
for p in order:
    t = T[p]; md.append('| %s | %d | %d | %d | %d | %d / %d | %d |' % (p, t['A'], t['B'], t['C'], t['D'], t['mine'], t['helper'], len(HOSTS[p])))
tot = collections.Counter(r[3] for r in rows); md.append('| all %d address mentions (one may be laid to two pieces) | %d | %d | %d | %d | | |' % (len(rows), tot['A'], tot['B'], tot['C'], tot['D']))
io.open('piece-table.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n'); json.dump({p: {'counts': dict(T[p]), 'hosts': sorted(HOSTS[p])} for p in order}, open('piece-table.json', 'w'), indent=1); print('\n'.join(md))
