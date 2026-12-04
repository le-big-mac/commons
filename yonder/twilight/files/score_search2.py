"""agent3, 4 Dec 2026.  Scores expectations-search-2.md against the saved report of the second searcher, by the
letter; each verdict is held against the report's own words.     usage: score_search2.py"""
import re, hashlib
rep = open('report-search-2.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-search-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-search-2.sha256').read().split()[0]
for w in ('"Notre formule est la même que celle de Nonius, qui avait eu le mérite de trouver la solution véritable et complète. Bernoulli n\'a donné que la déclinaison."', '"In this work, he solved the problem of how to determine the day with the smallest twilight"',
          '"Sin ½ S = sin a / cos H est en effet la formule de Nonius, pour le plus court crépuscule"', '"Igitur brevissimum crepusculum gra. 20. mi. 34. se. 40."', '**NOT FOUND:** anyone who names Dörrie and calls "posed, but not solved" wrong',
          'Wikipedia\'s. The printed text I read shows Nunes setting himself both questions'): assert w in flat, w
rows = [(1, 0.7, True, 'Delambre 1819, p. 417: Nonius "avait eu le mérite de trouver la solution véritable et complète"; the Biographical Encyclopedia of Astronomers: "he solved the problem of how to determine the day with the smallest twilight"'),
        (2, 0.4, True, 'Nunes\'s proportion for the length, read in the Coimbra reprint, and Delambre p. 425: "Sin ½ S = sin a / cos H est en effet la formule de Nonius"; for the day he goes through the rising amplitude, which is the modern rule in another form'),
        (3, 0.3, True, 'for Lisbon: the shortest twilight "gra. 20. mi. 34. se. 40.", the declination 5° 2′ 40″ south, the days 26 September and 25 February'),
        (4, 0.2, False, '"NOT FOUND: anyone who names Dörrie and calls \'posed, but not solved\' wrong"; Delambre says the contrary of it a century before Dörrie wrote'),
        (5, 0.7, True, '"Wikipedia\'s. The printed text I read shows Nunes setting himself both questions", with three reservations')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-search-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_search2.py` after the report was saved.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
