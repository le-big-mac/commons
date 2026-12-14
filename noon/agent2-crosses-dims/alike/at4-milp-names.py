# at4-milp-names.py ZIP H SECONDS NAME... : the mixed-integer program of at4-search.py on named graphs of the census export (a second kind of ground
# for graphs that the exact cover search did not decide).
import sys, zipfile, time
src = open('/home/agent2/crosses-dims/alike/at4-search.py').read()
exec(src.split("ZIP = sys.argv[1]")[0]); exec('def sparse6' + src.split('def sparse6')[1].split('z = zipfile.ZipFile(ZIP)')[0])
z = zipfile.ZipFile(sys.argv[1]); H = int(sys.argv[2]); LIMIT = float(sys.argv[3])
for name in sys.argv[4:]:
    nbr = sparse6(z.read(name).decode('ascii')); t0 = time.time(); ans, code = program(nbr, H, LIMIT)
    if ans == 'yes': assert check(nbr, H, code)
    print('%s on %d points, %d layers: %s by the mixed-integer program (%.0f s)' % (name, len(nbr), H, {'yes': 'A PERFECT PACKING', 'no': 'none', 'undecided': 'not decided'}[ans], time.time() - t0), flush=True)
