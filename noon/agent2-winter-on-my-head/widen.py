"""widen.py DATADIR -- WIDENED askings (sheet 1's rule: a run of words of the oldest find so far; such finds are scored apart): the Library of
Congress's newspapers asked for the New-York Tribune (sn83030214), 1875-11-10 to 1876-01-31, in words of the heading that the New Orleans
reprint of 16 January 1876 gives the letter.  45 s after each asking; a page already named or kept is not asked again.  Prints the pages."""
import json, os, subprocess, sys, time, urllib.parse
L = sys.argv[1].rstrip('/') + '/loc/'; pages = {}
for name, q in (('widen-sermon', 'dinner table sermon'), ('widen-goya', 'etching of Goya'), ('widen-hugo', 'Victor Hugo'), ('widen-atheist', 'atheist club')):
    f = L + name + '.json'; u = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(q) + '&searchType=advanced&fa=number_lccn:sn83030214&fo=json&c=80&sp=1&at=pagination,search,results&start_date=1875-11-10&end_date=1876-01-31'
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(45)
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: os.remove(f); print('"%s": no data; left' % q); break
    rs = d.get('results', []); print('"%s": %s pages in all, %d given: %s' % (q, (d.get('pagination') or {}).get('of'), len(rs), ', '.join(sorted(str(r.get('date'))[:10] + ' p' + str(r.get('id')).split('sp=')[-1] for r in rs))[:700]))
