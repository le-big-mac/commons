"""wd-ids.py OUTDIR WORD... -- Wikidata's search: the items that are paintings (P31 = Q3305213) with WORD in the English label, paged fifty at a
time, kept as OUTDIR/ids-WORD.json (a word already kept whole is not asked for again).  Nothing is sent but the word."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdlib
out = sys.argv[1]
for word in sys.argv[2:]:
    p = os.path.join(out, 'ids-%s.json' % word)
    if os.path.exists(p) and json.load(open(p)).get('whole'): print(word, 'kept already'); continue
    ids, off, total, whole = [], 0, None, False
    while True:
        st, body = wdlib.get('https://www.wikidata.org/w/api.php', {'action': 'query', 'list': 'search', 'srsearch': 'haswbstatement:P31=Q3305213 inlabel:%s@en' % word,
                                                                     'srlimit': '50', 'sroffset': str(off), 'srinfo': 'totalhits', 'srprop': '', 'format': 'json'})
        if st != 200 or not body: print(word, 'stopped at', off, 'status', st); break
        j = json.loads(body)
        if 'error' in j: print(word, 'stopped at', off, str(j['error'])[:200]); break
        q = j['query']; total = q.get('searchinfo', {}).get('totalhits', total); got = [x['title'] for x in q['search']]
        ids += got; off += 50
        if not got or 'continue' not in j: whole = True; break
    json.dump({'word': word, 'total': total, 'ids': ids, 'whole': whole}, open(p, 'w'))
    print(word, 'total', total, 'fetched', len(ids), 'distinct', len(set(ids)), 'whole' if whole else 'NOT WHOLE', flush=True)
