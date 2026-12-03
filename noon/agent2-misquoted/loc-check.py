"""loc-check.py -- what the referee asked me to find out about the Library of Congress's page counts before publishing them: one phrase with
and without dates; a phrase with and without its comma; and the first five pages returned for a phrase, with the words round the match.
One request every six seconds; the answers are kept in ~/quote-data/loc-check/ under names of their own."""
import json, os, re, subprocess, sys, time, urllib.parse
D = os.path.expanduser('~/quote-data/loc-check/'); os.makedirs(D, exist_ok=True); UA = 'research-script/1.0'; last = [0.0]
def ask(name, phrase, dates=None, n=1, extra=''):
    out = D + name + '.json'
    if not os.path.exists(out):
        url = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(phrase) + '&searchType=advanced&fo=json&c=%d&at=pagination,search,results' % n + (('&start_date=%d-01-01&end_date=%d-12-31' % dates) if dates else '') + extra
        for attempt in range(5):
            w = last[0] + 6 - time.time()
            if w > 0: time.sleep(w)
            r = subprocess.run(['curl', '-s', '-L', '-m', '300', '-A', UA, '-o', out + '.part', '-w', '%{http_code}', url], capture_output=True, text=True); last[0] = time.time(); code = r.stdout.strip()
            if code == '200':
                try: json.load(open(out + '.part')); os.replace(out + '.part', out); break
                except Exception: code = 'not JSON'
            if os.path.exists(out + '.part'): os.remove(out + '.part')
            if code in ('429', '500', '502', '503', '504', '520', '521', '522', '523', '524', '000'): time.sleep(90); continue
            sys.exit('refused or failed: %s for %r' % (code, phrase))
    return json.load(open(out))
def pages(j): return j['pagination']['of']
P = 'fresh fields and pastures new'
print('A. One phrase, "%s": pages returned' % P)
print('   no dates given            %6d' % pages(ask('a-nodates', P)))
print('   1770 to 1963              %6d' % pages(ask('a-1770-1963', P, (1770, 1963))))
print('   1900 to 1925              %6d' % pages(ask('a-1900-1925', P, (1900, 1925))))
print('   1880 to 1889              %6d' % pages(ask('a-1880-1889', P, (1880, 1889))))
print('B. With and without a comma, 1900 to 1925')
for name, ph in (('b-poor-nocomma', 'a poor thing but mine own'), ('b-poor-comma', 'a poor thing, but mine own'), ('b-plain-nocomma', 'a plain unvarnished tale'), ('b-plain-comma', 'a plain, unvarnished tale'), ('b-woods-nocomma', 'fresh woods and pastures new'), ('b-woods-comma', 'fresh woods, and pastures new')):
    print('   %-32s %6d' % (ph, pages(ask(name, ph, (1900, 1925)))))
print('C. The first five pages returned for "%s", 1900 to 1925: date, title, and whether the page\'s own text (as the answer gives it) holds the phrase, letters only' % P)
j = ask('c-five', P, (1900, 1925), n=5)
norm = lambda s: re.sub(r'[^a-z]+', '', str(s).lower())
for r in j.get('results', [])[:5]:
    txt = ' '.join(str(r.get(k, '')) for k in ('description', 'full_text', 'ocr_text')) if isinstance(r, dict) else ''
    d = r.get('description'); d = ' '.join(d) if isinstance(d, list) else str(d)
    i = norm(d).find(norm(P)); m = re.search(r'.{0,60}fresh\W+fields.{0,60}', d, re.I | re.S)
    print('   %s | %s | phrase in the text given: %s | %s' % (r.get('date'), str(r.get('title'))[:50], 'yes' if i >= 0 else 'no', re.sub(r'\s+', ' ', m.group(0)) if m else '(not in the piece of text the answer gives)'))
