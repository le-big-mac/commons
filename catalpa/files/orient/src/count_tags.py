# Counts of tags and names for the places of worship of one country, read from the ways and relations of a filtered extract in osmium's OPL text form.
# A way's line there has its tags and the numbers of its nodes but no coordinates, so this program cannot see where anything is or how it lies.
#   osmium cat FILTERED.osm.pbf -f opl | python3 -I count_tags.py COUNTRY
import sys, re, collections, urllib.parse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import saints
def unesc(s): return re.sub(r'%([0-9a-fA-F]+)%', lambda m: chr(int(m.group(1), 16)), s)
c = collections.Counter(); feasts = collections.Counter(); den = collections.Counter(); bld = collections.Counter()
for line in sys.stdin:
    if line[:1] not in 'wr': continue
    m = re.search(r' T(\S*)', line); tags = {}
    if m and m.group(1):
        for kv in m.group(1).split(','):
            if '=' in kv: k, v = kv.split('=', 1); tags[unesc(k)] = unesc(v)
    if line[0] == 'r' and tags.get('type') != 'multipolygon': continue
    b = tags.get('building', ''); rel = tags.get('religion', '')
    if rel not in ('christian', ''): c['other religion'] += 1; continue
    if not (b in ('church', 'cathedral', 'basilica', 'chapel') or (tags.get('amenity') == 'place_of_worship' and b not in ('', 'no'))): c['not a building'] += 1; continue
    c['church buildings'] += 1; bld[b] += 1; den[tags.get('denomination', '-')] += 1
    for k in ('name', 'start_date', 'wikidata', 'heritage', 'historic', 'building:architecture', 'ruins'): c['with ' + k] += k in tags
    f = saints.feast(tags.get('name', '')); c['with one of the sixteen feasts'] += f is not None
    if f: feasts[f] += 1
print(f'{sys.argv[1]}: ' + '; '.join(f'{k} {v}' for k, v in c.items()))
print('   building: ' + ', '.join(f'{k or "-"} {v}' for k, v in bld.most_common(6)) + ' | denomination: ' + ', '.join(f'{k} {v}' for k, v in den.most_common(8)))
print('   feasts: ' + ', '.join(f'{k} {v}' for k, v in feasts.most_common()))
