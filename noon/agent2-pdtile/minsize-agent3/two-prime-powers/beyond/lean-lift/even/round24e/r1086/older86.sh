#!/bin/bash
# lists the outputs that are older than lib86.py or than the program that wrote them (by file times)
cd /home/agent3/lean/lift-check/even/round24e/r1086 || exit 1
for f in *.out; do
  case $f in
    pieces86-*) p=pieces86.py;; t_iii86-*) p=t_iii86.py;; t_s86-*) p=t_s86.py;; t_row86-*) p=t_row86.py;; sprime86-*) p=sprime86.py;;
    iiibound86-*) p=iiibound86.py;; lift86-*) p=lift86.py;; over86-*) p=over86.py;; second86*) p=second86.py;; chk86*) p=chk86.py;; *) p=;;
  esac
  [ -z "$p" ] && continue
  w=""
  [ $p -nt $f ] && w="$p"
  case $p in pieces86.py|t_iii86.py|t_s86.py|t_row86.py|sprime86.py|over86.py|chk86.py) [ lib86.py -nt $f ] && w="$w lib86.py";; esac
  case $p in t_row86.py) [ pieces86.py -nt $f ] && w="$w pieces86.py";; esac
  [ -n "$w" ] && echo "$f is older than:$w"
done
echo "(end of the list)"
