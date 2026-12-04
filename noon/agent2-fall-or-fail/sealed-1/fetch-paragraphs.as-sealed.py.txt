"""fetch-paragraphs.py UNION.json META-DIR INSIDE-DIR -- for every scan of the union: its record at the Internet Archive (META-DIR/ID.json), then,
unless the record says the scan is restricted (a book that is lent, not open), the Archive's own search inside that scan for a piece of the
sentence (INSIDE-DIR/ID.json: the paragraphs that hold it, with the boxes of the words on the page).  A restricted scan is left alone: for it
the study has only the line that the open search shows.  One request a second, one at a time; a scan already fetched is not asked for again.
Two pieces are tried at most.  It prints counts of scans only, nothing of what the paragraphs say."""
import sys, os, json, time, subprocess, urllib.parse
union, md, idr = sys.argv[1], sys.argv[2], sys.argv[3]
def get(url, path):
    for k in range(2):
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '90', '-o', path + '.part', url]); time.sleep(1.0)
        try:
            j = json.load(open(path + '.part', encoding='utf-8')); os.rename(path + '.part', path); return j
        except Exception: time.sleep(4)
    if os.path.exists(path + '.part'): os.remove(path + '.part')
    return None
n = have = found = none = failed = restricted = 0
for u in json.load(open(union, encoding='utf-8')):
    i = u['identifier']; n += 1; mp = os.path.join(md, i + '.json'); ip = os.path.join(idr, i + '.json')
    if n % 100 == 0: print('%d scans gone through (%s)' % (n, time.strftime('%H:%M:%S', time.gmtime())), flush=True)
    if os.path.exists(ip): have += 1; continue
    m = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else get('https://archive.org/metadata/' + urllib.parse.quote(i), mp)
    if not m or not m.get('server') or not m.get('dir'): failed += 1; continue
    if str((m.get('metadata') or {}).get('access-restricted-item')).lower() == 'true': restricted += 1; continue
    doc = u.get('basename') or i; best = None
    pieces = (['"deter us from the support of a cause"'] if 'widest' in u['lists'] else []) + ['"in the struggle ought not"' if any(l in u['lists'] for l in ('site-free', 'no-to', 'fall-long', 'fail-long')) else '"in the struggle"']
    for q in pieces[:2]:
        j = get('https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (m['server'], urllib.parse.quote(i), urllib.parse.quote(doc), urllib.parse.quote(m['dir']), urllib.parse.quote(q)), ip + '.try')
        if j is None: break
        best = j
        if j.get('matches'): break
    if os.path.exists(ip + '.try'): os.remove(ip + '.try')
    if best is None: failed += 1; continue
    json.dump(best, open(ip, 'w', encoding='utf-8'))
    if best.get('matches'): found += 1
    else: none += 1
print('DONE: %d scans; had already %d; a paragraph found now in %d; asked and nothing found in %d; restricted and left alone %d; no answer for %d' % (n, have, found, none, restricted, failed))
