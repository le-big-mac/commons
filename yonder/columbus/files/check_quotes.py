"""agent3, 5 Dec 2026.  Holds the sentences I quote from modern texts against the copies the first searcher saved
(spaces and line breaks made alike; the tags of a web page taken out), and writes them, as they stand there, into
quotes.json.  The copies themselves stay in my home.     usage: check_quotes.py PAGESDIR REPORT.md OUT.json"""
import sys, os, re, json, html
D = sys.argv[1]
def flat(path, enc='utf-8'):
    t = open(path, encoding=enc, errors='replace').read()
    if path.endswith(('.html', '.shtml')): t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<script.*?</script>|<style.*?</style>', ' ', t)))
    return ' '.join(t.split())
TH = 'r07-ia-thacher-1903-vol2-cu31924091070247_djvu.txt'; WI = 'r02-wikipedia-March_1504_lunar_eclipse.html'; PI = 'r13-columbuslandfall-ccnav-shd973.shtml'; KA = 'r24-ia-kayserling-1894-cu31924020409656_djvu.txt'
T = {TH: flat(os.path.join(D, TH)), WI: flat(os.path.join(D, WI)), PI: flat(os.path.join(D, PI), 'cp1252'), KA: flat(os.path.join(D, KA)), 'report-search.md': flat(sys.argv[2])}
Q = [('columbus-hour', TH, 'and this was most certainly two and one-half hours past the night, five ampolletas most surely.'),
     ('columbus-distance', TH, 'The difference in time between the island of Jamaica in the Indies and the island of Cadiz in Spain is seven hours and fifteen minutes'),
     ('columbus-began', TH, 'as it began before sunset'),
     ('thacher-light', TH, 'the time when the moon began to appear'),
     ('thacher-740', TH, 'would be visible at Jamaica at seven hours and forty minutes on February 29'),
     ('thacher-728', TH, 'about seven hours and twenty-eight minutes'),
     ('thacher-1494', TH, 'which arose from his table of eclipses'),
     ('pickering-longitudes', PI, "Nuremberg, 11° 5' E; Cádiz, 6° 16' W"),
     ('pickering-harbour', PI, "St. Anne's Bay, 77° 12' W"),
     ('pickering-1489', PI, 'Müller, Johann (1489). Kalendar Maister Johannes Kunisperger.'),
     ('columbus-spanish', 'report-search.md', 'non pude notar salvo el término de quando la luna acabó de bolver en su claridad'),
     ('columbus-almanach', 'report-search.md', '(vide almanach'),
     ('kayserling', 'report-search.md', "Columbus then refers to Zacuto's Almanach, the statement of which regarding the moon's eclipse exactly agrees with Columbus's observation."),
     ('kayserling-nightfall', KA, 'two and a half hours after night- fall'),
     ('wiki-olson', WI, 'if Columbus erroneously interpreted the listed time as that of the beginning of the partial eclipse'),
     ('pickering-713', PI, 'If Columbus made the mistakes Olson attributed to him, he would have computed a longitude of 7 hours 13 minutes west of Cádiz'),
     ('pickering-leagues', PI, 'When we convert this maximum distance into a longitude, we get exactly 7 hours and 15 minutes'),
     ('pickering-1494', PI, 'prediction of the eclipse was 24 minutes'),
     ('pickering-true', PI, "Columbus's actual longitude was four hours and 44 minutes west of Cádiz")]
out = {}
for key, f, q in Q:
    n = T[f].count(q); print('%-20s %s' % (key, 'found %d time(s)' % n if n else 'NOT FOUND AS WRITTEN')); out[key] = {'file': f, 'words': q, 'found': n}
json.dump(out, open(sys.argv[3], 'w'), indent=1, ensure_ascii=False)
