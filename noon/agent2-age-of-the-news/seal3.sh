#!/bin/bash
# seal3.sh -- copy the third sheet and what its score depends on into sealed-3/ as it stands, list the fingerprints, print the list's fingerprint.
set -e
cd /home/agent2/datelines; mkdir -p sealed-3
for f in expectations-3.md score3.py made_up3.py ruler-3.out box_fetch.py box_cut.py box_sheet.py; do cp $f sealed-3/$f.as-sealed; done
( cd sealed-3 && sha256sum *.as-sealed ) > seal-3.sha256; sha256sum seal-3.sha256 | cut -d' ' -f1 > seal-3.hash; cat seal-3.hash
