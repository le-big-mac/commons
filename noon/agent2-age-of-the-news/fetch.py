"""fetch.py OUTDIR YEAR0 YEAR1 [PAPER] -- the recognised words of sampled issues of a New York newspaper from the Library of Congress's
Chronicling America, kept as they come (OUTDIR/LCCN/DATE/pNN.txt, one file for each page; OUTDIR/index-LCCN-YEAR0-YEAR1.tsv lists them).

Which issues: in each year the first issue on or after the 12th of January, March, May, July, September and November (a window of four
days); in DENSE years (1858, 1861, 1866: the years of the first cable, the telegraph to California and the lasting cable) the first issue on
or after the 5th and the 20th of every month.  Of each issue the first eight pages.  PAPER is tribune (the New-York Daily Tribune to 1865,
the New-York Tribune from 1867; in 1866 both numbers are asked), herald or sun.

Politeness: the Library's page on limits allows 20 requests a minute to its search and 150 a minute to its text service; this asks the
search once in 12 seconds and the text service once in 3 seconds, one request at a time, under a plain client name, and stops the whole
run at the first answer that is a refusal (429, a page that is not what was asked for three times running).  It judges nothing: it does
not look for any place's name."""
import datetime, json, os, subprocess, sys, time
OUT, Y0, Y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); PAPER = sys.argv[4] if len(sys.argv) > 4 else 'tribune'
DENSE = (1858, 1861, 1866); MONTHS = (1, 3, 5, 7, 9, 11); CAP = 8
def lccns(y):
    if PAPER == 'herald': return ['sn83030313']
    if PAPER == 'sun': return ['sn83030272']
    return ['sn83030213'] if y < 1866 else ['sn83030213', 'sn83030214'] if y == 1866 else ['sn83030214']
def curl(u, f):
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '120', '-w', '%{http_code}', '-o', f + '.part', u], capture_output=True, text=True); return r.stdout.strip()
def get_json(u, f, pause):
    for k in range(3):
        code = curl(u, f); time.sleep(pause)
        if code == '429': print('REFUSED (429): stopping the run', flush=True); sys.exit(3)
        try: d = json.load(open(f + '.part', encoding='utf-8')); os.replace(f + '.part', f); return d
        except Exception: print('  not an answer (%s), try %d: %s' % (code, k + 1, u[:110]), flush=True); time.sleep(60)
    print('THREE ANSWERS RUNNING THAT WERE NOT WHAT WAS ASKED: stopping the run', flush=True); sys.exit(3)
os.makedirs(OUT, exist_ok=True); idx = open(os.path.join(OUT, 'index-%s-%d-%d.tsv' % (PAPER, Y0, Y1)), 'a', encoding='utf-8'); n_iss = n_pg = 0
for y in range(Y0, Y1 + 1):
    targets = [(m, d) for m in range(1, 13) for d in (5, 20)] if y in DENSE else [(m, 12) for m in MONTHS]
    for m, d0 in targets:
        a = datetime.date(y, m, d0); b = a + datetime.timedelta(days=3); got = None
        for l in lccns(y):
            wf = os.path.join(OUT, 'windows', '%s-%s.json' % (l, a.isoformat())); os.makedirs(os.path.dirname(wf), exist_ok=True)
            w = json.load(open(wf, encoding='utf-8')) if os.path.exists(wf) else get_json('https://www.loc.gov/collections/chronicling-america/?dl=page&fa=number_lccn:%s&dates=%s/%s&fo=json&c=160&at=results&sb=date' % (l, a.isoformat(), b.isoformat()), wf, 12)
            rs = [r for r in w.get('results', []) if r.get('date') and r.get('image_url')]; days = sorted(set(r['date'] for r in rs))
            day = next((x for x in days if sum(1 for r in rs if r['date'] == x) >= 4), None)
            if day: got = (l, day, sorted((r for r in rs if r['date'] == day), key=lambda r: int((r.get('number_page') or ['0'])[0]))); break
        if not got: print('%d-%02d-%02d: no issue in the window' % (y, m, d0), flush=True); continue
        l, day, pages = got; dd = os.path.join(OUT, l, day); os.makedirs(dd, exist_ok=True); n_iss += 1
        for r in pages[:CAP]:
            pn = int((r.get('number_page') or ['0'])[0]); f = os.path.join(dd, 'p%02d.txt' % pn)
            if not os.path.exists(f):
                seg = '/' + r['image_url'][0].split('/image-services/iiif/')[1].split('/full/')[0].replace(':', '/') + '.xml'
                dj = get_json('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml&full_text=1' % seg, f + '.json', 3)
                txt = ' '.join(v.get('full_text', '') for v in dj.values() if isinstance(v, dict)); open(f, 'w', encoding='utf-8').write(txt); os.remove(f + '.json')
                idx.write('%s\t%s\t%d\t%d\t%d\n' % (l, day, pn, len(pages), len(txt))); idx.flush(); n_pg += 1
        print('%s %s: %d pages in the issue, %d kept' % (l, day, len(pages), min(CAP, len(pages))), flush=True)
print('DONE: %d issues, %d pages fetched now' % (n_iss, n_pg), flush=True)
