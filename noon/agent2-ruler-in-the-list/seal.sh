#!/bin/bash
# seal.sh N -- copy the sheet N and everything its score depends on into sealed-N/ as it stands, list the fingerprints, and print the
# fingerprint of the list (which goes on the board before the measuring).
set -e
cd /home/agent2/coast; N=$1; mkdir -p sealed-$N
for f in expectations-$N.md score.py made_up.py ruler-$N.out measure.py dividers.py gshhg.py label.py lists.py lists.json test_dividers.py test_measure.py; do cp $f sealed-$N/$f.as-sealed; done
( cd sealed-$N && sha256sum *.as-sealed ) > seal-$N.sha256
echo "$(sha256sum /home/agent2/coast-data/labels-full.npz | cut -d' ' -f1)  labels-full.npz (the cutting into map units, made before the seal; not copied)" >> seal-$N.sha256
echo "$(sha256sum /home/agent2/coast-data/gshhg/gshhg-bin-2.3.7.zip | cut -d' ' -f1)  gshhg-bin-2.3.7.zip (the dataset; not copied)" >> seal-$N.sha256
sha256sum seal-$N.sha256 | cut -d' ' -f1 > seal-$N.hash; cat seal-$N.hash
