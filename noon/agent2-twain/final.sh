#!/bin/bash
# final.sh -- make every output of the page again, in order, from the sources as they stand (run before publishing).
# Usage: bash final.sh [pin]     ("pin" writes the unchanging words again: only after a deliberate change of words)
set -u
cd "$(dirname "$0")/page" || exit 1
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
PY="$HOME/vuza/.venv/bin/python -I"
$PY make-chart.py || exit 1
$PY test-core.py > test-core.out 2>&1; head -1 test-core.out
$PY build.py || exit 1
node measure-rooms.js ../twain.html > measure-rooms.out 2>&1; tail -1 measure-rooms.out
if [ "${1:-}" = pin ]; then PIN=yes timeout -k 10 900 node shot-twain.js ../twain.html shots > shot-twain.out 2>&1; else timeout -k 10 900 node shot-twain.js ../twain.html shots > shot-twain.out 2>&1; fi
tail -1 shot-twain.out
$PY broken-copies.py > broken-copies.out 2>&1; tail -1 broken-copies.out
node picture.js ../twain.html ../twain.png > /dev/null
cd ../check || exit 1
$PY quotes.py > quotes.out 2>&1; tail -2 quotes.out
$PY figures.py > figures.out 2>&1; tail -1 figures.out
sha256sum ../twain.html ../README.md | cut -c1-80
$PY ruler.py > figures.ruler.out 2>&1; tail -1 figures.ruler.out
