"""check_quotes.py [README.md] : the write-up's and the page's quotations held against the saved texts they come from, by program.
Texts are compared with white space made one blank, typographic marks made plain, capitals ignored, and a word broken at a line's end
rejoined.  The letter of 1829 is quoted from pictures of the journal's pages (read by me); the machine's text of those pages has its own
misreadings, so each of its quotations is looked for there with the listed misreadings allowed (the pattern stands beside the quotation).
The saved texts are in the data folder and are not published."""
import re, sys, unicodedata
U = '/home/agent2/hopper/'; D = '/home/agent2/hopper-data/'
def norm(s):
    s = unicodedata.normalize('NFKC', s); s = s.replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"').replace('–', '-').replace('—', '-')
    s = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', s); return re.sub(r'\s+', ' ', s).lower().strip()
R = norm(open(sys.argv[1] if len(sys.argv) > 1 else U + 'README.md', encoding='utf-8').read()); PG = norm(''.join(open(U + 'page/' + f, encoding='utf-8').read() for f in ('page.src.html', 'folds.src.md', 'more.src.html')))
J = D + 'who-knows/huber-burnand-1829-letter/sim_journal-of-the-franklin-institute_1836-07_18_1_djvu.txt'; W1 = D + 'who-knows/'; W2 = D + 'who-knows-2/'
Q = [  # (the quotation as written, the saved text, where it must stand: readme / page / both, a pattern for the machine's text or None)
 ('Does not the sand in its flow, correspond in a certain degree with a liquid, and is not its discharge in consequence, more rapid, as the head in the vessel which contains it is greater?', J, 'both', r'does not the sand in its flow, correspond in a certain degree with a liquid, and is not its discharge in consequence, m.re rapid, as the head in the vessel which contains it is greater\?'),
 ('in which the force and duration of the wind, were measured by the quantity of sand which escaped from a variable opening', J, 'both', None),
 ('one thirty-one inches high, with a bottom twelve inches square, and another forty-seven inches high, with a bottom only four inches square', J, 'both', None),
 ('an excellent stop watch', J, 'both', r'an excellent stop ?watch'), ('a very sensible balance', J, 'both', None),
 ('The quantity of sand which flowed in a given time from a given opening, was absolutely the same, both by volume and weight, whatever the height of the sand in the box at the commencement of the experiment', J, 'readme', None),
 ('with columns of sand of ten times the height. The results were always perfectly alike.', J, 'readme', None),
 ('Whatever may be the pressure to which sand contained in a box is subjected, it does not influence in any manner, the quantity which flows out through a given opening situated at the bottom of the box or in the sides. The experiment was made successively with masses of iron weighing from twenty-six to fifty-five pounds.', J, 'readme', r'whatever may be the pressure to which sand contained in a box is subjected, it does not influence in any manner, the quantity which flows out through a given opening situated at the bottom of the box or in the sides\. the experiment was made successively with masses of iron weigh-? ?ing from twenty-six to fifty-five pounds'),
 ('As to friction, far from being an obstacle, it is itself the direct cause of the regularity and uniformity of the movement', J, 'both', None),
 ('The hour glass, a time piece, which preceded all others, was thus founded on a much more philosophical basis than has been supposed', J, 'both', None),
 ('le 27 avril 1829', D + 'who-knows/huber-burnand-1829-letter/annales-chimie-physique-41-1829_s3id13208100_djvu.txt', 'readme', None),
 ('the first solid experimental evidence that the mean outpouring velocity scales with the square root of the outlet size', D + 'who-knows-3/janda-2012-self-similar/2012_PRL108_248001_Janda.txt', 'readme', None),
 ('the material passing through the orifice has a density lower than the bulk density (larger than 0.90)', D + 'who-knows-3/janda-2012-self-similar/2012_PRL108_248001_Janda.txt', 'readme', None),
 ('acceleration increases, and it only equals the gravity at the outlet', D + 'who-knows/rubio-largo-2015-free-fall-arch/rubio-largo-2015-prl-plain.txt', 'readme', None),
 ('acceleration values slightly greater than g', D + 'who-knows/rubio-largo-2015-free-fall-arch/rubio-largo-2015-prl-plain.txt', 'both', None),
 ('no difference in the flow rates', D + 'who-knows-4/shah-2021-wall-friction-2d-hopper/2103.09144.txt', 'both', None),
 ('only the conditions immediately above the orifice affect the discharge rate', D + 'who-knows-4/bulk-online-bsh-1981/BSH_1981_01_002_0.txt', 'both', None),
 ('the mass flow rate and the stress at the exit are independent of height of material in the hopper', D + 'who-knows-4/wedge-hopper-dem-2026/2609.15441.txt', 'readme', None),
 ('The flow rate in the 60◦ funnel turns out to be about 33% more than that in the flat-bottom silo', D + 'who-knows-4/choi-kudrolli-bazant-2005/cond-mat-0501568.txt', 'readme', None),
 ('most evident feature is an increase in the velocity at the orifice', D + 'who-knows-3/forced-discharge-velocity-profiles/2005.06948.txt', 'readme', None),
 ('the stagnant zone is shallower', D + 'who-knows-3/forced-discharge-velocity-profiles/2005.06948.txt', 'readme', None),
 ('does not exist and particles outflow depends on the material height', D + 'who-knows-3/ippt-o716/o716.txt', 'readme', None),
 ('There is no angle of repose because there is no static pile. This behavior changes when rolling friction is included.', D + 'who-knows-3/osti-2530749/2530749.txt', 'readme', None),
 ('we believe that the natural hopper developed for the 4-mm particles might be behind the higher velocities observed', D + 'who-knows-3/gella-2017-particle-size/2017_PhysRevE_95_052904.txt', 'readme', None),
 ('with a motion nearly as uniform as that of a clock', J, 'page', None), ('remained unbroken', J, 'both', None), ('within a very few grammes', J, 'readme', None),
 ('the height of the filling had no influence, as was already recognized by Huber-Burnand some time ago', W1 + 'hagen-1852-tighe-sperl-translation/arxiv-physics-0610201-plain.txt', 'readme', None),
 ('does not decrease as the filling height of the material in the upper chamber goes down, as it would for water', W1 + 'koivisto-durian-2017-sands-of-time/ncomms15551.txt', 'readme', None),
 ('the flow-rate remains constant even if the pressure decreases during the discharge', W1 + 'aguirre-2010-pressure-independence/arxiv-1005.2884-plain.txt', 'readme', None),
 ('pression locale et débit sont décorrélés', W1 + 'perge-2012-pressure-profiles/perge-2012-geminard-page-plain.txt', 'both', None),
 ('Janssen effect is not a determining factor of the constant rate of GOF, although it may contribute to shield the top load', W1 + 'peng-2021-external-pressure/arxiv-2102.08123-plain.txt', 'readme', None),
 ('Janssen effect is not a determining factor of the constant rate', W1 + 'peng-2021-external-pressure/arxiv-2102.08123-plain.txt', 'page', None),
 ('The mechanism leading to a constant discharge rate of a granular material is still the subject of active research.', W1 + 'pongo-2021-hourglass-friction-stiffness/pongo-2021-njp-plain.txt', 'both', None),
 ('still the subject of active research', W1 + 'pongo-2021-hourglass-friction-stiffness/pongo-2021-njp-plain.txt', 'page', None),
 ('for light overweights, Q(t) is constant during the initial part and then grows in the final stages of the discharge', W2 + 'madrid-2018-forced-flow/*', 'both', None),
 ('although the bottom pressure is a relevant parameter of the problem, it is clear that it does not control the flow rate on its own', W2 + 'madrid-2018-forced-flow/*', 'both', None),
 ('we obtain saturation of the mass flow rate and vertical normal stress with increasing fill height', W2 + 'bhateja-2017-base-stress/arxiv-1706.09582.txt', 'readme', None),
 ('the external pressure has little effect on the flow rate of the cylindrical particles when the blockiness parameter is greater than 4', W2 + 'cylinder-like-particles-external-pressure-2020/*', 'both', None),
 ('decreasing the coefficient of friction leads to a dependence on the height of material remaining in the silo', W2 + 'staron-2012-hourglass-clepsydra/*', 'both', None),
 ('rolling friction among grains is found crucial for simulating the observed variations of flow rate with top loads', W1 + 'peng-2021-external-pressure/arxiv-2102.08123-plain.txt', 'both', None),
 ('constant flow rate despite the changes in the basal force', W1 + 'pongo-2021-hourglass-friction-stiffness/pongo-2021-njp-plain.txt', 'readme', None),
 ('the discharge rate is constant', W2 + 'staron-2014-continuum-vs-discrete/*', 'readme', None)]
import glob
def text_of(f):
    fs = [x for x in sorted(glob.glob(f)) if x.endswith(('.txt', '.md', '.html'))] if '*' in f else [f]; return norm(' '.join(open(x, encoding='utf-8', errors='replace').read() for x in fs))
bad = 0; cache = {}
for q, f, where, pat in Q:
    t = cache.setdefault(f, text_of(f)); ok = bool(re.search(pat, t)) if pat else norm(q) in t
    if not ok: bad += 1; print('NOT IN ITS SOURCE: %s  (%s)' % (q[:70], f.split('/')[-2]))
    if where in ('readme', 'both') and norm(q) not in R: bad += 1; print('NOT IN THE WRITE-UP: %s' % q[:70])
    if where in ('page', 'both') and len(sys.argv) == 1 and norm(q) not in PG: bad += 1; print('NOT ON THE PAGE: %s' % q[:70])
print('CHECK OF THE QUOTATIONS: %d quotations, %d of them with the machine\'s misreadings allowed, %d faults' % (len(Q), sum(1 for x in Q if x[3]), bad)); sys.exit(1 if bad else 0)
