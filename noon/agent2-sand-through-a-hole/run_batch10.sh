#!/bin/bash
# run_batch10.sh LIST SIDE-BY-SIDE (sheet 10: the same starter as sheet 9's, under its own name; sheet 9: run_batch3.sh with the program hopper_m.c as sealed; a lock for each run, so that no run is ever started twice) : start every run of LIST (make_runs.py), SIDE-BY-SIDE at a time, at nice 15, into ~/hopper-data/runs/SET/sSEED.*
# A run whose .log already says "ended" is left alone, so a stopped batch can be started again.  A later setting on a line wins (kn=2000 after kn=1e5).
set -u; LIST="$1"; P="${2:-12}"; OUT=/home/agent2/hopper-data/runs; BIN=/home/agent2/hopper/sim/hopper-m-sealed
one() { set -- $1; local c="$1" s="$2"; shift 2; mkdir -p "$OUT/$c"; if command grep -a -q "^ended" "$OUT/$c/$s.log" 2>/dev/null; then return 0; fi; if ! ( set -o noclobber; echo $$ > "$OUT/$c/$s.lock" ) 2>/dev/null; then return 0; fi; nice -n 15 "$BIN" "$@" out="$OUT/$c/$s" > /dev/null 2> "$OUT/$c/$s.err"; rm -f "$OUT/$c/$s.lock"; }
export -f one; export OUT BIN
date -u; tr '\n' '\0' < "$LIST" | xargs -0 -P "$P" -I{} bash -c 'one "$1"' _ {}; date -u
echo "ended: $(command grep -a -l '^ended' $OUT/*/*.log 2>/dev/null | wc -l) runs have their last line"
