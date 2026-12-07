"""fetch_panel.py MINUTES [PART OF] -- the texts of the PANEL: the same houses followed year by year, 1915 to 1950.

A HOUSE is the first creator of an item's record in the lists with creators (lists-c/list-YEAR.json; the collection's own name left out),
without the role words that some records put after the name (", author", ", issuing body", ", creator": nearly all records of 1948 to 1950).
The panel's houses are those with an item in thirty or more of the thirty-six years.  For each house its years are taken in an order drawn
by lot (the house's name as seed).  Within a year its items are tried in this order: first those whose title does not look like a side list
(SIDE below: wholesale and trade lists, bulb and autumn lists, nursery lists), then those; within each kind by lot (the house's name and the
year as seed).  Each tried item's machine-read text is fetched unless it is on the disk already, and the number of UNITS that packets.py
finds in it is counted: NOTHING ELSE of it is looked at.  The first item with thirty units or more is the house's catalog of that year.  At
most three items are tried in a year (two, until the house has its first counted catalog).  A house whose first six tries give no counted
catalog is DROPPED (a nursery, or a house whose catalogs the pattern does not read).  One request in three seconds.  What happened is
appended to panel/panel-log.tsv (house, year, item, answer, size, units; 'disk' for a text that was on the disk), so a second run goes on
where the first stopped.  The program stops by itself after MINUTES minutes."""
import collections, json, os, random, re, subprocess, sys, time
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'; MIN, YEARS, NEED = 30, list(range(1915, 1951)), 30; T0 = time.time(); LIMIT = 60 * float(sys.argv[1]) if len(sys.argv) > 1 else 0; PART, OF = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
ROLE = re.compile(r'(?:,\s*(?:author|creator|issuing body|publisher|distributor|compiler|editor)\.?)+\s*$')          # the records of 1947 to 1950 name the house with its role: "W. Atlee Burpee Company, author"
SIDE = re.compile(r'(?i)wholesale|trade|dealer|florist|market garden|bulb|autumn|fall|summer|price list|supplement|nurser|fruit|rose|dahlia|gladiol|peon|iris|berr')
def get(url, out):          # the text comes compressed on the way (the same bytes on the disk) into a file named .part, which takes its name only when the answer is 200
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '--max-filesize', '30000000', '-w', '\n%{http_code}', '-o', out + '.part', url], capture_output=True, text=True, errors='replace'); time.sleep(3); code = r.stdout.rpartition('\n')[2].strip()
    if code == '200': os.replace(out + '.part', out)
    elif os.path.exists(out + '.part'): os.remove(out + '.part')
    return code
def houses():
    H = collections.defaultdict(lambda: collections.defaultdict(list))
    for y in YEARS:
        for d in json.load(open(D + 'lists-c/list-%d.json' % y, encoding='utf-8')):
            c = d.get('creator'); c = ROLE.sub('', c[0] if isinstance(c, list) else c or '').strip()
            if c and 'Henry G. Gilbert' not in c: H[c][y].append((d['identifier'], d.get('title') if isinstance(d.get('title'), str) else ' '.join(d.get('title') or [])))
    return {h: v for h, v in H.items() if len(v) >= NEED}
def order(h, y, items):
    items = sorted(items); random.Random(h + str(y)).shuffle(items); return [i for i, t in items if not SIDE.search(t)] + [i for i, t in items if SIDE.search(t)]
if __name__ == '__main__':
    os.makedirs(D + 'panel', exist_ok=True); log = D + 'panel/panel-log.tsv'; H = houses()
    done = {}
    if os.path.exists(log):
        for l in open(log, encoding='utf-8'): a = l.rstrip('\n').split('\t'); done[(a[0], a[2])] = a
    nreq = 0; stopped = False
    for k, h in enumerate(sorted(H)):
        if k % OF != PART: continue          # two runs side by side take the houses in turn (PART of OF), each with its own three seconds between requests
        ys = sorted(H[h]); random.Random(h).shuffle(ys); tries = counted = 0
        for y in ys:
            if counted == 0 and tries >= 6: break
            for i in order(h, y, H[h][y])[:3 if counted else 2]:
                if counted == 0 and tries >= 6: break
                if (h, i) in done: a = done[(h, i)]; code, n = a[3], int(a[5])
                else:
                    if LIMIT and time.time() - T0 > LIMIT: stopped = True; break
                    f = D + 'text/%s.txt' % i
                    if os.path.exists(f): code = 'disk'
                    else:
                        code = get('https://archive.org/download/%s/%s_djvu.txt' % (i, i), f); nreq += 1
                        if code in ('500', '502', '503'): code = get('https://archive.org/download/%s/%s_djvu.txt' % (i, i), f); nreq += 1
                    n = 0
                    if code in ('200', 'disk'): n = len(P.units(re.sub(r'\s+', ' ', open(f, encoding='utf-8', errors='replace').read())))
                    elif os.path.exists(f): os.remove(f)
                    open(log, 'a', encoding='utf-8').write('%s\t%d\t%s\t%s\t%d\t%d\n' % (h, y, i, code, os.path.getsize(f) if code in ('200', 'disk') else 0, n))
                tries += 1
                if code in ('200', 'disk') and n >= MIN: counted += 1; break
            if stopped: break
        if stopped: break
    print('%s: part %d of %d; %d houses in the panel\'s list; %d requests in this run; %s' % (time.strftime('%H:%M:%S', time.gmtime()), PART, OF, len(H), nreq, 'STOPPED BY THE CLOCK, to be run again' if stopped else 'ALL HOUSES DONE'), flush=True)
