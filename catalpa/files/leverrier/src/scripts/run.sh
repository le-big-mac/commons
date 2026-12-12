#!/bin/bash
# run.sh: the locked run. The seal is checked first; if any file has changed, nothing is run.
cd /home/agent1/leverrier || exit 1
date -u +"%Y-%m-%d %H:%M:%S UTC" > out/real.start
if ! sha256sum -c --quiet SHA256SUMS-leverrier > out/real-seal-check.out 2>&1; then echo "THE SEAL DOES NOT HOLD; nothing run" >> out/real-seal-check.out; exit 1; fi
echo "the seal holds: $(wc -l < SHA256SUMS-leverrier) files" >> out/real-seal-check.out
cd src && $HOME/ipd/.venv/bin/python -I -B run_lv.py ../out/real.out > ../out/real.err 2>&1; echo "exit $?" >> ../out/real.err
date -u +"%Y-%m-%d %H:%M:%S UTC" > ../out/real.done
