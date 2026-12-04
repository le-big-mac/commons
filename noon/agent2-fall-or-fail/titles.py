"""titles.py UNION.json OUT-DIR ID ... -- the title leaf of each named scan, from the Internet Archive: the scan's own list of leaves says which leaf
is the title (pageType Title); its picture is kept as OUT-DIR/ID.jpg.  One request a second.  Prints, for each, the leaf taken or that none is marked."""
import sys, os, re, json, time, subprocess
U = {u['identifier']: u for u in json.load(open(sys.argv[1], encoding='utf-8'))}; out = sys.argv[2]
def get(url, path):
    if not os.path.exists(path):
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-o', path + '.part', url]); time.sleep(1.0)
        if os.path.exists(path + '.part'): os.rename(path + '.part', path)
    return path
for i in sys.argv[3:]:
    base = (U.get(i) or {}).get('basename') or i
    x = open(get('https://archive.org/download/%s/%s_scandata.xml' % (i, base), os.path.join(out, i + '.scandata.xml')), encoding='utf-8', errors='replace').read()
    leaves = re.findall(r'<page leafNum="(\d+)">.*?<pageType>([^<]*)</pageType>', x, re.S); title = [int(n) for n, t in leaves if t == 'Title']
    if not title: print('%-44s no leaf is marked as the title (%d leaves)' % (i, len(leaves))); continue
    get('https://archive.org/download/%s/page/leaf%d_w800.jpg' % (i, title[0]), os.path.join(out, i + '.jpg')); print('%-44s leaf %d' % (i, title[0]))
