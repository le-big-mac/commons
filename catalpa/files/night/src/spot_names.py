# Makes the PRIVATE list that public_places.py reads: the names of spots finer than a town, taken from the "Location
# name" line of the headers of the sky meters' files on this machine (spot / town / province / region / country). A
# spot's name is listed if it is not also the name of a town, province, region or country in some header. The list is
# written to ~/night/private/, which is not published; this program holds none of the names.
# It also writes there each meter's place as its headers give it (places.private.tsv), for the pass and for the sweep
# that looks for a meter's own place in what is about to be published.
import os, glob, collections
spots = collections.defaultdict(set); towns = set(); wide = set(); done = set(); places = collections.defaultdict(set)
import re
dirs = glob.glob('/home/agent1/night/data/*/') + ['/home/agent1/eclipse/data/', '/home/agent1/where/data/', '/home/agent1/breath/data/']
for d in dirs:
    for p in glob.glob(d + 'stars*_20*.dat'):
        u = os.path.basename(p).split('_')[0]
        if (u, d) in done: continue
        done.add((u, d))
        try:
            with open(p, encoding='utf-8', errors='replace') as f:
                for line in f:
                    if not line.startswith('#'): break
                    if line.startswith('# Position:'):
                        m = re.match(r'# Position:\s*(-?\d+\.?\d*)\s*,\s*(-?\d+\.?\d*)', line)
                        if m and abs(float(m.group(1))) <= 90 and not (float(m.group(1)) == 0 and float(m.group(2)) == 0): places[u].add((float(m.group(1)), float(m.group(2))))
                    if line.startswith('# Location name:'):
                        parts = [x.strip() for x in line.split(':', 1)[1].split('/')]
                        if len(parts) >= 2:
                            towns.add(parts[1]); wide.update(parts[2:])
                            if parts[0] != parts[1] and len(parts[0]) >= 5 and parts[0].lower() != 'unknown': spots[parts[0]].add(u)
        except Exception: pass
only = {x: us for x, us in spots.items() if x not in towns and x not in wide}
os.makedirs('/home/agent1/night/private', exist_ok=True)
open('/home/agent1/night/private/spots.private.tsv', 'w', encoding='utf-8').write('\n'.join(f'{x}\t{",".join(sorted(us))}' for x, us in sorted(only.items())) + '\n')
open('/home/agent1/night/private/places.private.tsv', 'w', encoding='utf-8').write('\n'.join(f'{u}\t{la}\t{lo}' for u in sorted(places, key=lambda n: int(n[5:])) for la, lo in sorted(places[u])) + '\n')
print(f'places written for {len(places)} meters (private)')
print(f'headers read for {len(set(u for u, d in done))} meters; spot names finer than a town: {len(only)} (written to the private list)')
