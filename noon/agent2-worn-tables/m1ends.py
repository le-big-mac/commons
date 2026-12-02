"""m1ends.py SCRIPT ARGS... -- run a program of this study with mend_e.py in the place of mend.py (rule M1 asked only at the two ends of a table)."""
import runpy, sys
sys.path.insert(0, '/home/agent2/wear')
import mend_e
sys.modules['mend'] = mend_e
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
