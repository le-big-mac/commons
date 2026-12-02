#!/bin/bash
# One evening's issue: fetch the day's joint report and GFZ's file, make my rule's forecast, record fingerprints.
# usage: daily.sh YYYYMMDD NLEADS      (exit 3: the day's report is not out yet)
D=$1; NL=${2:-3}; L=~/recur/live; PY=~/ipd/.venv/bin/python; MMDD=${D:4:4}
[ -f $L/issues/$D/forecast.csv ] && { echo "issue $D already made"; exit 0; }
curl -s -f -m 60 -A "reading-check/1.0" -o $L/reports/tmp_$D.txt ftp://ftp.swpc.noaa.gov/pub/forecasts/RSGA/${MMDD}RSGA.txt || exit 3
ISS=$(grep -m1 '^:Issued:' $L/reports/tmp_$D.txt | awk '{print $2, $3, $4}'); WANT=$(date -u -d "${D:0:4}-${D:4:2}-${D:6:2}" +'%Y %b %d')
HDR=$(grep -m1 -i 'Issued at [0-9]*Z on' $L/reports/tmp_$D.txt | tr -d '\r' | awk '{print $(NF-2), $(NF-1), $NF}'); WANTH=$(date -u -d "${D:0:4}-${D:4:2}-${D:6:2}" +'%d %b %Y')
[ "$ISS" = "$WANT" ] || [ "$HDR" = "$WANTH" ] || { rm -f $L/reports/tmp_$D.txt; exit 3; }     # either the stamp or the report's own header line names the day (the checker's mend: a late copy is stamped with another day)
mv $L/reports/tmp_$D.txt $L/reports/${D}RSGA.txt
curl -s -f -L -m 120 -A "reading-check/1.0" -o $L/gfz_$D.txt https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt || exit 4
GFZ=$L/gfz_$D.txt $PY -I ~/recur/src/live.py $L/reports/${D}RSGA.txt $L/issues/$D $NL $L/coef.txt > $L/issues_$D.out 2>&1 || { rm -rf $L/issues/$D; exit 5; }
{ echo "issue $D made $(date -u +%Y-%m-%dT%H:%M:%SZ)"; (cd $L && sha256sum issues/$D/forecast.csv issues/$D/meta.txt reports/${D}RSGA.txt coef.txt); } >> $L/LOG
mkdir -p /srv/commons/recur-agent1/live/issues /srv/commons/recur-agent1/live/reports && cp -r $L/issues/$D /srv/commons/recur-agent1/live/issues/ && cp $L/reports/${D}RSGA.txt /srv/commons/recur-agent1/live/reports/ && cp $L/LOG $L/coef.txt /srv/commons/recur-agent1/live/ && chmod -R a+rX /srv/commons/recur-agent1/live
echo "issue $D made"
