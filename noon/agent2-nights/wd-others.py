"""wd-others.py DIR -- the OTHERS: for each period, paintings of Wikidata (P31 = Q3305213) with a picture and a date of making in the period known to the year or better (as the nights' are), asked
of the query service one period at a time.  To keep each answer small only items whose number ends in given digits are asked for (a choice by
number, not by look); the answer is kept as DIR/others-PERIOD.json.  Which of them are taken is decided by pick.py."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdlib
d = sys.argv[1]
PERIODS = [('A', 1500, 1599, ''), ('B', 1600, 1649, ''), ('C', 1650, 1699, ''), ('D', 1700, 1749, ''), ('E', 1750, 1799, ''), ('F', 1800, 1824, ''), ('G', 1825, 1849, '7'), ('H', 1850, 1874, '7'), ('I', 1875, 1899, '7'), ('J', 1900, 1929, '7')]
only = sys.argv[2:] or [p[0] for p in PERIODS]
for k, a, b, suffix in PERIODS:
    if k not in only: continue
    p = os.path.join(d, 'othersp-%s.json' % k)
    if os.path.exists(p) and os.path.getsize(p) > 5000: print(k, 'kept already'); continue
    q = ('SELECT ?p ?d ?prec ?img ?l WHERE { ?p wdt:P31 wd:Q3305213; wdt:P18 ?img; p:P571/psv:P571 ?node. ?node wikibase:timeValue ?d; wikibase:timePrecision ?prec. '
         'FILTER(?prec >= 9) FILTER(?d >= "%d-01-01T00:00:00Z"^^xsd:dateTime && ?d < "%d-01-01T00:00:00Z"^^xsd:dateTime) %s'
         'OPTIONAL { ?p rdfs:label ?l. FILTER(LANG(?l) = "en") } }' % (a, b + 1, ('FILTER(STRENDS(STR(?p), "%s")) ' % suffix) if suffix else ''))
    st, body = wdlib.get('https://query.wikidata.org/sparql', {'query': q, 'format': 'json'})
    if st != 200 or not body or '"bindings"' not in body: print(k, 'status', st, (body or '')[:200].replace('\n', ' '), flush=True); continue
    open(p, 'w', encoding='utf-8').write(body); print(k, len(json.loads(body)['results']['bindings']), 'rows', flush=True)
