#!/bin/bash
# the seal: fingerprints (full paths) of the sheet, the replies, the programs, the builds, the sources and every
# output so far; then the fingerprint of that list. Nothing is copied anywhere by this script.
set -e
cd ~/neptune
find ~/neptune/sheet ~/neptune/src ~/neptune/out ~/neptune/jpl ~/neptune/lit -type f ! -path '*/__pycache__/*' | sort | xargs sha256sum > ~/neptune/SHA256SUMS-neptune && date -u '+%Y-%m-%d %H:%M:%S UTC' > ~/neptune/SEALED-AT && sha256sum ~/neptune/SHA256SUMS-neptune ~/neptune/sheet/expectations-neptune.md ~/neptune/src/mach.py ~/neptune/src/study.py ~/neptune/src/marks.py && wc -l ~/neptune/SHA256SUMS-neptune && cat ~/neptune/SEALED-AT
