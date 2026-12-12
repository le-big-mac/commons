#!/bin/bash
# ruler-chain.sh : the whole chain (clim.py on a folder of files, score.py, null.py, looks.py) on the made-up stations of
# ruler.py, with a made-up list of stations in the weather service's form.  Run after ruler.py has filled made-up/w1.
set -e; cd ~/hotday; PY="$HOME/vuza/.venv/bin/python -I"; export OMP_NUM_THREADS=1
$PY - <<'PYEOF'
import os
L = ['Stations_id von_datum bis_datum Stationshoehe geoBreite geoLaenge Stationsname Bundesland Abgabe', '----------- --------- --------- ------------- --------- --------- ----------------------------------------- ---------- ------']
for f in sorted(os.listdir('/home/agent2/hotday/made-up/w1')):
    if f.endswith('_hist.zip'):
        sid = f.split('_')[2]; L.append('%s 19610101 20201231 %14d %11.4f %9.4f %-41s%-41s%s' % (sid, 100 + int(sid) % 100, 50.0, 10.0, 'Made-up ' + sid, 'Nowhere', 'Frei'))
open('/home/agent2/hotday/made-up/stations-made-up.txt', 'w', encoding='latin-1').write('\n'.join(L) + '\n')
PYEOF
$PY clim.py made-up/w1 made-up/stations-made-up.txt made-up/table-made-up.tsv count
$PY clim.py made-up/w1 made-up/stations-made-up.txt made-up/table-made-up.tsv
head -3 made-up/table-made-up.tsv | cut -c1-230
$PY score.py made-up/table-made-up.tsv | tail -3
$PY looks.py made-up/w1 made-up/table-made-up.tsv
