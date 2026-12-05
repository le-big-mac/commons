# The long axis of a building from its outline.
#   axis.py test                      self-test on made-up outlines with worked answers
#   axis.py FILE.geojsonseq OUT.tsv   one row for every area in the file (osmium export), with its tags and its axis
# For an outline (the outer ring of the largest part of the area), in metres east and north of its own centroid:
#   area; the axis of its largest second moment of area ("moments axis"), as an azimuth east of north folded to 0..180; elongation = the root of the ratio of the two
#   principal second moments; and a "wall axis": the length-weighted mean direction of the edges that lie within 20 degrees of the moments axis or of its perpendicular
#   (taken again within 10 degrees of the first answer), which follows the walls and not the porches; and the share of the perimeter that those edges make.
import sys, json, math
R = 6371008.8
def ring_xy(ring):
    """lon/lat ring -> metres east and north of the ring's mean point (a local flat map; good to a part in ten thousand over a building)"""
    lon0 = sum(p[0] for p in ring) / len(ring); lat0 = sum(p[1] for p in ring) / len(ring); k = math.cos(math.radians(lat0))
    return [(math.radians(p[0] - lon0) * R * k, math.radians(p[1] - lat0) * R) for p in ring], lon0, lat0
def area_centroid(xy):
    a = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
        c = x0 * y1 - x1 * y0; a += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    a *= 0.5
    return a, (cx / (6 * a), cy / (6 * a)) if a else (0.0, 0.0)
def measure(ring):
    """ring: closed list of (lon, lat).  Returns None for a degenerate outline, else a dict."""
    if len(ring) < 4: return None
    xy, lon0, lat0 = ring_xy(ring); a, (cx, cy) = area_centroid(xy)
    if abs(a) < 1e-6: return None
    xy = [(x - cx, y - cy) for x, y in xy]; sxx = syy = sxy = 0.0
    for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
        c = x0 * y1 - x1 * y0
        sxx += c * (x0 * x0 + x0 * x1 + x1 * x1); syy += c * (y0 * y0 + y0 * y1 + y1 * y1); sxy += c * (x0 * y1 + 2 * x0 * y0 + 2 * x1 * y1 + x1 * y0)
    sxx /= 12 * a; syy /= 12 * a; sxy /= 24 * a          # second moments of area over the area: variances of x and y and their covariance
    t = 0.5 * math.atan2(2 * sxy, sxx - syy)              # angle of the major axis from east, counter-clockwise
    d = math.hypot(sxx - syy, 2 * sxy); l1 = 0.5 * (sxx + syy + d); l2 = 0.5 * (sxx + syy - d)
    az_m = (90.0 - math.degrees(t)) % 180.0; elong = math.sqrt(l1 / l2) if l2 > 0 else float('inf')
    # the walls
    edges = []; per = 0.0
    for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        if L > 0: edges.append((L, math.degrees(math.atan2(x1 - x0, y1 - y0)) % 180.0)); per += L
    def fold(a, ref): return ((a - ref + 45.0) % 90.0) - 45.0
    az_w = az_m
    for lim in (20.0, 10.0):
        num = den = 0.0
        for L, a_ in edges:
            dv = fold(a_, az_w)
            if abs(dv) <= lim: num += L * dv; den += L
        if den > 0: az_w = (az_w + num / den) % 180.0
    share = sum(L for L, a_ in edges if abs(fold(a_, az_w)) <= 10.0) / per if per else 0.0
    return dict(lat=lat0 + math.degrees(cy / R), lon=lon0 + math.degrees(cx / (R * math.cos(math.radians(lat0)))), area=abs(a), elong=elong, az_m=az_m, az_w=az_w, share=share, nvert=len(ring) - 1)
def largest_outer(geom):
    """the outer ring of the largest polygon of a Polygon or MultiPolygon"""
    polys = [geom['coordinates']] if geom['type'] == 'Polygon' else geom['coordinates']; best = None
    for p in polys:
        if not p or len(p[0]) < 4: continue
        xy, _, _ = ring_xy(p[0]); a = abs(area_centroid(xy)[0])
        if best is None or a > best[0]: best = (a, p[0])
    return (best[1], len(polys)) if best else (None, 0)
KEYS = ['building', 'amenity', 'religion', 'denomination', 'name', 'start_date', 'wikidata', 'heritage', 'historic', 'place_of_worship', 'ruins', 'abandoned', 'disused']
def run(src, out):
    n = k = 0
    with open(out, 'w', encoding='utf-8') as o:
        o.write('\t'.join(['id', 'lat', 'lon', 'area', 'elong', 'az_m', 'az_w', 'share', 'nvert', 'parts'] + KEYS) + '\n')
        for line in open(src, encoding='utf-8'):
            line = line.strip('\x1e\n ')
            if not line: continue
            f = json.loads(line); g = f.get('geometry') or {}
            if g.get('type') not in ('Polygon', 'MultiPolygon'): continue
            n += 1; ring, parts = largest_outer(g); m = measure(ring) if ring else None
            if not m: continue
            k += 1; p = f.get('properties', {}); clean = lambda v: str(v).replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')
            o.write('\t'.join([str(f.get('id', '')), f'{m["lat"]:.5f}', f'{m["lon"]:.5f}', f'{m["area"]:.0f}', f'{m["elong"]:.3f}', f'{m["az_m"]:.2f}', f'{m["az_w"]:.2f}', f'{m["share"]:.3f}', str(m['nvert']), str(parts)] + [clean(p.get(q, '')) for q in KEYS]) + '\n')
    print(f'{src}: {n} areas, {k} measured -> {out}')
def test():
    """made-up outlines at latitude 50 with worked answers"""
    lat0, lon0 = 50.0, 6.0; k = math.cos(math.radians(lat0))
    def ll(pts): return [(lon0 + math.degrees(x / (R * k)), lat0 + math.degrees(y / R)) for x, y in pts] + [(lon0 + math.degrees(pts[0][0] / (R * k)), lat0 + math.degrees(pts[0][1] / R))]
    def rot(pts, az):          # the outline is drawn with its long axis pointing north, then turned clockwise by az
        a = math.radians(az); return [(x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    rect = [(-5, -15), (5, -15), (5, 15), (-5, 15)]                                                      # 10 by 30 m: elongation 3
    porch = [(-5, -15), (5, -15), (5, -5), (9, -5), (9, 1), (5, 1), (5, 15), (-5, 15)]                    # the same with a porch on one side
    cross = [(-4, -20), (4, -20), (4, 2), (12, 2), (12, 10), (4, 10), (4, 20), (-4, 20), (-4, 10), (-12, 10), (-12, 2), (-4, 2)]   # nave 8 by 40 with a transept 24 by 8
    apse = [(-5, -15), (5, -15), (5, 13)] + [(5 * math.cos(math.radians(t)), 13 + 5 * math.sin(math.radians(t))) for t in range(15, 180, 15)] + [(-5, 13)]   # a round east end
    ok = True
    for name, pts, tol_m, want_el in (('rectangle', rect, 0.01, 3.0), ('with a porch', porch, 6.0, None), ('cross', cross, 0.01, None), ('with an apse', apse, 0.01, None)):
        for az in (0.0, 37.0, 86.5, 90.0, 123.25, 179.0):
            m = measure(ll(rot(pts, az))); dm = ((m['az_m'] - az + 90) % 180) - 90; dw = ((m['az_w'] - az + 90) % 180) - 90
            good = abs(dm) <= tol_m and abs(dw) <= 0.02 and (want_el is None or abs(m['elong'] - want_el) < 0.01); ok &= good
            print(f'   {name:13s} drawn at {az:7.2f}: moments axis {m["az_m"]:7.2f} ({dm:+.2f}), wall axis {m["az_w"]:7.2f} ({dw:+.3f}), elongation {m["elong"]:.2f}, area {m["area"]:.0f}, walls {m["share"]:.2f}  {"ok" if good else "WRONG"}')
    m = measure(ll(rect)); ok &= abs(m['area'] - 300) < 0.5 and abs(m['lat'] - lat0) < 1e-6 and abs(m['lon'] - lon0) < 1e-6
    print('self-test', 'passed' if ok else 'FAILED'); return ok
if __name__ == '__main__':
    if sys.argv[1:] == ['test']: sys.exit(0 if test() else 1)
    run(sys.argv[1], sys.argv[2])
