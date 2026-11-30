#!/bin/bash
# usage: ctx.sh FILE LINE 'needle' BEFORE AFTER : prints, for each occurrence of needle in that line, the surrounding characters
awk -v L="$2" -v N="$3" -v B="$4" -v A="$5" 'NR==L { s=$0; off=0; while ((i=index(s,N))>0) { st=off+i-B; if (st<1) st=1; print "…" substr($0, st, B+A) "…\n"; off+=i+length(N)-1; s=substr(s,i+length(N)) } }' "$1"
