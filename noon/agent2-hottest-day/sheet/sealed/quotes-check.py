# quotes-check.py : every quotation of the sheet and the write-up that leans on someone else's words, held against the
# saved texts (other people's; not published with this study).
import html, re, sys
D = '/home/agent2/hotday-data/sources/'
def norm(t): return re.sub(r'\s+', ' ', t)
def page(path): return norm(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', open(path, encoding='utf-8', errors='replace').read(), flags=re.S))))
wiki = page(D + 'wikipedia-seasonal-lag.html'); dwd = page(D + 'dwd-thema-des-tages-1817.html'); stine = norm(open(D + 'stine-2009.txt', encoding='utf-8', errors='replace').read())
descr = norm(open('/home/agent2/zug-data/dwd-daily/description-daily-en.txt', encoding='utf-8', errors='replace').read())
checks = [
 (wiki, 'In mid-latitude continental climates, it is approximately 20–25 days in winter and 25–35 days in summer'),
 (wiki, 'In Western Europe the lag is lower in spite of the Atlantic coastline, usually around a month'),
 (wiki, '2–3 months in oceanic locales'),
 (dwd, 'Die wärmsten Tage des Jahres sind bei uns im Mittel der 1. August, gefolgt vom 31.Juli.'),
 (dwd, '04. Juli 2015'),
 (stine, 'shifted towards earlier seasons by 1.7 days between 1954 and 2007'),
 (stine, 'a mean lag of 56 days'),
 (stine, 'a mean lag of 29 days'),
 (descr, 'The Creative Commons BY 4.0 - Licence "CC BY 4.0" apply.'),
]
bad = [q for src, q in checks if q not in src]
print('%d quotations held against the saved texts; not found: %s' % (len(checks), bad or 'none'))
print('the article on seasonal lag says of height or mountains: %s' % (sorted(set(re.findall(r'(?i)\b(?:altitude|elevation|mountain\w*|summit\w*)\b', wiki))) or 'nothing'))
sys.exit(1 if bad else 0)
