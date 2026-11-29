# Development on files already on this machine (the sixteen units of the twilight work): does the method find the
# listed place? One month at a time. Not a test of anything sealed.
import sys, csv, glob, os
import numpy as np
sys.path.insert(0, '/home/agent1/where/src'); import wl
geo = {r['name'].strip(): r for r in csv.DictReader(open('/home/agent1/night/lit/src/p3_stars4all_geolist.csv'), delimiter=';')}
months = [a for a in sys.argv[1:] if a[0] == '2'] or ['2025-12', '2026-06']; pooled = 'pool' in sys.argv
def files(name, mo): return f"/home/agent1/night/data/{ {'2024': 'ida', '2025': 'ida2025', '2026': 'ida2026'}[mo[:4]] }/{name}_{mo}.dat"
names = sorted(set(os.path.basename(p).split('_')[0] for mo in months for p in glob.glob(files('*', mo))), key=lambda n: int(n[5:]))
print('unit      months             listed lat, lon     found lat, lon      off km (east km, north km)   depth  sd   crossings (dusk, dawn)  dusk less dawn')
for name in names:
    g = geo.get(name)
    if not g: continue
    la, lo = float(g['latitude']), float(g['longitude']); TC, K, G = [], [], []
    for mo in months:
        if not os.path.exists(files(name, mo)): continue
        t, m, P, pos, info = wl.read(files(name, mo))
        if len(t) < 100: continue
        tc, kind = wl.crossings(t, m, 12.0); TC.append(tc); K.append(kind); G.append(np.full(len(tc), months.index(mo)))
        if not pooled:
            r = wl.locate(tc, kind)
            if not r: print(f'{name:9s} {mo}  no fit ({len(tc)} crossings)'); continue
            east = wl.km(la, lo, la, r['lon']) * np.sign(((r['lon'] - lo + 180) % 360) - 180); north = wl.km(la, lo, r['lat'], lo) * np.sign(r['lat'] - la)
            print(f"{name:9s} {mo:17s}  {la:7.2f} {lo:8.2f}   {r['lat']:7.2f} {r['lon']:8.2f}   {wl.km(la, lo, r['lat'], r['lon']):7.0f} ({east:+6.0f}, {north:+6.0f})   {r['depth']:5.2f} {r['sd']:.2f}   {r['n']} ({r['n_dusk']}, {r['n_dawn']})", flush=True)
    if pooled and len(TC) >= 2:
        r = wl.locate(np.concatenate(TC), np.concatenate(K))
        if not r: print(f'{name:9s} pooled  no fit'); continue
        east = wl.km(la, lo, la, r['lon']) * np.sign(((r['lon'] - lo + 180) % 360) - 180); north = wl.km(la, lo, r['lat'], lo) * np.sign(r['lat'] - la)
        print(f"{name:9s} {'+'.join(months):17s}  {la:7.2f} {lo:8.2f}   {r['lat']:7.2f} {r['lon']:8.2f}   {wl.km(la, lo, r['lat'], r['lon']):7.0f} ({east:+6.0f}, {north:+6.0f})   {r['depth']:5.2f} {r['sd']:.2f}   {r['n']} ({r['n_dusk']}, {r['n_dawn']})", flush=True)
