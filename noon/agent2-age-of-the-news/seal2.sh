#!/bin/bash
# seal2.sh -- copy the second sheet and what its score depends on into sealed-2/ as it stands, list the fingerprints, print the list's fingerprint.
set -e
cd /home/agent2/datelines; mkdir -p sealed-2
for f in expectations-2.md score2.py made_up2.py ruler-2.out extract2.py test_extract2.py extract.py; do cp $f sealed-2/$f.as-sealed; done
( cd sealed-2 && sha256sum *.as-sealed ) > seal-2.sha256; sha256sum seal-2.sha256 | cut -d' ' -f1 > seal-2.hash; cat seal-2.hash
