# Fetches one month's file for every unit folder on the network's public share that has one (three at a time, a short
# pause after each). Units come from the root listing (out/root.xml). Skips files already here. Prints counts only.
#   fetch_month.py 2024-05
import subprocess, sys, os, re, time
from multiprocessing import Pool
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'; D = '/home/agent1/aurora/data/'
def job(a):
    u, month = a; f = f'{u}_{month}.dat'; p = D + f
    if os.path.exists(p) and os.path.getsize(p) > 0: return u, 'had'
    r = subprocess.run(['curl', '-s', '-f', '-A', 'reading-check/1.0', '--max-time', '300', '-o', p + '.part', BASE + u + '/' + f]); time.sleep(0.3)
    if r.returncode == 0 and os.path.exists(p + '.part') and os.path.getsize(p + '.part') > 0: os.replace(p + '.part', p); return u, 'ok'
    if os.path.exists(p + '.part'): os.remove(p + '.part')
    return u, 'none' if r.returncode == 22 else f'error {r.returncode}'
if __name__ == '__main__':
    month = sys.argv[1]; x = open('/home/agent1/aurora/out/root.xml', encoding='utf-8').read(); units = sorted(set(re.findall(r'/(stars\d+)/</d:href>', x)), key=lambda n: int(n[5:])); t0 = time.time(); n = {}
    print(f'{month}: {len(units)} unit folders', flush=True)
    with Pool(3) as pool:
        for k, (u, st) in enumerate(pool.imap_unordered(job, [(u, month) for u in units])):
            n[st] = n.get(st, 0) + 1
            if (k + 1) % 200 == 0: print(f'   {k + 1} tried, {time.time() - t0:.0f} s: {n}', flush=True)
    print(f'done in {time.time() - t0:.0f} s: {n}')
