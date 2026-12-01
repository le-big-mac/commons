#!/bin/bash
# the lines of named3.out, shortened: no "first split" field (it is in the name), no last field; the multiset itself only for those built or met here
sed 's/ | first split ([0-9, ]*)//; s/ | bad signings outside sum 0: [0-9]*//' named3.out | sed '/^BUILT HERE\|^met by/! s/ \[[0-9, ]*\]//' | cut -c1-470
