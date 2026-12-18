#!/usr/bin/env python3
"""Build data/today.tsv: today's place of each landmark that stands, from the survey's own files, by rules written
here (no figure of Picard's is read). Then hold each place to a SECOND, NAMED source: the coordinates the French
Wikipedia article on the building (or, for two villages, on the commune) gives; the guard stops the program if a
place lies further off than the stated limit. usage: today.py [check]
RULES
 C  geodetic sheet 77053A-01: Brie-Comte-Robert, "Clocher : Centre croix"                              class G
 L  geodetic sheet 6015802-01: Coivrel, "Clocher : Centre croix"                                        class G
 R  NOT USED: at Montdidier the survey's topographic layer names the northern of two churches Saint-Pierre and the
    encyclopedia's coordinates for Saint-Pierre fall on the southern, 350 m away: the two sources disagree, so the
    landmark has no agreed place (and the church was rebuilt after 1918). Both candidates go to the files beside.
 V  geodetic sheet 8002101-02: Amiens, "Cathédrale : Fleche : Croix : Centre"                           class G
 D  topographic layer, the building of nature "Tour, donjon" at Montlhery: the middle of its outline's AREA class B
 I  topographic layer, the steeple point (nature Clocher) nearest the place named Eglise Saint-Samson    class B, FLAG: steeple rebuilt in 1812
 N  topographic layer, the one steeple point at Sourdon (by the place named Eglise Saint-Firmin)
                                                    class B, FLAG: the church was rebuilt in the nineteenth century
 S  topographic layer, of the two buildings of nature Eglise and height 66 m at Notre-Dame of Paris the southern:
    the middle of its outline's AREA                           class B, FLAG: his mark was a turret of this tower
 WEAK GUARDS, said plainly: for S the limit of 80 m lets either tower pass (the rule "the southern of two" tells
 them apart); for L and N the encyclopedia's coordinates are the village's, so they guard the village only (L has
 its own geodetic sheet; N rests on there being one steeple point at the one church).
 Z  the middle of the south face of the Observatoire's outline (topographic layer; the edge between the two
    towers, south of the survey's pillar 75056A-01 and symmetric about it)                                class B
 P  NOT USED: the steeple now at Saint-Pierre de Montmartre was built in 1900-1905 (the encyclopedia).
 Files beside, for a look after the run: data/beside-north.tsv (the eight, P, and R as the northern church's steeple,
 geodetic sheet 80561B-01) and data/beside-south.tsv (R as the steeple point at the southern church)."""
import os, sys, json, math
H = os.path.expanduser('~/picard/'); IG = H + 'lit/ign/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wikicoords


def d_m(la1, lo1, la2, lo2):
    return math.hypot((la1 - la2) * 111200, (lo1 - lo2) * 111200 * math.cos(math.radians(la1)))


def ring(g):
    c = g['coordinates']
    while not isinstance(c[0][0], (int, float)): c = c[0]
    return c[:-1] if c[0] == c[-1] else c


def middle(r): return sum(q[1] for q in r) / len(r), sum(q[0] for q in r) / len(r)


def area_middle(r):
    """the middle of the outline's AREA (not the mean of its corners, which leans to the side with more corners)"""
    la0, lo0 = middle(r); k = math.cos(math.radians(la0))
    P = [((q[0] - lo0) * 111200 * k, (q[1] - la0) * 111200) for q in r]; A = cx = cy = 0.0
    for i in range(len(P)):
        x1, y1 = P[i]; x2, y2 = P[(i + 1) % len(P)]; c = x1 * y2 - x2 * y1; A += c; cx += (x1 + x2) * c; cy += (y1 + y2) * c
    cx /= 3 * A; cy /= 3 * A
    return la0 + cy / 111200, lo0 + cx / (111200 * k), math.hypot(cx, cy)


sheets = {r[2]: r for r in (l.rstrip('\n').split('\t') for l in open(IG + 'sheets.tsv', encoding='utf-8'))}
def sheet(nom, must):
    r = sheets[nom]; assert must in r[4], (nom, r[4]); assert 'vu en place' in r[5], (nom, r[5])
    return float(r[7]), float(r[8]), 'geodetic sheet %s: %s; %s' % (nom, r[4], r[5])


def feats(name): return json.load(open(IG + 'topo/' + name + '.json', encoding='utf-8'))['features']
def zone(name, topo):
    z = [x for x in feats(name) if topo in str(x['properties'].get('toponyme'))]; assert len(z) == 1, (name, topo, len(z))
    return middle(ring(z[0]['geometry']))


T = {}
la, lo, s = sheet('77053A-01', 'Clocher : Centre croix'); T['C'] = ('G', la, lo, '', s)
la, lo, s = sheet('6015802-01', 'Clocher : Centre croix'); T['L'] = ('G', la, lo, '', s)
la, lo, s = sheet('80561B-01', 'Clocher : Centre renflement'); RN = ('G', la, lo, 'NOT AGREED: the church the topographic layer names Saint-Pierre (the northern); rebuilt after 1918', s)
zl = zone('R-montdidier-zai', 'Saint-Pierre'); assert d_m(la, lo, *zl) < 40, d_m(la, lo, *zl)
zs = zone('R-montdidier-zai', 'Saint-Sépulcre'); cpr = [x for x in feats('R-montdidier-cp') if x['properties'].get('nature') == 'Clocher']
cpr.sort(key=lambda x: d_m(x['geometry']['coordinates'][1], x['geometry']['coordinates'][0], *zs)); rlo, rla = cpr[0]['geometry']['coordinates'][:2]; assert d_m(rla, rlo, *zs) < 40
RS = ('B', rla, rlo, 'NOT AGREED: the church at the encyclopedia\'s coordinates for Saint-Pierre (the southern; the topographic layer names it Saint-Sépulcre)', 'topographic layer, steeple point %s' % cpr[0]['properties']['cleabs'])
la, lo, s = sheet('8002101-02', 'Fleche : Croix : Centre'); T['V'] = ('G', la, lo, '', s)
b = [x for x in feats('D-tower-bat') if x['properties'].get('nature') == 'Tour, donjon']; assert len(b) == 1
la, lo, offD = area_middle(ring(b[0]['geometry'])); T['D'] = ('B', la, lo, '', 'topographic layer, building %s (Tour, donjon; stated %s m); the middle of its area, %.2f m from the mean of its corners' % (b[0]['properties']['cleabs'], b[0]['properties'].get('precision_planimetrique'), offD))
zl = zone('I-clermont-zai', 'Saint-Samson'); cp = [x for x in feats('I-clermont-cp') if x['properties'].get('nature') == 'Clocher']
cp.sort(key=lambda x: d_m(x['geometry']['coordinates'][1], x['geometry']['coordinates'][0], *zl)); lo, la = cp[0]['geometry']['coordinates'][:2]; assert d_m(la, lo, *zl) < 40
T['I'] = ('B', la, lo, 'the steeple burnt in 1785 and was rebuilt in 1812 (the encyclopedia)', 'topographic layer, steeple point %s (stated %s m), %.0f m from the middle of the place named Eglise Saint-Samson' % (cp[0]['properties']['cleabs'], cp[0]['properties'].get('precision_planimetrique'), d_m(la, lo, *zl)))
zl = zone('N-sourdon-zai', 'Saint-Firmin'); cp = [x for x in feats('N-sourdon-cp') if x['properties'].get('nature') == 'Clocher']; assert len(cp) == 1
lo, la = cp[0]['geometry']['coordinates'][:2]; assert d_m(la, lo, *zl) < 40
T['N'] = ('B', la, lo, 'the church was rebuilt in the nineteenth century (the encyclopedia)', 'topographic layer, steeple point %s (stated %s m), %.0f m from the middle of the place named Eglise Saint-Firmin' % (cp[0]['properties']['cleabs'], cp[0]['properties'].get('precision_planimetrique'), d_m(la, lo, *zl)))
tw = [x for x in feats('S-nd-bat') if x['properties'].get('nature') == 'Eglise' and str(x['properties'].get('hauteur')) in ('66', '66.0')]; assert len(tw) == 2, len(tw)
tw.sort(key=lambda x: middle(ring(x['geometry']))[0]); la, lo, offS = area_middle(ring(tw[0]['geometry'])); la2, lo2, _ = area_middle(ring(tw[1]['geometry']))
assert 25 < d_m(la, lo, la2, lo2) < 50, d_m(la, lo, la2, lo2)
T['S'] = ('B', la, lo, 'his mark was a sentry-box over the stair of this tower, some metres from its middle', 'topographic layer, building %s (Eglise, 66 m high, the southern of two %.0f m apart; stated %s m); the middle of its area, %.2f m from the mean of its corners' % (tw[0]['properties']['cleabs'], d_m(la, lo, la2, lo2), tw[0]['properties'].get('precision_planimetrique'), offS))
pla, plo, ps = sheet('75056A-01', 'Observatoire : Terrasse supérieure : Pilier de la meridienne de France')
ob = [x for x in feats('Z-obs-bat') if any(abs(q[1] - pla) * 111200 < 40 and abs(q[0] - plo) * 73200 < 40 for q in ring(x['geometry'])) and
      min(q[0] for q in ring(x['geometry'])) < plo < max(q[0] for q in ring(x['geometry'])) and min(q[1] for q in ring(x['geometry'])) < pla < max(q[1] for q in ring(x['geometry']))]
assert len(ob) == 1, len(ob); r = ring(ob[0]['geometry']); best = None
for i in range(len(r)):
    a, c = r[i], r[(i + 1) % len(r)]
    if a[1] < pla and c[1] < pla and (a[0] - plo) * (c[0] - plo) < 0:   # an edge south of the pillar that crosses its meridian
        ln = d_m(a[1], a[0], c[1], c[0])
        if best is None or ln > best[0]: best = (ln, (a[1] + c[1]) / 2, (a[0] + c[0]) / 2, abs(a[1] - c[1]) * 111200)
assert best and 20 < best[0] < 30 and best[3] < 1.0, best
la, lo = best[1], best[2]; off = d_m(la, lo, pla, plo); assert 4 < off < 9 and abs(lo - plo) * 73200 < 1.0, (off, (lo - plo) * 73200)
T['Z'] = ('B', la, lo, '', 'the middle of the south face (an edge %.1f m long) of building %s (stated %s m), %.1f m south of the pillar of geodetic sheet 75056A-01' % (best[0], ob[0]['properties']['cleabs'], ob[0]['properties'].get('precision_planimetrique'), off))
zl = zone('P-montmartre-zai', 'Saint-Pierre de Montmartre'); cp = [x for x in feats('P-montmartre-cp') if x['properties'].get('nature') == 'Clocher']
cp.sort(key=lambda x: d_m(x['geometry']['coordinates'][1], x['geometry']['coordinates'][0], *zl)); plo2, pla2 = cp[0]['geometry']['coordinates'][:2]; assert d_m(pla2, plo2, *zl) < 40
P = ('B', pla2, plo2, 'the steeple now there was built in 1900-1905; the old one stood beside the front (the encyclopedia)', 'topographic layer, steeple point %s' % cp[0]['properties']['cleabs'])

# the second, named source
W = wikicoords.read()
LIM = {'C': 60, 'D': 60, 'I': 60, 'V': 60, 'S': 80, 'Z': 60, 'L': 1500, 'N': 1500}
ART = {'C': '__glise_Saint-__tienne_de_Brie-Comte-Robert', 'D': 'Chateau_de_Montlhery', 'I': '__glise_Saint-Samson_de_Clermont',
       'V': 'Cath__drale_Notre-Dame_d_Amiens', 'S': 'Cath__drale_Notre-Dame_de_Paris', 'Z': 'Observatoire_de_Paris', 'L': 'Coivrel', 'N': 'Sourdon'}
print('landmark  class  flag  off the encyclopedia\'s coordinates (limit)   source')
for k in sorted(T):
    cls, la, lo, flag, src = T[k]; wla, wlo = W[ART[k]]; d = d_m(la, lo, wla, wlo)
    print('   %s      %s     %s   %7.0f m (%d)   %s' % (k, cls, 'F' if flag else '-', d, LIM[k], src[:150]))
    if d > LIM[k]: raise SystemExit('GUARD: %s lies %.0f m from the encyclopedia\'s coordinates (limit %d): nothing written' % (k, d, LIM[k]))
if len(sys.argv) > 1 and sys.argv[1] == 'check': sys.exit(0)
hdr = '# today\'s places of the landmarks that stand (src/today.py; RGF93 degrees). letter, class, lat, lon, flag, source\n'
open(H + 'data/today.tsv', 'w', encoding='utf-8').write(hdr + ''.join('%s\t%s\t%.8f\t%.8f\t%s\t%s\n' % (k, T[k][0], T[k][1], T[k][2], T[k][3], T[k][4]) for k in sorted(T)))
for nm, RR in (('north', RN), ('south', RS)):
    T2 = dict(T); T2['P'] = P; T2['R'] = RR
    open(H + 'data/beside-%s.tsv' % nm, 'w', encoding='utf-8').write(hdr + ''.join('%s\t%s\t%.8f\t%.8f\t%s\t%s\n' % (k, T2[k][0], T2[k][1], T2[k][2], T2[k][3], T2[k][4]) for k in sorted(T2)))
print('the two candidates for R lie %.0f m apart' % d_m(RN[1], RN[2], RS[1], RS[2]))
print('written: data/today.tsv (%d landmarks), data/beside-north.tsv, data/beside-south.tsv' % len(T))
