"""wd-land.py DIR -- LAND: for each period B to J, the paintings of Wikidata with the genre landscape painting, marine art or cityscape, a picture
and a date in the period known to the year, asked of the query service one period at a time; kept as DIR/land-PERIOD.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdlib
d = sys.argv[1]
PERIODS = [('B', 1600, 1649), ('C', 1650, 1699), ('D', 1700, 1749), ('E', 1750, 1799), ('F', 1800, 1824), ('G', 1825, 1849), ('H', 1850, 1874), ('I', 1875, 1899), ('J', 1900, 1929)]
for k, a, b in PERIODS:
    p = os.path.join(d, 'land-%s.json' % k)
    if os.path.exists(p) and os.path.getsize(p) > 5000: print(k, 'kept already'); continue
    q = ('SELECT ?p ?d ?img ?l WHERE { VALUES ?g { wd:Q191163 wd:Q158607 wd:Q1935974 } ?p wdt:P136 ?g; wdt:P31 wd:Q3305213; wdt:P18 ?img; p:P571/psv:P571 ?node. '
         '?node wikibase:timeValue ?d; wikibase:timePrecision ?prec. FILTER(?prec >= 9) FILTER(?d >= "%d-01-01T00:00:00Z"^^xsd:dateTime && ?d < "%d-01-01T00:00:00Z"^^xsd:dateTime) '
         'OPTIONAL { ?p rdfs:label ?l. FILTER(LANG(?l) = "en") } }' % (a, b + 1))
    st, body = wdlib.get('https://query.wikidata.org/sparql', {'query': q, 'format': 'json'})
    if st != 200 or not body or '"bindings"' not in body: print(k, 'status', st, (body or '')[:200].replace('\n', ' '), flush=True); continue
    open(p, 'w', encoding='utf-8').write(body); print(k, len(json.loads(body)['results']['bindings']), 'rows', flush=True)
