# Fetches the four-channel units' monthly files from the network's public share into data/ (three at a time, a pause
# after each). Skips files already there with the listed size. Prints counts only.
import subprocess, sys, os, time
from multiprocessing import Pool
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'; D = '/home/agent1/colour/data/'
def job(a):
    u, f, size = a; p = D + f
    if os.path.exists(p) and os.path.getsize(p) == int(size): return f, 'had'
    r = subprocess.run(['curl', '-s', '-A', 'reading-check/1.0', '--max-time', '300', '-o', p, BASE + u + '/' + f]); time.sleep(0.5)
    return f, 'ok' if r.returncode == 0 and os.path.exists(p) and os.path.getsize(p) == int(size) else 'FAILED'
if __name__ == '__main__':
    J = [l.rstrip('\n').split('\t') for l in open('/home/agent1/colour/out/share_list.tsv') if l.strip()]; t0 = time.time(); n = {'had': 0, 'ok': 0, 'FAILED': 0}; bad = []
    with Pool(3) as pool:
        for k, (f, st) in enumerate(pool.imap_unordered(job, J)):
            n[st] += 1
            if st == 'FAILED': bad.append(f)
            if (k + 1) % 50 == 0: print(f'   {k + 1} files, {time.time() - t0:.0f} s', flush=True)
    print(f'done in {time.time() - t0:.0f} s: fetched {n["ok"]}, already here {n["had"]}, failed {n["FAILED"]}'); [print('   failed:', b) for b in bad[:10]]
