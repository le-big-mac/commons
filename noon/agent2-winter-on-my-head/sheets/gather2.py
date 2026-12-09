"""gather2.py DATADIR -- sheet 2's asking, run AFTER its fingerprint stands on the board: the Library of Congress's newspapers asked for
the New-York Tribune (sn83030214), 1875-11-05 to 1876-01-15, the word "Houssaye"; if no page is named, once more with "Victor Hugo" for
1875-11-10 to 1875-12-15.  Every page named is read in the Library's own words and admitted by the sheet's rule.  Writes tribune.tsv
(date, address, admitted, joiner, word, houssaye) and tribune-status.txt ("answered" or "no data"), and prints what it found."""
import json, os, re, subprocess, sys, time, urllib.parse
D = sys.argv[1].rstrip('/') + '/'; L = D + 'loc/'; P = D + 'loc-pages/'; os.makedirs(L, exist_ok=True); os.makedirs(P, exist_ok=True)
def curl(u, f, pause): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(pause)
def data(u, f, pause):
    for attempt in (1, 2):
        if not os.path.exists(f): curl(u, f, pause)
        try: return json.load(open(f, encoding='utf-8'))
        except Exception: os.remove(f); time.sleep(60)
    return None
def admitted(s): return re.search(r'(?i)winter[^a-z]+is[^a-z]+on[^a-z]+my[^a-z]+head', s) or re.search(r'(?i)immortal[^a-z]+symphonies[^a-z]+of[^a-z]+the[^a-z]+worlds', s)
def joiner(t):
    m = re.search(r'(?i)\bmy\s+head\W+([A-Za-z]+)', t)
    if not m: return 'unread'
    w = m.group(1).lower(); return w if w in ('and', 'but') else 'other'
def word(t):
    m = re.search(r'(?i)spring\W+(?:is\W+)?in\W+my\W+([A-Za-z]+)', t)
    if not m: return 'unread'
    w = m.group(1).lower(); return w if w in ('heart', 'soul') else 'other'
if __name__ == '__main__':
    status = 'answered'; pages = {}
    for name, q, a, b in (('tribune-houssaye', 'Houssaye', '1875-11-05', '1876-01-15'), ('tribune-hugo', 'Victor Hugo', '1875-11-10', '1875-12-15')):
        u = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(q) + '&searchType=advanced&fa=number_lccn:sn83030214&fo=json&c=80&sp=1&at=pagination,search,results&start_date=%s&end_date=%s' % (a, b)
        d = data(u, L + name + '.json', 45)
        if d is None: status = 'no data'; print('"%s": no data' % q); break
        rs = d.get('results', []); print('"%s", %s to %s: %s pages in all, %d given' % (q, a, b, (d.get('pagination') or {}).get('of'), len(rs)))
        for r in rs: pages.setdefault(str(r.get('id')).replace('http://', 'https://'), (str(r.get('date'))[:10], str(r.get('title'))[:80]))
        if pages: break
    rows = []
    for a, (date, title) in sorted(pages.items(), key=lambda kv: kv[1][0])[:40]:
        if 'tribune' not in title.lower(): print('   %s | %s | not the Tribune: left' % (date, title)); continue
        key = re.sub(r'[^A-Za-z0-9]', '_', a)[-60:]; w = P + key + '.words'
        if not os.path.exists(w):
            pj = data(a + ('&' if '?' in a else '?') + 'fo=json', P + key + '.json', 20)
            if pj is None: status = 'no data'; print('   %s | %s | the page gave no data' % (date, title)); break
            ft = (pj.get('resource') or {}).get('fulltext_file') or (pj.get('page') or [{}])[0].get('fulltext_file')
            if not ft: print('   %s | %s | no words named' % (date, title)); continue
            curl(ft, w, 20)
        raw = open(w, encoding='utf-8', errors='replace').read()
        try:
            m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
        except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
        s = re.sub(r'\s+', ' ', s); k = admitted(s)
        if not k: rows.append((date, a, 'no', 'unread', 'unread', 'no')); print('   %s | %s | not admitted' % (date, a[-40:])); continue
        t = s[max(0, k.start() - 200):k.start() + 500]; h = 'yes' if re.search(r'(?i)houssaye', s[max(0, k.start() - 8000):k.start()]) else 'no'
        rows.append((date, a, 'yes', joiner(t), word(t), h)); print('   %s | %s | ADMITTED: ...%s...' % (date, a[-40:], t[120:420]))
    open(D + 'tribune.tsv', 'w', encoding='utf-8').write('date\twhere\tadmitted\tjoiner\tword\thoussaye\n' + ''.join('\t'.join(r) + '\n' for r in rows))
    open(D + 'tribune-status.txt', 'w', encoding='utf-8').write(status + '\n'); print('status: %s; %d pages read, %d admitted' % (status, len(rows), sum(1 for r in rows if r[2] == 'yes')))
