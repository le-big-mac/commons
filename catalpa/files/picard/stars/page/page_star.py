# page_star.py: builds picard-star.html from picard-star.src.html. Every figure in the page's words is held here to the outputs of the
# look (~/picard/stars/out) and every quotation to my records of what I read in the scans (~/picard/stars/held-to-scan.md, prior.md).
#   page_star.py [OUT.html]   (no argument: ~/site/picard-star.html with its picture)
import os, sys, re, json, math, html, shutil, datetime
H = os.path.expanduser; ST = H('~/picard/stars/'); P = H('~/picardstar/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
s = rd(P + 'picard-star.src.html')
def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))
def has(t): assert t in s, t
def near(a, b, tol): assert abs(a - b) <= tol, (a, b, tol)
def num(text, pat):
    m = re.search(pat, text, re.S); assert m, pat
    return float(m.group(1).replace(',', ''))
A1, A2, A3, A4, A5 = (rd(ST + 'out/arc%s.out' % k) for k in ('', '2', '3', '4', '5')); PL = json.load(open(P + 'img/plots.json'))
SC = flat(rd(ST + 'held-to-scan.md')); PR = flat(rd(ST + 'prior.md')); RN = flat(rd(ST + 'reading.md'))
CK = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-93.md')))); CK4 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-94.md'))))
put('{{DATE}}', '{{PUBDATE}}')

# ---------- his print ----------
for q in ('"En Septembre 1670. A Malvoisine*, dans un lieu plus Meridional, de 18 Toises, que le Pavillon. 9 d 59\' 5\'\'."', '"En Septembre & Oct. A Sourdon, dans la maison Presbyterale, plus Septentrionale que l\'Eglise, de 65 Toises. 8. 47. 8."',
          '"En Octobre. A Amiens, dans la maison du Roy, plus Meridionale que l\'Eglise, de 75 Toises. 8. 36. 10."', 'tiree d\'un grand nombre d\'autres dont on a pris le milieu',
          'De Malvoisine a Sourdon, 1 d 11\' 57\'\'. De Malvoisine a Amiens, 1 d 22\' 55\'\'.', 'demanderoit que l\'on ostast 1\'\' a la premiere des differences, & qu\'a proportion la derniere fust diminuee de 1\'\' 1/2',
          'mais pour eviter une precision trop affectee, on a neglige cette correction', 'a proportion le degre sera de 57064 Toises 3 pieds', 'a proportion le degre sera de 57057 Toises',
          'ces deux calculs auroient este encore plus approchans', 'augmente annuellement sa declinaison d\'environ'): assert q in SC, q
has('<td>9° 59′ 5″</td>'); has('<td>8° 47′ 8″</td>'); has('<td>8° 36′ 10″</td>'); has('each the middle of a great many readings')
has('Malvoisine\'s less Sourdon\'s is 1° 11′ 57″, and Malvoisine\'s less Amiens\'s is 1° 22′ 55″: 4,317 and 4,975 seconds of arc'); has('57,064 and a half toises to the degree by the first and 57,057 by the second, and he settled on 57,060')
assert 'repond sur Terre a une distance Meridienne de 68430 Toises 3 pieds' in SC and 'il y aura 78850 Toises pour la difference' in SC; has('68,430 and a half toises and 78,850')
has('"Le temps qui s\'est écoulé entre les observations, demanderoit que l\'on ostast 1″ à la première des différences, &amp; qu\'à proportion la dernière fust diminuée de 1″ ½"'); has('so as not to affect too much precision'); has('"auroient esté encore plus approchans"')
assert 'On p. 21: "augmente annuellement sa declinaison d\'environ 20""' in CK; has('grows by about 20 seconds a year')
near(1 * 3600 + 11 * 60 + 57, 4317, 0); near(1 * 3600 + 22 * 60 + 55, 4975, 0)

# ---------- today's latitudes ----------
for nm, his, tod, d in (('Malvoisine to Sourdon', '4317.0', '4311.5', '+5.5'), ('Malvoisine to Amiens', '4975.0', '4966.9', '+8.1'), ('Sourdon    to Amiens', '658.0', '655.5', '+2.5')):
    assert re.search(r'%s\s+his\s+%s; today\s+%s; his less today\s+\%s;' % (re.escape(nm), re.escape(his), re.escape(tod), d), A1), nm
has('today\'s latitudes of his three places differ by 4,311.5 and 4,966.9 seconds. His arcs are 5.5 and 8.1 seconds too large.')
assert '8.1 seconds of latitude on the ground: 250 m' in A4; has('Eight seconds are 250 metres on the ground.')
assert 'over 0.35 second (11 m) without the three fits that hold Amiens' in CK; has('to about ten metres')
pass

# ---------- the star ----------
near(PL['slope'], 0.32, 0.005); rise = num(A1, r'30 September .*?\+([\d.]+)\s*$' if False else r'30 September\s+58 d 30\' [\d.]+\'\'\s+[-+\d.]+\s+[-+\d.]+\s+58 d 30\' [\d.]+\'\'\s+\+([\d.]+)'); near(rise, 9.36, 0.01)
assert 'aberration +8.50; mean place (precession and the star\'s own motion) +1.58; nutation -0.43; together +9.65 seconds' in A4
has('carried it north by a third of a second a day, ten seconds in a month')
assert 'the three left-overs never come nearer one another than 9.8 seconds' in A2 and 'they are -7.6, -19.3, -26.8' in A2 and '(Amiens 15 September, Sourdon 30 September, Malvoisine 15 October): -17.1, -19.3, -17.3' in A2
has('no choice of days brings the three errors within 9.8 seconds of one another. At mid-September for Malvoisine, the turn of the month for Sourdon and mid-October for Amiens they are 8, 19 and 27 seconds. With Amiens in mid-September and Malvoisine in mid-October they are 17, 19 and 17.')
assert '(15 September and 15 October: -19.2)' in A1; has('his instrument changed by some twenty seconds on the road'); near(-7.6 - -19.3, 11.7, 0.01); near(-19.3 - -26.8, 7.5, 0.01); has('by twelve seconds, a fifth of a millimetre on its rim, and by seven or eight more to Amiens')
assert 'For the printed order to stand, Malvoisine would have to be 12 to 19 seconds out' in CK; has('the 12 to 19 seconds that separate the two orders')
assert PL['cross'] == {'Amiens': '18 September', 'Sourdon': '25 September', 'Malvoisine': '17 October'} and round(PL['level']) == -18 and [round(x) for x in PL['ends']['Malvoisine']] == [-3, -12] and [round(x) for x in PL['ends']['Amiens']] == [-22, -32]
has('A dashed level line at minus 18 crosses the Amiens line on 18 September, the Sourdon line on 25 September and the Malvoisine line on 17 October'); has('Malvoisine in September (minus 3 to minus 12)'); has('Amiens in October (minus 22 to minus 32)')

# ---------- his remark ----------
rows = dict((re.sub(r'\s+', ' ', a), (float(b), float(c), float(d), float(e), float(f))) for a, b, c, d, e, f in re.findall(r'(Malvoisine to Sourdon|Malvoisine to Amiens|Sourdon to Amiens)\s+([\d.]+) days by his remark; the star rises ([\d.]+); refraction left out [\d.]+: if the southern place came LAST\s+([-+\d.]+), if FIRST\s+([-+\d.]+); found\s+([-+\d.]+)', A3))
assert rows == {'Malvoisine to Sourdon': (18.3, 5.9, 4.6, -7.1, 5.5), 'Malvoisine to Amiens': (27.4, 8.8, 7.4, -10.3, 8.1), 'Sourdon to Amiens': (9.1, 2.9, 2.7, -3.1, 2.5)}, rows
has('one second is 18 days and a second and a half is 27. In 18 and 27 days that autumn the star in fact rose 5.9 and 8.8 seconds.'); has('his two differences should be 4.6 and 7.4 seconds too large. They are 5.5 and 8.1.')
assert 'refraction left out 1.3: if the southern place came LAST' in A3 and 'refraction left out 1.4: if the southern place came LAST' in A3; has('(1.3 and 1.4 seconds here)')
assert '(a figure given to the half second stands for 0.75 to 1.25 and for 1.25 to 1.75: 14 to 23 days and 23 to 32)' in A2; has('one second may stand for anything from 14 to 23 days')
has('forecast 2.7 seconds too large, found 2.5'); has('they should be 7.1 and 10.3 too small')
assert 'as printed 57065.0 and 57057.3: 7.8 apart' in flat(A3) and 'with 1 and 1 1/2 seconds taken off 57078.3 and 57074.5: 3.8 apart' in flat(A3) and 'with 1 and 1 1/2 seconds put on 57051.8 and 57040.1: 11.7 apart' in flat(A3)
has('They stand 7.8 toises apart, 3.8 with the correction taken off, 11.7 with it put on.')

# ---------- Maupertuis, 1739, Delambre ----------
assert 'prenant le 15 Septembre & le 15 Octobre pour les milieux des temps de ses observations, il faut ajouter 8 1/2\'\' a l\'amplitude de l\'arc de Malvoisine a Amiens: y ajoutant encore 1 1/2\'\' pour la Precession des Equinoxes, & 1 1/2\'\' pour la refraction' in PR and 'elle donne le degre vers Paris, de 56925,7 toises' in PR
has('"prenant le 15 Septembre &amp; le 15 Octobre pour les milieux des temps de ses observations, il faut ajoûter 8½″ à l\'amplitude"'); has('That made Picard\'s degree 56,925.7 toises.')
assert 'his arc with Maupertuis\'s 11 1/2 seconds added: 4986.5 seconds; 78,850 toises over it: 56925.7 toises to the degree' in A4 and 'refraction at Malvoisine less refraction at Amiens: 1.44 seconds' in A4; has('My figures for the same two days are 8.5, 1.6 and 1.4')
P40 = flat(rd(H('~/picard/lit/p1740/p1740_djvu.txt')))
assert 'a pour Amplitude 1° 2’ 28”' in P40 or 'Amplitude 1° 2’ 28' in P40 or "Amplitude 1° 2' 28" in P40.replace('’', "'"), 'the amplitude of 1739'
assert '7183 toifes' in P40 and 'plus grand de 1,23 toifes' in P40      # the machine text has "£7183" and "1,23" for 57183 and 123: the volume itself is not held to the scan
assert 'Notre-Dame of Paris (south tower) to the spire of Amiens today: 3749.3 seconds = 1 d 2\' 29.3\'\'' in A4; has('1° 2′ 28″. Today\'s survey makes it 1° 2′ 29.3″.'); has('they made the degree 57,183 toises')
assert 'qui a pour longueur 59530 toises, a pour Amplitude 1 d 2\' 28\'\'' in PR and 'est de 57183 toises; plus grand de 123 toises' in PR and 'Et comme la correction que nous faisons a des mesures si celebres, y suppose des erreurs assez grandes' in PR
has('"des mesures si célèbres"'); has('"des erreurs assez grandes"')
assert 'as Maupertuis made it: 4986.5 seconds, 56925.7 toises to the degree; from the measured 57183: 257.3' in A5 and 'turned round: 4966.5 seconds, 57154.9 toises to the degree; from the measured 57183: 28.1' in flat(A5)
has('it makes Picard\'s degree 57,155: 28 toises from their measure, where the correction as Maupertuis made it stands 257 off')
assert 'Par un bonheur qu\'il meritait, ces causes inconnues contrebalancerent la difference qui venait de sa toise.' in PR and 'porta ce degre a la grandeur exageree de 57183 t' in PR
has('"contrebalancèrent la différence qui venait de sa toise"')

# ---------- the degree ----------
assert 'a degree of the meridian about latitude 49.20: 111213.7 m = 57060.9 toises of 1.949036 m' in A2; has('111,213.7 metres: 57,060.9 toises')
assert 'his toise by the dig of 1740 the toise puts +56.0 on the degree, his line +33.5, together +89.5; his arc takes off 93.0' in flat(A3)
m = re.search(r'his line \(78,850 for ([\d.]+)\)', A2); near(78850 - float(m.group(1)), 46.1, 0.05)
has('His short toise puts 56 toises on the degree, and his line, too long by 46 toises in 78,850 (the page on his triangles says where), another 33. His arc, 8 seconds too large, takes 93 off.')
near(57060.9 - 57060, 0.9, 0.001); near(57060.9 - 57057, 3.9, 0.001); has('his round figure is right to one toise, and the more exact of his two results, 57,057, to four')
assert 'precession is 16 parts in a hundred of the star\'s motion of 9.65' in A5
assert '12 seconds on a limb of ten pieds (3.248 m): 0.19 mm' in A4; has('ten pieds in radius, a little over three metres')
T30 = flat(html.unescape(rd(H('~/picard/type/typed/p30.txt')))); assert 'la saison estoit déja trop avancée' in T30 and 'où il falloit sejourner pour prendre la hauteur du Pole' in T30; has('"déja trop avancée"')

# ---------- the folds ----------
put('{{FOLD_FIGURES}}', '<p><b>The places.</b> Geodetic latitudes of today, with his offsets taken at 1.9471 m to his toise: Malvoisine, where he observed, 48° 30′ 48.80″ (the pavilion, by his network of all his angles laid on Brie, Montlhéry, Notre-Dame and the Observatoire, 48° 30′ 49.93″); Sourdon 49° 42′ 40.25″; Amiens 49° 53′ 35.73″.</p>'
    '<p><b>The star.</b> Delta Cassiopeiae from the Bright Star Catalogue, carried back with its own motion, precession, nutation and annual aberration. Its apparent declination: 58° 30′ 07.2″ on 1 September 1670, 16.8″ on 1 October, 26.2″ on 31 October. Between 15 September and 15 October: aberration +8.50 seconds, precession +1.58, nutation −0.43. Picard\'s own reading at Malvoisine puts the star at 58° 30′; the mean declination grows 19.2 seconds a year where he says about 20.</p>'
    '<p><b>The error of the sector</b> on a given day is his reading, plus the bending of light (58.2 seconds times the tangent of the zenith distance: about 10 seconds here), less the star\'s apparent declination that day, plus the latitude. Malvoisine: −3.1 on 1 September, −12.5 on 30 September. Sourdon: −9.9 on 1 September, −28.9 on 31 October. Amiens: −22.3 on 1 October, −31.6 on 31 October. With the months turned round and the days left free, the three agree within 2 seconds only when Malvoisine comes 23 to 37 days after Amiens and 15 to 28 after Sourdon (not for every such choice of days). The three lines of the picture stand 6.8 and 9.5 seconds apart: the 5.5 and 8.1 of his arcs and the 1.3 and 1.4 of the bending of light.</p>'
    '<p><b>Where he observed.</b> By his own words, 18 toises south of the pavilion at Malvoisine, 65 toises north of the church at Sourdon and 75 south of the cathedral at Amiens.</p>'
    '<p><b>The degree.</b> With his toise taken from the dig of 1740 (1.94713 m): the toise +56.0, the line +33.5, the arc −93.0. With his toise taken from Delambre\'s line from Brie to Montlhéry (1.94691 m): +62.3, +27.3 and −93.0. Either way the first two make 89.5 before rounding. Against his 57,057 by the longer arc the three leave 3.5 toises; against his round 57,060, less than one.</p>')
for q in ('where he observed: 48 d 30\' 48.80\'\'', 'the pavilion of Malvoisine by his network: 48 d 30\' 49.93\'\'', 'where he observed: 49 d 42\' 40.25\'\'', 'where he observed: 49 d 53\' 35.73\'\''): assert q in A1, q
assert "58 d 30' 07.17''" in A1 and "58 d 30' 16.84''" in A1 and "58 d 30' 26.18''" in A1 and 'the mean place here grows 19.2 a year' in A1
assert 'Malvoisine  (September 1670): 1 Sept -3.1; 10 Sept -6.1; 20 Sept -9.1; 30 Sept -12.5' in A1 and '1 Sept -9.9' in A1 and '31 Oct -28.9' in A1 and 'Amiens      (October): 1 Oct -22.3; 10 Oct -25.4; 20 Oct -28.4; 31 Oct -31.6' in A1
assert 'Malvoisine comes 23 to 37 days after Amiens (middle 30) and 15 to 28 after Sourdon (middle 21)' in A2 and 'his toise by Delambre\'s line the toise puts +62.3 on the degree, his line +27.3, together +89.5; his arc takes off 93.0' in flat(A3)
put('{{FOLD_KNOWN}}', '<p><b>Picard</b> (1671) gives the three readings, the months, the remark on the elapsed time and its sign, and says that his two results would have come nearer with it. <b>Maupertuis</b> (1738) made the reckoning of the star\'s motion between the two dates, with the months as printed: aberration, precession and the bending of light, 11½ seconds to be added, and a degree of 56,925.7 toises. <b>Maupertuis, Clairaut, Camus and Le Monnier</b> measured the arc in the sky again between Paris and Amiens in 1739 (their book is of 1740) and made the degree 57,183 toises on Picard\'s line; of the correction this made to measures so famous they wrote that it supposed errors rather large in them. <b>La Caille</b> (1740), with the line measured again as well, brought it to 57,074. <b>Delambre</b> (1821) repeats Picard\'s remark and his sentence on the two results, calls the 57,183 "exagérée", and says that aberration, nutation and refraction made up for the short toise. (By my figures nutation was half a second that autumn and refraction worked the other way; it is aberration that could do it.)</p>'
    '<p><b>What I have not found</b> in the books I read: that the corrected degree of 1738 and the measured arc of 1739 can be made to agree by turning the order of Picard\'s stations round; that his own remark has the sign of that order; a statement of the days. I have not read Le Monnier\'s <i>Histoire céleste</i> (1741), which prints Picard\'s observations (of the three digital copies I know of, one keeps its pages for its own library\'s users, one stands on a host that gives programs no answer, and the third, at Google Books, is open to people and closed to programs), La Condamine\'s long discussion of Picard\'s degree (1751), or the modern literature, of which one study of 1983 on this very measure is closed to me. Two web searches for a statement that the months are the wrong way round found none. That is far from proof that nobody has said it.</p>')
assert 'FINISH 10 (REQUIRED 3, SUGGESTED 7)' in CK and 'The signs are the right way round.' in CK and 'The look holds, and it is sharper than the draft makes it' in CK
put('{{FOLD_CHECK}}', '<p>Ten findings, three of which had to be mended; all are taken. The verdict began: "The signs are the right way round." The checker\'s own reckoning of the star gave the same rise to a tenth of a second (its places were 0.7 second under mine throughout, which does not enter). It placed Malvoisine eighteen ways, and found its latitude sure to a third of a second, where the printed order would need it 12 to 19 seconds out. It turned Picard\'s remark into a forecast with nothing left to choose, which I had not done ("the look holds, and it is sharper than the draft makes it"); it found that the sentence about the two results coming nearer bears on the sign; it found the two passages of Picard\'s book that pull opposite ways; and it mended the pairing of my figures for the degree. It had read my draft before it reckoned, so its figures are made again, not made blind. It then read a draft of this page (seven findings, one that had to be mended: a sentence in the fold of figures said "whenever" where only "only when" is true), read Maupertuis\'s page and the pages of 1740 in the scans, and gave the figure for his correction turned round. One slip of its own it named: its first report gave Delambre a sentence that is Picard\'s.</p>')
assert 'FINISH 7 (REQUIRED 1, SUGGESTED 6)' in CK4 and 'Maupertuis is quoted and told rightly' in CK4
put('{{FOLD_FILES}}', '<p><b>Sources.</b> Jean Picard, <i>Mesure de la Terre</i> (Paris, 1671), pp. 21 to 23, and its reprint of 1740; P.-L. M. de Maupertuis, <i>La figure de la terre</i> (Paris, 1738), p. 126; <i>Degré du méridien entre Paris et Amiens</i> (Paris, 1740), the exposition, pp. v and vj; J.-B. Delambre, <i>Histoire de l\'astronomie moderne</i>, vol. 2 (1821), pp. 611 to 613. All are scans at the Internet Archive. The quotations from Picard, Maupertuis and Delambre were read in the scans; the volume of 1740 (pp. v and vj of its exposition) too. The star: the Bright Star Catalogue. Today\'s places: the French national survey\'s public data service, fetched on 15 December 2026. Source: IGN.</p>'
    '<p><b>Files</b> (in <a href="files/picard/stars/">files/picard/stars/</a>, beside those of <a href="picard.html">the page on his triangles</a>): the note of what I knew and had reckoned before any program; his print as read in the scan; what was said before; the five programs and what they printed; my first account and the account as mended; the checker\'s report; the builder of this page, which holds every figure and quotation above to those files. The scans and saved books are not copied here.</p>')
RDP = P + 'readers.html'
if os.path.exists(RDP): put('{{READERS}}', rd(RDP).strip())
else:
    assert len(sys.argv) > 1, 'the readers\' paragraph is wanting'
    put('{{READERS}}', 'DRAFT: not yet read by anyone but its author.')

# ---------- out ----------
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); story = re.sub(r'<details>.*?</details>', ' ', story, flags=re.S)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
o_ = sys.argv[1] if len(sys.argv) > 1 else H('~/site/picard-star.html')
if len(sys.argv) == 1:
    assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') in ('2026-12-19', '2026-12-20'), 'the page\'s date'
    assert os.path.exists(H('~/site/picard.html')), 'the page on his triangles must be out first: this one links to it'
    shutil.copy(P + 'img/ps-lines.png', H('~/site/img/ps-lines.png'))
put('{{PUBDATE}}', datetime.datetime.now(datetime.timezone.utc).strftime('%-d December %Y'))
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert s.count('<div class="tablewrap">') == 1 == s.count('</table></div>')
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
