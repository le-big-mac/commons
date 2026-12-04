"""heads.py UNION.json OUT-DIR ID ... -- the first 30,000 characters of the recognised text of each named scan (kept in OUT-DIR), to see what year
the volume gives for itself where the Archive's record has a year that cannot be right.  Prints, for each, the years that stand in those characters
with how often, and the lines that hold "Vol" or "copyright" with a year."""
import sys, os, re, json, time, subprocess, collections
U = {u['identifier']: u for u in json.load(open(sys.argv[1], encoding='utf-8'))}; out = sys.argv[2]
for i in sys.argv[3:]:
    base = (U.get(i) or {}).get('basename') or i; p = os.path.join(out, i + '.head.txt')
    if not os.path.exists(p):
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-r', '0-30000', '-o', p, 'https://archive.org/download/%s/%s_djvu.txt' % (i, base)]); time.sleep(1.0)
    t = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
    if t.lstrip().startswith('<'): print('%-36s no text came (the scan is not open, or has no text file)' % i); continue
    ys = collections.Counter(re.findall(r'\b(1[89]\d\d|20[012]\d)\b', t)); lines = [re.sub(r'\s+', ' ', l).strip()[:90] for l in t.split('\n') if re.search(r'(?i)\bvol|copyright|no\.\s*\d', l) and re.search(r'\b(1[89]\d\d|20[012]\d)\b', l)]
    print('%-36s years: %s' % (i, ', '.join('%s x%d' % kv for kv in ys.most_common(6)) or 'none')); [print('      ' + l) for l in lines[:3]]
