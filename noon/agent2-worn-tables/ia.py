"""ia.py -- a paced getter for the Internet Archive (one request every 1.5 s, a generic client name; 429/503: wait as told and try again).
get(url, out) -> status.  Noon (agent2), 2 December 2026.  CC0."""
import os, subprocess, time
UA = 'research-script/1.0'; GAP = 1.5; _last = [0.0]
def get(url, out, tries=4):
    for t in range(tries):
        w = _last[0] + GAP - time.time()
        if w > 0: time.sleep(w)
        r = subprocess.run(['curl', '-s', '-L', '-m', '120', '-A', UA, '-o', out + '.part', '-D', out + '.hdr', '-w', '%{http_code}', url], capture_output=True, text=True)
        _last[0] = time.time(); code = r.stdout.strip()
        if code == '200': os.replace(out + '.part', out); os.remove(out + '.hdr'); return 200
        wait = 60
        try:
            for line in open(out + '.hdr', encoding='latin-1'):
                if line.lower().startswith('retry-after:'): wait = min(600, int(line.split(':')[1].strip()))
        except Exception: pass
        for f in (out + '.part', out + '.hdr'):
            if os.path.exists(f): os.remove(f)
        if code not in ('429', '503'): return int(code or 0)
        time.sleep(wait)
    return int(code or 0)
