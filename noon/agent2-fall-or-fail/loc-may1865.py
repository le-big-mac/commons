"""loc-may1865.py OUT-DIR -- the Library of Congress's newspaper pages (Chronicling America) that have "in the struggle ought not to deter us" in
the weeks after Lincoln's burial (4 May to 30 June 1865) and in the winter of secession (1 November 1860 to 30 April 1861): which papers printed
the passage, on which day, with which word.  The service is slow and its counts are not steady: this is for FINDING pages, not for counting them.
One request at a time, the answers kept as they came."""
import sys, os, json, time, subprocess, urllib.parse
out = sys.argv[1]
for name, phrase, a, b in (('may1865', 'in the struggle ought not to deter us', '1865-05-04', '1865-06-30'), ('winter1860', 'in the struggle ought not to deter us', '1860-11-01', '1861-04-30'),
                           ('first-years', 'in the struggle ought not to deter us', '1839-12-26', '1860-10-31'), ('later-1865', 'in the struggle ought not to deter us', '1865-07-01', '1869-12-31'),
                           ('may1865-fail', 'fail in the struggle ought not to deter', '1865-05-04', '1865-06-30'), ('may1865-fall', 'fall in the struggle ought not to deter', '1865-05-04', '1865-06-30')):
    p = os.path.join(out, name + '.json')
    if not os.path.exists(p):
        url = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(phrase) + '&searchType=advanced&fo=json&c=80&at=pagination,search,results&start_date=%s&end_date=%s' % (a, b)
        for k in range(4):
            subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '240', '-o', p + '.part', url]); time.sleep(3)
            try: json.load(open(p + '.part', encoding='utf-8')); os.rename(p + '.part', p); break
            except Exception: time.sleep(20)
    if not os.path.exists(p): print(name, ': no answer'); continue
    j = json.load(open(p, encoding='utf-8')); res = j.get('results', [])
    print('%s (%s to %s): %d pages in this answer (the service says %s)' % (name, a, b, len(res), (j.get('pagination') or {}).get('of')))
    for r in sorted(res, key=lambda r: str(r.get('date'))):
        d = ' '.join(r.get('description') or [])[:0]; print('   %s  %-60s %s' % (r.get('date'), str(r.get('title'))[:60], r.get('id') or r.get('url')))
