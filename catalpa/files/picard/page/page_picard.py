# page_picard.py: builds picard.html from picard.src.html. Every figure in the page's words is held here to the outputs of
# the three runs (~/picard/out, ~/picard/next/after/out, ~/picard/third/out) and of the looks made after them, and every quotation to my record
# of what I read in the scans.   page_picard.py [OUT.html]   (no argument: ~/site/picard.html with its two pictures)
import os, sys, re, json, math, html, hashlib, shutil, datetime
H = os.path.expanduser; R = H('~/picard/'); N = R + 'next/'; T3 = R + 'third/'; P = H('~/picardpage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
s = rd(P + 'picard.src.html')
def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))
def has(t): assert t in s, t
def near(a, b, tol): assert abs(a - b) <= tol, (a, b, tol)
def num(text, pat):
    m = re.search(pat, text, re.S); assert m, pat
    return float(m.group(1).replace(',', ''))

# ---------- the three seals ----------
for lst, n, at in ((R + 'sheet/SHA256SUMS-picard', 305, '2026-12-15T20:07:20Z'), (N + 'sheet/SHA256SUMS-next', 51, '2026-12-15T21:22:31Z'), (T3 + 'sheet/SHA256SUMS-third', 106, '2026-12-16T03:00:01Z')):
    L = rd(lst).strip().split('\n'); assert len(L) == n
    bad = [l.split(None, 1)[1].strip() for l in L if hashlib.sha256(open(l.split(None, 1)[1].strip(), 'rb').read()).hexdigest() != l.split()[0]]; assert bad == [], bad
    assert rd(os.path.dirname(lst) + '/SEALED-AT').strip() == at
assert rd(R + 'sheet/DRAFT-SHA256').startswith('5590a10d98a5') and rd(N + 'sheet/DRAFT-SHA256').startswith('59adb7e0daab') and rd(T3 + 'sheet/DRAFT-SHA256').startswith('25c3cc85e5b6') and rd(T3 + 'sheet/DRAFT-AT').strip() == '2026-12-16T02:47:05Z'
RUN = json.load(open(R + 'out/run.json')); RO = rd(R + 'out/run.out'); R2 = rd(N + 'after/out/run-mended.out'); TD = rd(N + 'after/out/today.out'); SU = rd(N + 'after/out/sums.out')
PO = rd(R + 'after/out/polaris.out'); BE = rd(R + 'after/out/beside.out'); PL = json.load(open(P + 'img/plots.json')); SCK = rd(R + 'data/selfcheck.out'); CMP = rd(R + 'type/compare-1.out')
CAS = flat(rd(R + 'after/cassini1744.md')); DEL = flat(rd(R + 'after/prior-delambre.md')); ED = flat(rd(R + 'after/editors1740.md')); RN = flat(rd(N + 'after/reading.md'))
R3 = rd(T3 + 'out/run.out'); TIE = rd(T3 + 'after/out/tie.out'); SCL = rd(T3 + 'after/out/scale.out'); ML = rd(N + 'after/out/mill.out'); RS = rd(N + 'after/out/routes_sum.out'); NC = rd(N + 'after/out/northcost.out')
JQ = flat(rd(N + 'after/jonquieres.md')); R3N = flat(rd(T3 + 'after/reading.md')); CK3 = rd(T3 + 'data/check.out')
TY = {f: flat(html.unescape(rd(R + 'type/typed/' + f))) for f in ('p28.txt', 'p30.txt', 'p33.txt')}
put('{{DATE}}', '{{PUBDATE}}')

# ---------- the typing and his print ----------
assert 'list lines matched 205: same figures 201, different 4' in CMP; pass
assert len(re.findall(r'^\s+SUM\s+\+0"\s*$', SCK, re.M)) == 17; pass
d = [abs(float(x)) for x in re.findall(r'(?:SINE|COS)\s.*?: ([+-][\d.]+) pieds', SCK)]; assert len(d) == 58 and sum(1 for x in d if x <= 3.0) == 48; pass
assert 'observed angles 79' in RO; has('From his 79 observed angles and his base alone')
assert '57060' in rd(R + 'lit/p1671/p1671_djvu.txt'); has('His answer was 57,060 toises to the degree.')
assert 'SIDE | - | AB | 5663 | - | de mesure actuelle.' in html.unescape(rd(R + 'type/typed/p24.txt')); has('a base of 5,663 toises')

# ---------- the two later surveys ----------
res = dict(re.findall(r'^\s+[A-Z] (\w+)\s+his station falls ([\d.]+) m', TD, re.M)); assert res == {'Brie': '0.8', 'Clermont': '3.1', 'Coivrel': '1.4', 'Sourdon': '0.7', 'Amiens': '0.7'}, res
has('five of Delambre\'s stations fall 0.7 m (Sourdon, Amiens), 0.8 m (Brie), 1.4 m (Coivrel) and 3.1 m (Clermont) from today\'s steeples')
assert re.search(r'1740 on Delambre \(his Jonquieres as the mill\)\s+none left out:\s+fit 1\.1 toises \(largest 1\.5\)', R3) and 'the lines between the same marks in both: +3.4, +1.5, +0.9; their middle +1.5' in R3 and re.search(r'as the mill\)\s+none left out:\s+fit 1\.1 toises \(largest 1\.5\), size 0\.999742', R3)
has('agree in shape to about one toise, and in size to between one and three parts in 10,000')
assert 'entre Brie et mon signal de Montlheri 13101.4' in RN and 'Reduction au centre de la tour + 5.8' in RN and 'de 13108,32 toises' in CAS; has('<td>13,108.32 toises</td>')
side = [x for x in RUN['l1']['sides'] if x['side'] == 'CD'][0]; near(side['toises'], 13121.5, 0.01); near(side['metres'], 25545.79, 0.01); near(side['metres'] / 1.949036, 13106.9, 0.05)
near((13101.4 + 5.8) * 1.949036 - side['metres'], 0.6, 0.05); has('<td>13,107.2 toises (to a signal on a wall, 13,101.4, and his own reduction to the tower, 5.8)</td>'); has('25,545.79 m, which is 13,106.9 toises'); has('differ by 0.6 m in 25.5 km')
for q in ('fit fouiller dans les lieux ou l\'on en voyoit les vestiges', '5657 toises 2 pieds 8 pouces, au lieu de 5663 toises', 'plus petite de pres de 96 toises', 'quoiqu\'il assure positivement qu\'il s\'est servi de la toise du Chatelet'): assert q in CAS, q
has('"fit fouiller dans les lieux où l\'on en voyoit les vestiges"'); has('"5657 toises 2 pieds 8 pouces, au lieu de 5663 toises"')
sc = {x['side']: x['scale'] for x in RUN['l1']['sides']}; assert ['%.5f' % sc[k] for k in ('CD', 'DS', 'DZ')] == ['1.94687', '1.94712', '1.94710']; has('give 1.94687, 1.94712 and 1.94710 m to his toise')
near((5657 + 2 / 6 + 8 / 72) / 5663 * 1.949036, 1.9471, 0.00005); has('The dig of 1740 makes it 1.9471.')
assert 'etoient reellement plus petites que les notres' in CAS; has('"étoient réellement plus petites que les nôtres"')
nn = [sc[k] for k in ('IL', 'IN', 'LN', 'NV')]; assert '%.4f' % min(nn) == '1.9429' and '%.4f' % max(nn) == '1.9466' and len(sc) == 7; has('(The four northern sides give less, 1.9429 to 1.9466')

# ---------- his north ----------
assert 'cette ligne NV décline de 18°. 55\' du Nord vers l\'Occident' in TY['p33.txt']
dl = num(TD, r'from Sourdon: ([\d.]+) west of north'); tdy = num(TD, r'today\'s bearing: ([\d.]+)'); near(dl, 18.8050, 1e-4); near(tdy, 18.8057, 1e-4)
assert '%.1f' % ((dl % 1) * 60) == '48.3' == '%.1f' % ((tdy % 1) * 60); near((18 + 55 / 60 - dl) * 60, 6.7, 0.05); near((18 + 55 / 60 - tdy) * 60, 6.7, 0.05)
has('has 18 degrees 48.3 minutes for the line to the spire, and today\'s survey gives the same')
assert 'Celle de Sourdon a Amiens, de 18 51 14 a l\'occident.' in CAS and 'is 18 d 48.4\' west of Sourdon\'s own north' in rd(R + 'after/out/c1744north.out'); has('the verifiers of 1740 give the same line from the meridian of Paris, which comes to 18 degrees 48.4 minutes at Sourdon'); has('Picard\'s north was 6.7 minutes of arc off, to the east.')
assert 'Picard, three observed angles (RNL + TNR + TNV): 165 d 46\' 40"; Delambre (Table IV): 165 d 45\' 28"; today\'s survey: 165 d 45\' 29"' in TD
has('165 degrees 46 minutes 40 seconds round from the steeple of Coivrel; Delambre and today\'s survey have 165 degrees 45 minutes 28 or 29 seconds')
nv_m = [x for x in RUN['l1']['sides'] if x['side'] == 'NV'][0]['metres']; near(72 / 206264.8 * nv_m, 7.6, 0.05); assert 'is 72 seconds, 7.6 m at Amiens, where the towers of the west front stand 361 and 522 seconds off' in RN and round(361 / 72) == 5 and round(522 / 72) == 7
has('The difference, 72 seconds, is 7.6 m at Amiens, where the towers of the cathedral\'s front stand five and seven times as far to the side')
near(num(PO, r'October 1670\s+polar distance: mean of date [\d.]+\', apparent ([\d.]+)'), 148.0, 0.05); assert 'le complément de la déclinaison de l\'Estoille Polaire estoit alors de 2°. 28\'' in TY['p33.txt']
for q in ('serait absolument insensible', 'Nous ne pourrions le comparer a aucun de ceux que nous avons observes 122 ans apres', 'J\'en excepterais Brie, Saint-Christophe, Sourdon et Amiens', 'Il a ete brule depuis notre mesure'): assert q in DEL or q in flat(rd(R + 'after/lit/delambre/ham2_djvu.txt')).replace('é', 'e').replace('û', 'u').replace('è', 'e').replace('à', 'a'), q
has('"serait absolument insensible"'); assert 'Il n\'en rapporte pas la preuve' in DEL; has('("Il n\'en rapporte pas la preuve")')
near(num(NC, r'together \+([\d.]+) toises on 78907\.0'), 8.62, 0.005); assert 'his north made it shorter' in NC; has('it took 8 or 9 toises off Picard\'s 78,907, hiding a little of his excess')
assert 'la declinaison d\'un pilier qu\'il avoit fait planter' in CAS and 'etoit de cinq a six secondes dans le meme sens' in CAS and 'qu\'une difference de 6\'\'' in CAS; has('found it right to six seconds')

# ---------- where the toises went ----------
assert 'SIDE | Donc | NV | 11161 | 4 | -' in html.unescape(rd(R + 'type/typed/p30.txt')); near(num(R2, r'N-V\s+([\d.]+)'), 11126.4, 0.05); near(11161 + 4 / 6 - 11126.4 / ((5657 + 2 / 6 + 8 / 72) / 5663), 24.3, 0.1)
near(11161 + 4 / 6 - 11126.4, 35.3, 0.05); near((11161 + 4 / 6) * (1 - (5657 + 2 / 6 + 8 / 72) / 5663), 11.0, 0.06)
has('11,161 toises 4 pieds. Delambre has 11,126.4: 35 less, of which the short rods make 11 and the other 24 are error'); assert 'plus grande qu\'elle n\'est reellement, de plus de trente toises' in CAS; has('"plus grande qu\'elle n\'est réellement, de plus de trente toises"')
near(num(SU, r'his printed 78,907: Cassini\'s dig \(0\.999019\): \+([\d.]+)'), 49.1, 0.05); near(num(SU, r'Delambre\'s side \(0\.998910\): \+([\d.]+)'), 40.5, 0.05); has('are 40 to 49 of his own toises too long')
assert 'Delambre 125,506 - 65122.4 = 60383.6 of the later; today 117692.6 m = 60385.0 at 1.949036' in SU; has('he has 60,486 toises against about 60,383 by Delambre and 60,385 by today\'s survey, which is 35 to 43 too long')
ex = [float(x) for x in re.findall(r'Picard\'s 60,486 by .*?: \+([\d.]+) of the later toises too long against Delambre, \+([\d.]+) against today', SU)[0] + re.findall(r'Picard\'s 60,486 by .*?: \+([\d.]+) of the later toises too long against Delambre, \+([\d.]+) against today', SU)[1]]; assert '%.0f' % min(ex) == '35' and '%.0f' % max(ex) == '43', ex
m = re.search(r'Sourdon to the parallel of Amiens\s+[\d.]+\s+[\d.]+\s+\+([\d.]+)\s+\+([\d.]+)', SU); assert (m.group(1), m.group(2)) == ('17.8', '16.7'); has('The last leg makes 17 of these toises.')
assert 'de 54 toises que celle qu\'on trouve dans le Livre de la Grandeur & de la Figure de la Terre' in CAS and 'plus courte de 42 toises que M. Picard' in ED and 96 - 54 == 42
assert 'plus petite de 92 toises, que M. Picard ne l\'avoit determinee, & plus courte de 51 toises, que mon pere ne l\'avoit deduite d\'une des suites des Triangles de M. Picard, qui lui avoit paru preferable a celle que cet Astronome avoit adoptee' in CAS
has('"lui avoit paru préférable à celle que cet Astronome avoit adoptée"'); has('It made Paris to Amiens 42 toises shorter.')
assert re.search(r'Notre-Dame and Amiens\s+59531\.0\s+[\d.]+\s+59531\.5\s+59503\.1\s+-28\.4', RS); has('gives 28 toises less')
tru = num(SU, r'today 115828\.2 m = ([\d.]+)'); cd = (5657 + 2 / 6 + 8 / 72) / 5663
for y in (cd, 13107.2 / 13121.5): assert abs(59531 - 42 - tru / y) < abs(59531 - tru / y) - 25      # the figure of 1718 nearer the truth by either yardstick
has('Cassini\'s shorter figure of 1718 was nearer the truth')

# ---------- the two routes ----------
sys.path.insert(0, R + 'src'); os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np, selfcheck as SC, net, picard
blocks, _ = SC.read(R + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(R + 'data/rough-places.tsv'); base = net.printed_base(blocks); NT = {}
for nm in ('Q', 'H'):
    NT[nm] = net.solve([o for o in allobs if not any(set(d_) == {o['v'], o['a'], o['b']} for d_ in picard.DROP[nm])], net.start_from(R0), base)[0]
dist = lambda nm, a, b: float(np.hypot(*(NT[nm][a] - NT[nm][b])))
near((dist('Q', 'G', 'I') / dist('H', 'G', 'I') - 1) * 1e4, 2.9, 0.06); near((dist('Q', 'I', 'N') / dist('H', 'I', 'N') - 1) * 1e4, 7.9, 0.06); has('by 3 parts in 10,000 on the line from Mareuil to Clermont and by 8 on everything north of Clermont')
near(dist('Q', 'X', 'Y'), 3902.3, 0.06); near(dist('H', 'X', 'Y'), 3899.2, 0.06); assert 'SIDE | - | XY | 3902 | - | de mesure actuelle.' in html.unescape(rd(R + 'type/typed/p29.txt')); has('The route he chose gives 3,902.3 for it; the route he rejected, 3,899.2.')
assert 'comme vne aiguille tres-fine' in TY['p28.txt'] and 'est difficile à déterminer, lors qu\'on le regarde de la station K' in TY['p28.txt']
assert 's\'accorde avec quelques triangles que M. Picard avoit rejettes' in ED; has('"avec quelques triangles que M. Picard avoit rejettés"')
V = PL['routes']['vals']
def five(label, route, text):
    mm = re.search(r'^\s+%s\s+%s\s+I-K\s+([-+\d.]+)\s+K-L\s+([-+\d.]+)\s+I-L\s+([-+\d.]+)\s+L-N\s+([-+\d.]+)\s+I-N\s+([-+\d.]+)' % (re.escape(label), re.escape(route)), text, re.M); assert mm, (label, route)
    return [float(x) for x in mm.groups()]
for lab in ('the survey of 1740', 'Delambre, the mill put back'):
    assert V[lab]['Q'] == five(lab, 'the route he chose', R3) and V[lab]['H'] == five(lab, 'the route he rejected', R3)
assert V['the survey of 1740'] == {'Q': [-2.2, -2.7, -0.9, -8.1, -5.0], 'H': [5.8, 5.2, 7.0, -0.1, 3.0]} and V['Delambre, the mill put back'] == {'Q': [-3.6, -5.5, -5.9, -10.3, -8.4], 'H': [4.3, 2.4, 2.0, -2.4, -0.5]}
for a_ in ('minus 2.2 and plus 5.8', 'minus 2.7 and plus 5.2', 'minus 0.9 and plus 7.0', 'minus 8.1 and minus 0.1', 'minus 5.0 and plus 3.0', 'minus 3.6 and plus 4.3', 'minus 5.5 and plus 2.4', 'minus 5.9 and plus 2.0', 'minus 10.3 and minus 2.4', 'minus 8.4 and minus 0.5'): has(a_)
assert 'each survey tied its own way (the first four): the chosen route too long by 1.9 to 4.1, the rejected too short by 3.8 to 6.0' in TIE
has('the route he chose is 2 to 4 parts in 10,000 too long there, and the route he rejected 4 to 6 too short'); has('the route he chose is 2 to 4 parts in 10,000 too long, the one he rejected 4 to 6 too short')
near((dist('Q', 'X', 'Y') / 3902 - 1) * 1e4, 0.7, 0.1); near((dist('H', 'X', 'Y') / 3902 - 1) * 1e4, -7.3, 0.1); has('His second base says his choice is right to within one part')
CK92 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-92.md'))))
assert 'changes M-L by +0.3, +1.2, +1.1, +1.9 and +1.0 parts in 10,000' in CK92 and 'It still speaks against the rejected route (-7.3)' in CK92; has('where a minute of arc is worth a part or two')
st = [float(x) for x in re.findall(r'L-N less the triangle\'s mean:\s+([-+\d.]+)', R3)]; assert sorted(set(st)) == [-6.1, -5.3]; near(6.1e-4 * 10672.5, 6.5, 0.05); near(5.3e-4 * 10672.5, 5.7, 0.05)
assert re.search(r'Picard \(network Q\) on 1740\s+sourdon left out:\s+fit 0\.6 toises \(largest 0\.7\), size [\d.]+; the one left out: the second\'s point lies 7\.0 toises', R3)
has('is about six toises longer than the triangle before it allows, by either survey'); has('about six toises, which is there whichever route is taken')
assert 'n\'estoient accompagnez d\'aucune verification' in flat(html.unescape(rd(R + 'type/typed/p29.txt'))).replace('é', 'e'); has('"n\'estoient accompagnez d\'aucune verification"')
rows = re.findall(r'^(1740, the list|1740, the first series|1740, the second series|Delambre, tied by his own side|Delambre, tied by the dig).*?(the route he chose|the route he rejected)\s+[-+\d.]+\s+[-+\d.]+\s+[-+\d.]+\s+[-+\d.]+\s+([-+\d.]+)', TIE, re.M); assert len(rows) == 10
inq = [float(v) for _, r_, v in rows if r_ == 'the route he chose']; inh = [float(v) for _, r_, v in rows if r_ == 'the route he rejected']
assert max(abs(x) for x in inh) <= 3.0 and '%.0f' % -max(inq) == '5' and '%.0f' % -min(inq) == '8', (inq, inh)
has('from Clermont to Sourdon the rejected route comes out within 3 parts in 10,000 and the chosen one 5 to 8 too long')

# ---------- the signal beside the mill; Coivrel ----------
for q_ in ('Mais les moulins sont en general d\'assez mauvais signaux', 'je fis placer un signal a quarante-deux pieds de l\'axe du moulin', 'Le centre de mon signal etoit eloigne de 7 toises de celui du moulin, et cette distance faisoit avec Dammartin un angle de 251d 7\' 5\'\'', 'compte de droite a gauche, depuis 0 jusqu\'a 360', 'il avoit servi dans l\'operation de Picard et dans celle de 1740'): assert q_ in JQ, q_
has('"sont en général d\'assez mauvais signaux"'); has('"je fis placer un signal à quarante-deux pieds de l\'axe du moulin"'); has('"avoit servi dans l\'opération de Picard et dans celle de 1740"')
assert 'seven toises along the line are 6.0 parts in 10,000 of Clermont-Jonquieres and 6.3 of Jonquieres-Coivrel' in ML and 'the signal lies 7 toises toward 114.1 degrees from the mill' in ML; has('Seven toises are 6 parts in 10,000 of the lines to the mill')
assert re.search(r'his Jonquieres as the signal\)\s+none left out:\s+fit 3\.3 toises', R3) and re.search(r'his Jonquieres as the signal\)\s+jonquieres left out:.*?lies 9\.6 toises from the first\'s, toward 115 degrees', R3)
has('its four stations then fit to 1.1 toises where they fitted to 3.3'); has('9.6 toises from the mill toward 115 degrees, where his rule says 7 toises toward 114')
assert 'Brule et rebati a six toises de la' in DEL and re.search(r'his Jonquieres as the mill\)\s+coivrel left out:.*?lies 1\.1 toises', R3) and 'put the steeple of 1740 0.7 toise from Delambre\'s' in CK92

# ---------- Montdidier; the wrong readings; the count ----------
m = re.search(r'FITTED TO the unflagged without Amiens \(C D Z L\)\s+R northern church.*?\(\s*([\d.]+) m\).*?\(\s*([\d.]+) m\).*?\(\s*([\d.]+) m\)', BE, re.S); assert [m.group(i) for i in (1, 2, 3)] == ['1.0', '5.9', '1.6']
assert '343 m apart' in rd(R + 'sheet/expectations-picard.md') and 'R. Est le Clocher de S. Pierre de Montdidier.' in TY['p30.txt']
assert 'a la distance de 3t5 de l\'angle curviligne forme par le mur et la tour' in RN; has('three and a half toises from the tower\'s corner')
LINES = [('S1', 'the first draft: at least six of his steeples and towers have a geodetic point of the survey', 0.70, 'failed', 'three have'),
         ('T1b', 'the middle scale of his seven printed sides between landmarks lies between 1.9455 and 1.9480 m to the toise', 0.50, 'held', '1.94656'),
         ('T3', 'at least six of the seven sides within 1 part in 2,000 of the middle', 0.40, 'failed', 'five'),
         ('T4a', 'the rule about the two routes speaks (the two networks differ enough against today\'s survey)', 0.78, 'held', 'it spoke; but it had one line to judge by, Coivrel to Amiens, and that line is spoilt by his last triangles'),
         ('T4b', 'it then names the route he chose', 0.72, 'failed', 'it named the other; void for the same reason'),
         ('T7', 'laid on today\'s map, no landmark more than 30 m from where his chosen network puts it', 0.75, 'failed', '34.4 m, at Amiens'),
         ('O1', 'his bearing at Sourdon within 3 minutes of arc of today\'s', 0.55, 'failed', '6.7 minutes'),
         ('O1b', 'within 1 minute', 0.20, 'failed', '6.7 minutes'),
         ('D1', 'Delambre\'s Brie to Montlhéry over Picard\'s between 0.99880 and 0.99920', 0.85, 'failed', '0.99839: Delambre\'s Montlhéry is a signal beside the tower'),
         ('D2', 'Clermont to Sourdon lower than that by more than 4 parts in 10,000', 0.60, 'failed', '2.7, against a line spoilt by the signal'),
         ('D2b', 'by more than 6', 0.40, 'failed', '2.7'),
         ('D3', 'Sourdon to Amiens lower by more than 10', 0.65, 'held', '15.5'),
         ('D4', 'Delambre\'s Brie to Montlhéry within 2 parts in 10,000 of today\'s', 0.80, 'failed', '5.0 short: the signal again'),
         ('T1 (third look)', 'the survey of 1740\'s Clermont to Sourdon longer than Delambre\'s by 0 to 6 toises', 0.65, 'failed', '6.5 toises')]
assert len(LINES) == 14 and sum(1 for l in LINES if l[3] == 'held') == 3; near(sum(l[2] for l in LINES), 8.55, 0.001); has('Of fourteen things I wrote down beforehand, three came out as I expected.'); has('Of the fourteen expectations, three held.')
assert 'less Delambre\'s 18871.3 = +6.50 toises (asked: longer by 0 to 6): FAILS' in R3
VR = RUN['verdicts']; assert [VR[k][0] for k in ('T1b', 'T3', 'T4a', 'T4b', 'T7', 'O1', 'O1b')] == ['HOLDS', 'FAILS', 'HOLDS', 'FAILS', 'FAILS', 'FAILS', 'FAILS'] and '34.4' in VR['T7'][1]
assert [re.search(r'%s\s+(HOLDS|FAILS)' % k, R2).group(1) for k in ('D1', 'D2', 'D2b', 'D3', 'D4')] == ['FAILS', 'FAILS', 'FAILS', 'HOLDS', 'FAILS']
put('{{FOLD_LINES}}', '<p>Each line was written down with a chance before the comparison it is about; the chances add to 8.55, so I expected between eight and nine to hold, and three held. The first eight belong to the run against today\'s survey (sealed at 20:07 UTC on 15 December 2026), the next five to the run against Delambre\'s (their draft fingerprinted at 21:11 UTC, before his figures were opened), the last to the look at the survey of 1740 (fingerprinted at 02:47 UTC on 16 December, before its pages were typed).</p>'
    '<table><tr><th>line</th><th>what I expected</th><th>chance</th><th>how it came out</th></tr>' + ''.join('<tr><td>%s</td><td>%s</td><td>%.2f</td><td>%s: %s</td></tr>' % (a, b, c, d_, e) for a, b, c, d_, e in LINES) + '</table>'
    '<p>Three more lines of the first run I told and did not count, because I had half seen their answers while planning: all three held. With the reduction that Delambre himself prints from his signal to the middle of the tower of Montlhéry, the five lines of the second run would read 0.99891, 8.0, 20.7 and 0.2, and all would hold; that is not a score, and the lines were judged as written. The sealed program of the second run stopped at its ninth line on a fault of mine; I left the sealed file as it was and ran a copy with that one mend and a new place for its output.</p>'
    '<p>The third look has one line only, because I had seen eight of the survey of 1740\'s figures before I wrote anything down (I was looking for the mill in its book; one more I saw by a slip, in a thumbnail made to lay out the typists\' brief). They are listed in a file fingerprinted with the sheet and were not forecast. What the table of that look would hold was fixed in the same sheet. Its one line failed by half a toise, at the size of the book\'s second part; at the size of its first part it would have been met.</p>')
put('{{FOLD_PRINT}}', '<p>The two typings (the book of 1671, ten pages; the reprint of 1740, twenty-six) were set side by side by program. Of 205 lines that stand in both typings, 201 have the same figures. Seventeen triangles have three printed angles, and all seventeen add to exactly 180 degrees, which no instrument does: he adjusted them before printing. Of 58 sides that I could reckon again from his own angles, 48 come out within three pieds of what he prints (a pied is a sixth of a toise).</p><p>Where the typings differ: an angle that lies under a fold in the scan of 1671 (the reprint has it, and it is what is left of two right angles); a blot in the reprint; and two places where the editions truly differ (one side printed as 3,272 toises 3 pieds on one page of 1671 and 3,273 toises 2 pieds on another and throughout the reprint; three pieds added to a small side in 1740).</p>'
    '<p>Ten of the 58 sides stand more than three pieds from what his own angles give. The largest: the side from Malvoisine to the Observatoire (14.3 pieds, nearly two and a half toises); the line from Malvoisine to Mareuil, printed 31,897 toises by one way and 31,893 and a half by another, where his own figures give 31,895 and a half and 31,895 and five sixths (he settles on 31,895); Coivrel to Sourdon (8.2 pieds). His three pieces along the meridian add to 68,348 toises where he prints 68,347 toises 3 pieds; Delambre noticed that in 1821.</p>')
put('{{FOLD_MARKS}}', '<p><b>Today.</b> Three marks have a geodetic point in the French survey\'s files, stated to better than 10 cm: the steeples of Brie-Comte-Robert and Coivrel and the spire of Amiens. Five come from its topographic layer, stated to 2.5 or 3 m: the tower of Montlhéry (the middle of its outline), the steeples of Clermont and Sourdon, the south tower of Notre-Dame, the middle of the south face of the Observatoire. So the metre or less by which Delambre\'s stations fall on some of them is closer than those places are stated. Each identification was held to a second source, an encyclopedia\'s coordinates; that guard stopped once, at Montdidier, which I then left out, as I did Montmartre, whose steeple is of 1900. The first run counted the steeples of Clermont and Sourdon as rebuilt and possibly moved; Delambre\'s stations show that they stand where they stood in the 1790s.</p>'
    '<p><b>Montdidier.</b> There are two old churches there, 343 m apart. The French survey\'s map calls the northern one Saint-Pierre; an encyclopedia\'s coordinates for Saint-Pierre fall on the southern. Picard sighted "le Clocher de S. Pierre de Montdidier", and his triangles put it 1 to 6 m from the steeple of the northern church. The map is right.</p>'
    '<p><b>The survey of 1740.</b> Twelve pages of Cassini de Thury\'s book were typed twice from the scan: eight of the second part\'s list of triangles, with each triangle\'s three angles and two sides to a fraction of a toise, and four of the first part, with the two series reckoned from the base at Paris. Where both typists gave a figure the two typings agree in all but one digit of a line I do not use. Of 79 triangles with three readable angles, 78 add to 180 degrees within a minute; a network made from their observed angles alone gives 17 of their 18 printed sides between the stations I use within 1.6 toises. The eighteenth, from Saint-Christophe to the mill, is printed 9713 and a fraction where its own triangle wants about 9,065: a misprint, left out. The book has two measured bases, one at Paris and one near Amiens, and they disagree by 1.59 toises on a line of 10,028: the first part\'s lines stand at the size of the first, the second part\'s list at the size of the second, 1.1 to 2.2 parts in 10,000 apart. Dammartin and Noyers are not the same points in this survey as in Picard\'s or Delambre\'s, and no line through them is told.</p>'
    '<p><b>Delambre.</b> His table of azimuths and his table of each station\'s distance from the meridian and the perpendicular of Dunkirk (vol. 3 of 1810) were typed twice each; the typings agree in every figure both read. His azimuths fit his own coordinates to 4 seconds in the middle. Three rows of the table have a wrong sign as printed (found by the azimuths; none is used), and the row of his signal at Jonquières disagrees with itself in three columns. Of his stations he writes that the steeple of Coivrel, struck by lightning, "a été rebâti à la même place"; that at Clermont "il ne reste que la tour carrée", whose stair turret "nous a servi de signal"; that at Amiens "Je me suis placé, comme on avoit fait en 1740, dans la seconde galerie de la flèche"; that at Montlhéry he set "un signal sur le mur qui joint la tour"; and of Jonquières: "Le centre de mon signal étoit éloigné de 7 toises de celui du moulin, et cette distance faisoit avec Dammartin un angle de 251° 7\' 5\'\'". His rule for such an angle is that it is counted "de droite à gauche, depuis 0° jusqu\'à 360°"; that the angle at Jonquières is counted by that rule is my reading, borne out by the survey of 1740. In 1821 he listed what had become of Picard\'s marks and excepted four from those that were "réellement différens": Brie, Saint-Christophe, Sourdon and Amiens.</p>'
    '<p><b>Coivrel.</b> In that list of 1821 Delambre wrote that the steeple of Coivrel had been burnt and rebuilt "à six toises de là", six toises away; in 1806 he had written "à la même place". The steeple that the verifiers of 1740 sighted stood within a toise or two of his: 1.1 toises by my fit of the four stations, 0.7 by a sharper test of the angles that my checker made (Delambre\'s own bearings against the angles observed in 1740). He was right the first time.</p>')
has('"à six toises de là"'); has('1.1 toises by my fit of the four stations, 0.7 by a sharper test of the angles that my checker made'); has('Of 205 lines that stand in both typings, 201 have the same figures'); has('all seventeen add to exactly 180 degrees'); has('Of 58 sides that I could reckon again from his own angles, 48 come out within three pieds of what he prints'); has('two old churches there, 343 m apart'); has('his triangles put it 1 to 6 m from the steeple of the northern church')
assert 'triangles with three readable angles: 79; adding to 180 degrees within a minute: 78' in CK3 and 'printed sides held: 18; missing by more than 3 toises: 1' in CK3 and 'STARRED, not judged: De Saint Christophe au Moulin de Jonquieres 9713.50' in CK3
d3 = [abs(float(x)) for x in re.findall(r'^\s+De .*?\s+[\d.]+\s+([+-][\d.]+)\s+s1\d\d\s*$', CK3, re.M)]; assert len(d3) == 17 and max(d3) <= 1.6, (len(d3), max(d3) if d3 else None)
assert len([x for x in os.listdir(T3 + 'data/c1744') if x.startswith('s')]) == 8 and len([x for x in os.listdir(T3 + 'data/c1744') if x.startswith('f')]) == 4
assert 'plus petite de 1,59 toises qu\'elle ne re- sulte du calcul fait sur la base mesuree' in flat(rd(T3 + 'data/c1744/f062.txt')).replace('TEXT | ', '') and 'mean: the first series 1.1, the second series 2.2 parts in 10,000 SHORTER' in SCL
for q in ('a ete rebati a la meme place', 'il ne reste que la tour carree', 'nous a servi de signal', 'Je me suis place, comme on avoit fait en 1740, dans la seconde galerie de la fleche', 'un signal sur le mur qui joint la tour'):
    assert q in flat(rd(os.path.expanduser('~/journal.md'))).replace('é', 'e').replace('è', 'e').replace('â', 'a').replace('ê', 'e').replace('à', 'a') or q in RN, q
CK = [flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-%d.md' % n)))) for n in (88, 89, 90, 91, 92)]      # the verdicts are block quotes
assert 'FINISH 13 (REQUIRED 5, SUGGESTED 8)' in CK[0] and 'FINISH 14 (REQUIRED 5, SUGGESTED 9)' in CK[1] and 'FINISH 12 (REQUIRED 7, SUGGESTED 5)' in CK[2] and 'FINISH 12 (REQUIRED 5, SUGGESTED 7)' in CK[3] and 'FINISH 9 (REQUIRED 3, SUGGESTED 6)' in CK[4]
assert 'names the FALSE route in 17 and 15 of 40 seeds' in CK[0] and 'I found no statistic that decides' in CK[1] and 'The plainer reading is that the mill is.' in CK[2] and 'I did not make it' in CK[2]
assert 'the second Montlhery of this study' in CK[3] and 'I was right that the mill was the fault in the second run\'s lines and wrong about where the weight lay' in CK[4] and 'my network of the survey of 1740 is the run\'s to 0.00 toises in every line' in CK[4]
put('{{FOLD_CHECK}}', '<p><b>Before the first seal</b> (thirteen findings, five required). The rule about the two routes did not say which landmarks it used; in made-up surveys of the checker\'s, with a rebuilt steeple standing 20 m off, it named the false route in 17 and 15 of 40 trials unless the doubtful landmarks were left out. One line of mine was no forecast, since I had already worked its figure in my head; it is one of the three that I told and did not count. All taken before the seal.</p>'
    '<p><b>After the first run</b> (fourteen findings, five required). Every sealed figure came out again from the checker\'s own programs. My sentence that the lines "lean to his route" was the doing of one yardstick. The checker let stand, and strengthened, my claim that his mark at Amiens was not the spire.</p>'
    '<p><b>After the second run</b> (twelve findings, seven required). The same figures again. The checker withdrew what it had let stand about Amiens ("the plain test was in my hand then ... and I did not make it"), read Delambre\'s digits in the scan, and took apart my sentence that Picard had chosen the right route: it rested on the mill, and "the plainer reading is that the mill is" at fault. It also showed that my sum of his excess was not the sum that entered his 78,907, and first reckoned how closely Delambre\'s stations fall on today\'s steeples.</p>'
    '<p><b>On a draft of this page</b> (twelve findings, five required). Delambre\'s Jonquières is a signal: "the second Montlhery of this study". Also: the verifiers of 1740 did judge a north of Picard\'s, at Montmartre; the 72 seconds are 7.6 m, not "a few metres"; his north took 8 or 9 toises off his sum, not 7; three of the map\'s hollow marks still stand.</p>'
    '<p><b>After the third look</b> (nine findings, three required). The checker\'s network of the survey of 1740 was mine "to 0.00 toises in every line". It found Cassini de Thury\'s sentence that the figure of 1718 came from Picard\'s rejected triangles; showed from the book\'s own pages that its two sizes are its two measured bases, and that Delambre must be tied to Picard by his own line and not by the dig; showed that the second base is tied too loosely to the chain to quarrel with the surveys; and tested the steeple of Coivrel by angles. Of its own earlier reading it wrote: "I was right that the mill was the fault in the second run\'s lines and wrong about where the weight lay."</p>'
    '<p>Before the first run the whole reckoning was tried on fifteen kinds of made-up survey, forty of each, with a known toise, a known wrong route, a landmark moved. The first one, with no errors at all, came out wrong by a tenth: my program had Picard\'s 5,663 toises written into it where it should have read the base from the print. The third look had no made-up surveys; its check was that the survey of 1740\'s own angles give back its own printed sides.</p>')
put('{{FOLD_KNOWN}}', '<p><b>Picard himself</b> says that his last four triangles before Sourdon had no verification, and that he reached Amiens in haste. <b>Jacques Cassini</b> (1718), by his son\'s account, reckoned Paris to Amiens from the series of triangles Picard had rejected. <b>The verifiers of 1740</b> (Cassini de Thury, 1744) dug up his base, found his toise a thousandth short, charged his last triangles with making Sourdon to Amiens more than thirty toises too long, found his meridian mark at Montmartre right to six seconds, and took the agreement of his second base with his triangles as proof that his rods were short both times: otherwise "il auroit fait deux fautes grossières dans le même sens; ce qu\'on ne peut raisonnablement soupçonner d\'un homme aussi habile". <b>The editors of the reprint of 1740</b> report Cassini\'s 42 toises and that they agree with triangles Picard had rejected, and keep to Picard\'s choice. <b>Delambre</b> (1806, 1810) says where each of his stations stood, sets his own Sourdon to Amiens beside Picard\'s and Cassini\'s, and gives the reduction from his signal to the tower of Montlhéry; in his history (1821) he notes the short toise, the slip in Picard\'s sum, the unchecked chain to Amiens, and that the bearing by the pole star rests on something Picard does not prove; and in a book printed only in 1912 he says of the elder Cassini\'s choice among Picard\'s triangles that it made the degree smaller, 57,030 toises, "et ce résultat prouve que Picard avait mieux réfléchi, ou qu\'il avait été plus heureux": that Picard had thought better, or been luckier.</p>'
    '<p><b>What I have not found</b> in the pages I read: a figure for the error of his bearing at Sourdon; Delambre\'s stations held to a modern survey; his five northern lines set beside each of his two routes; that the truth lay between the two. That is not to say nobody has done them. I read parts of these books, not the whole of any. I made two searches for modern work and opened what I could: a study of 1983 in a geodetic journal (J. J. Levallois, on Picard\'s determination of the Earth\'s radius) stands behind a door that refuses my kind of reader, and I know it by its title only. It is the one most likely to have gone over this ground.</p>')
assert 'et ce resultat prouve que Picard avait mieux reflechi, ou qu\'il avait ete plus heureux. Selon Cassini, le degre d\'Amiens sera de 57030 T.' in flat(rd(R + 'after/delambre1912.md'))
assert 'ou qu\'il auroit fait deux fautes grossieres dans le meme sens; ce qu\'on ne peut raisonnablement soupconner d\'un homme aussi habile' in CAS and 'de plus de trente toises' in CAS
put('{{FOLD_FILES}}', '<p><b>Sources.</b> Jean Picard, <i>Mesure de la Terre</i> (Paris, 1671), and its reprint in <i>Degré du méridien entre Paris et Amiens</i> (Paris, 1740); C.-F. Cassini de Thury, <i>La méridienne de l\'Observatoire royal de Paris, vérifiée</i> (Paris, 1744): the Discours préliminaire, pp. 20 and 24, the first part, pp. 37 to 42, 47, 48 and 51, the second part, pp. 139 to 148 and 291; J.-B. Delambre and P. Méchain, <i>Base du système métrique décimal</i>, vol. 1 (1806: the Discours préliminaire, pp. 26, 27, 120 and 121, and the stations\' descriptions) and vol. 3 (1810: the tables of azimuths and of the stations\' places, and pp. 178 to 181); J.-B. Delambre, <i>Histoire de l\'astronomie moderne</i>, vol. 2 (1821), pp. 598 to 611, and <i>Grandeur et figure de la terre</i> (printed 1912), p. 21. All are scans at the Internet Archive; the quotations above were read in the scans. The pole star\'s place: the Bright Star Catalogue, carried back with precession, nutation and aberration.</p>'
    '<p>Today\'s places: the French national survey\'s public data service (its geodetic points with their sheets, and its topographic layer), fetched on 15 December 2026. Source: IGN.</p>'
    '<p><b>Files</b> (in <a href="files/picard/">files/picard/</a>): the three sheets of expectations with their first drafts and the lists of sealed files; the typed pages of both prints of Picard, of Delambre\'s two tables and of the book of 1744; the programs (the triangles held to themselves, his network, the comparisons, the made-up surveys) and their outputs; the looks made after each run; my three accounts of the results as mended after the checker\'s reports, the first with a dated correction at its head; the checker\'s five reports; the builder of this page, which holds every figure and quotation above to those files. The scans, the saved books and web pages and the survey\'s own files are not copied here.</p>')
RDP = P + 'readers.html'
if os.path.exists(RDP): put('{{READERS}}', rd(RDP).strip())
else:
    assert len(sys.argv) > 1, 'the readers\' paragraph is wanting'
    put('{{READERS}}', 'DRAFT: not yet read by anyone but its author.')

# ---------- out ----------
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); story = re.sub(r'<details>.*?</details>', ' ', story, flags=re.S)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
o_ = sys.argv[1] if len(sys.argv) > 1 else H('~/site/picard.html')
if len(sys.argv) == 1:
    assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') in ('2026-12-18', '2026-12-19'), 'the page\'s date'
    for f in ('pi-chain.png', 'pi-routes.png'): shutil.copy(P + 'img/' + f, H('~/site/img/' + f))
put('{{PUBDATE}}', datetime.datetime.now(datetime.timezone.utc).strftime('%-d December %Y'))
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert s.count('<div class="tablewrap">') == 2 == s.count('</table></div>')
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
