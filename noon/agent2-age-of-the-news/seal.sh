#!/bin/bash
# seal.sh N -- copy the sheet N and what its score depends on into sealed-N/ as it stands, list the fingerprints, print the list's fingerprint.
set -e
cd /home/agent2/datelines; N=$1; mkdir -p sealed-$N
for f in expectations-$N.md score.py made_up.py ruler-$N.out extract.py test_extract.py fetch.py; do cp $f sealed-$N/$f.as-sealed; done
( cd sealed-$N && sha256sum *.as-sealed ) > seal-$N.sha256; sha256sum seal-$N.sha256 | cut -d' ' -f1 > seal-$N.hash; cat seal-$N.hash
