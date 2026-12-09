"""loc_ask.py OUTDIR -- the Library of Congress's newspapers asked for the two wordings of Webster's line: three phrase askings, 45 seconds
apart, each kept as it came (q1.json ...).  Prints how many pages each gave, and for each page its date, title and address."""
import json, os, subprocess, sys, time, urllib.parse
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ASK = ['parent of many bad measures', 'origin of many bad measures', 'conviction that something must be done']
for n, q in enumerate(ASK, 1):
    f = os.path.join(OUT, 'q%d.json' % n)
    u = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(q) + '&searchType=advanced&fo=json&c=80&sp=1&at=pagination,search,results&start_date=1789-01-01&end_date=1963-12-31'
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(45)
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception as e: print('%d %s | no answer (%s)' % (n, q, str(e)[:60]), flush=True); continue
    rs = d.get('results', []); tot = (d.get('pagination') or {}).get('of')
    print('%d | %s | %s pages in all, %d on this page' % (n, q, tot, len(rs)), flush=True)
    for r in sorted(rs, key=lambda r: str(r.get('date'))):
        print('   %s | %s | %s' % (str(r.get('date'))[:10], str(r.get('title'))[:80], str(r.get('id'))[:110]), flush=True)
