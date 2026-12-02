# Referee: runs one of the author's programs as it stands (read only; -B; output goes to my folder by redirection)
import sys, os, runpy
d = '/home/agent3/lean/lift-check/even/round24e/r1644'
os.chdir(d); sys.path.insert(0, d)
runpy.run_path(os.path.join(d, sys.argv[1]), run_name='__main__')
