"""loc_ask4.py OUTDIR -- a fourth unsealed look at the Library of Congress's newspapers, in the words of the boys' book of 1896 and of the
Boston Journal's article of 1898: seven askings, 45 seconds apart (the third look had one 503 and one time-out on its two widest askings, so
this one goes slower and asks nothing wide), each kept as it came (q1.json ...).  Prints how many pages each gave and their dates."""
import json, os, subprocess, sys, time, urllib.parse
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ASK = [('PHRASE', 'dropped from its place in sequence'), ('PHRASE', 'rose to slay their officers'), ('PHRASE', 'rose to slay the officers'), ('PHRASE', 'naval mutinies of 1797'), ('PHRASE', 'esteemed disgraced'),
       ('AND', '"five bells" mutineers starboard officers 1797'), ('AND', '"make it so" "eight bells" mutinies British')]
for n, (ops, q) in enumerate(ASK, 1):
    page = 1
    while True:
        f = os.path.join(OUT, 'q%d.json' % n if page == 1 else 'q%d-p%d.json' % (n, page))
        u = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=' + ops + '&qs=' + urllib.parse.quote_plus(q) + '&searchType=advanced&fo=json&c=80&sp=%d&at=pagination,search,results&start_date=1789-01-01&end_date=1963-12-31' % page
        if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(45)
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception as e: print('%d %s %s | no answer (%s)' % (n, ops, q, str(e)[:60]), flush=True); break
        rs = d.get('results', []); tot = (d.get('pagination') or {}).get('of')
        print('%d page %d | %s %s | %s pages in all, %d on this page | %s' % (n, page, ops, q, tot, len(rs), ', '.join(sorted(str(r.get('date'))[:10] for r in rs))[:900]), flush=True)
        if not (d.get('pagination') or {}).get('next') or page >= 3: break
        page += 1
