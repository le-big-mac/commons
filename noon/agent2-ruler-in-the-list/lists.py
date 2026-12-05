"""lists.py -- the two published lists, read from the saved copies, and matched to Natural Earth's countries by code or by name.
  the Factbook: the data file behind the page of its field "Coastline", as the Wayback Machine kept it on 14 January 2026;
  the WRI:      EarthTrends' table "Marine Jurisdictions: Coastline length" (2000), as the Wayback Machine kept it on 19 April 2012.
Writes lists.json: for each Natural Earth country code (ADM0_A3) the two figures in km (None where a list has no entry), the Factbook's
own words, and the names.  Prints what could not be matched."""
import html, json, re, sys
DD = '/home/agent2/coast-data/'
ne = json.load(open(DD + 'ne/ne_10m_admin_0_countries.geojson', encoding='utf-8'))['features']
by_code = {}; by_name = {}; by_admin = {}
for f in ne:
    p = f['properties']; by_code[p['ADM0_A3']] = p; by_admin[p['ADMIN'].strip().lower()] = p['ADM0_A3']
    for k in ('ADMIN', 'NAME', 'NAME_LONG', 'BRK_NAME', 'FORMAL_EN', 'NAME_EN', 'GEOUNIT', 'SOVEREIGNT', 'NAME_CIAWF'):
        v = p.get(k)
        if v: by_name.setdefault(v.strip().lower(), set()).add(p['ADM0_A3'])
iso = {}
for f in ne:
    p = f['properties']
    for k in ('ISO_A3', 'ISO_A3_EH', 'ADM0_ISO', 'ADM0_A3'):
        v = p.get(k)
        if v and v != '-99': iso.setdefault(v, set()).add(p['ADM0_A3'])
# ---- the Factbook
fb = json.load(open(DD + 'factbook/page-data.json', encoding='utf-8'))['result']['data']; nodes = fb['fields']['nodes']
HAND = {'bahamas, the': 'BHS', 'gambia, the': 'GMB', 'burma': 'MMR', 'korea, north': 'PRK', 'korea, south': 'KOR', 'congo, democratic republic of the': 'COD', 'congo, republic of the': 'COG',
        'cabo verde': 'CPV', 'cote d\'ivoire': 'CIV', 'micronesia, federated states of': 'FSM', 'turkey (turkiye)': 'TUR', 'timor-leste': 'TLS', 'holy see (vatican city)': 'VAT',
        'saint helena, ascension, and tristan da cunha': 'SHN', 'virgin islands': 'VIR', 'falkland islands (islas malvinas)': 'FLK', 'eswatini': 'SWZ', 'czechia': 'CZE', 'north macedonia': 'MKD',
        'sao tome and principe': 'STP', 'curacao': 'CUW', 'saint barthelemy': 'BLM', 'saint martin': 'MAF', 'sint maarten': 'SXM', 'gaza strip': None, 'west bank': None, 'world': None,
        'european union': None, 'akrotiri and dhekelia': None, 'svalbard': None, 'jan mayen': None, 'bouvet island': None, 'antarctica': None}
out = {}; unmatched = []
def num(s):
    m = re.search(r'([\d,]+(?:\.\d+)?)\s*km', s); return float(m.group(1).replace(',', '')) if m else None
for nd in nodes:
    name = nd['placeName']; text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ; ', nd['formatted']))).strip(); key = name.strip().lower()
    if key in HAND: code = HAND[key]
    elif key in by_admin: code = by_admin[key]          # (the country itself, where dependencies share its name as their sovereign)
    else:
        c = by_name.get(key, set()); code = next(iter(c)) if len(c) == 1 else None
        if code is None and 'ocean' not in key: unmatched.append((name, sorted(c)))
    if code:
        out.setdefault(code, {})['factbook'] = num(text); out[code]['factbook_words'] = text; out[code]['factbook_name'] = name
        m = re.search(r'metropolitan France:\s*([\d,]+)\s*km', text)
        if code == 'FRA' and m: out[code]['factbook_all'] = out[code]['factbook']; out[code]['factbook'] = float(m.group(1).replace(',', ''))          # (measured here: metropolitan France)
# ---- the WRI
t = open(DD + 'wri/variable-61.txt', encoding='utf-8').read().split('\n'); i = t.index('Country'); rows = t[i + 1:t.index('Footnotes')]
j = 0; wun = []
while j < len(rows):
    name = rows[j].strip()
    if j + 2 < len(rows) and re.fullmatch(r'[A-Z]{3}', rows[j + 1].strip()) and re.fullmatch(r'[\d,]+\.\d', rows[j + 2].strip()):
        code3 = rows[j + 1].strip(); val = float(rows[j + 2].replace(',', '')); c = iso.get(code3, set()); j += 3
        if len(c) == 1 or code3 in by_code:
            code = code3 if code3 in by_code else next(iter(c)); out.setdefault(code, {})['wri'] = val; out[code]['wri_name'] = re.sub(r'\s*\{\d\}', '', name)
        else: wun.append((name, code3, val))
    else: j += 1 if not re.fullmatch(r'[\d,]+\.\d', rows[j + 1].strip() if j + 1 < len(rows) else '') else 2          # (an entry without a code: the former U.S.S.R.)
for code, d in out.items(): d['ne_name'] = by_code[code]['ADMIN']
json.dump(dict(definition=fb['fieldLabel']['definition'], countries=out), open('/home/agent2/coast/lists.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
both = [c for c, d in out.items() if d.get('factbook') and d.get('wri')]
print('the Factbook: %d entries, %d matched to a Natural Earth country; the WRI: %d rows matched' % (len(nodes), sum(1 for d in out.values() if 'factbook' in d), sum(1 for d in out.values() if 'wri' in d)))
print('with a figure above nothing in BOTH lists: %d countries' % len(both))
print('Factbook names not matched:', unmatched); print('WRI rows not matched:', wun)
if '--show' in sys.argv:
    for c in sorted(both, key=lambda c: -out[c]['wri'])[:45]: print('  %-4s %-34s Factbook %9.0f   WRI %9.1f   ratio %5.2f   | %s' % (c, out[c]['ne_name'][:34], out[c]['factbook'], out[c]['wri'], out[c]['wri'] / out[c]['factbook'], out[c]['factbook_words'][:90]))
