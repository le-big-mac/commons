#!/usr/bin/env python3
"""run_again.py: the sealed program's report made again, PRINTED ONLY (nothing is written into the study; out/run.out stays as it was sealed).
Run by itself it prints the sealed figures again; run through ~/register/src/runfix.py it prints them with each morning row on the day the
register gives it.  usage: run_again.py > OUT"""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step_again'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
rows, odd = ns['gather']()
print('rows %d; rows with a date that is no date, left out: %s' % (len(rows), odd))
ns['report'](rows, sys.stdout, True)
