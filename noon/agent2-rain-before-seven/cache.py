"""cache.py -- the records as arrays in one file (private: ~/rain-data/cache/records.npz), so that the looks after the score need not read 134 files each time.
Made by load.py as sealed; the arrays are what run-real.py scored (ind: Germany by the indicator; uk: Britain) and, beside them, Germany by amount
(amt: a tenth of a millimetre or more in the hour)."""
import csv, os, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L
names = []; ind = []; amt = []
for r in csv.DictReader(open('/home/agent2/rain/stations-de.csv', encoding='utf-8')):
    p = os.path.join('/home/agent2/rain-data/dwd', r['file']); w, h, m, y = L.germany(p); ind.append(w); amt.append(L.germany(p, amount=True)[0]); names.append(r['name'])
BRITISH = [('037720', 'London Heathrow'), ('033340', 'Manchester Ringway'), ('031600', 'Edinburgh'), ('039170', 'Belfast Aldergrove'), ('038270', 'Plymouth Mount Batten'), ('030050', 'Lerwick')]
uk = []; kept = []
for usaf, name in BRITISH: w, hu, mu, yu, k = L.britain('/home/agent2/rain-data/isd', usaf); uk.append(w); kept.append(','.join(map(str, k)))
hd, md, yd = L.clock('Europe/Berlin', L.N0, L.N1); hds, mds, yds = L.clock('Europe/Berlin', L.N0, L.N1, True); hus, mus, yus = L.clock('Europe/London', L.N0, L.N1, True)
np.savez_compressed('/home/agent2/rain-data/cache/records.npz', ind=np.array(ind), amt=np.array(amt), uk=np.array(uk), names=np.array(names), uknames=np.array([n for _, n in BRITISH]), ukkept=np.array(kept),
                    h_de=hd, m_de=md, y_de=yd, h_de_clock=hds, m_de_clock=mds, h_uk=hu, m_uk=mu, y_uk=yu, h_uk_clock=hus, m_uk_clock=mus)
print('cached: %d German stations, %d British; %d hours each' % (len(ind), len(uk), len(hd)))
