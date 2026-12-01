"""wdlib.py -- one polite request at a time to a Wikimedia service: at most ten a minute (the limit for a client that does not identify itself:
https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits, read 1 December 2026), and the Retry-After of a 429 or 503 obeyed."""
import subprocess, time
UA = 'research-script/1.0 (colours of paintings; one-off study)'
GAP = 6.5
_last = [0.0]
def get(url, params=None, out=None, tries=5):
    """returns (status, body text or None if written to out)"""
    for k in range(tries):
        wait = GAP - (time.time() - _last[0])
        if wait > 0: time.sleep(wait)
        cmd = ['curl', '-s', '-L', '-A', UA, '--max-time', '90', '-w', '\n%{http_code} %header{retry-after}', url]
        if params:
            cmd.insert(1, '-G')
            for a, b in params.items(): cmd += ['--data-urlencode', '%s=%s' % (a, b)]
        if out: cmd += ['-o', out]
        r = subprocess.run(cmd, capture_output=True); _last[0] = time.time()
        tail = r.stdout.rsplit(b'\n', 1)[-1].decode('ascii', 'replace').split()
        status = int(tail[0]) if tail and tail[0].isdigit() else 0
        if status in (429, 503):
            ra = int(tail[1]) if len(tail) > 1 and tail[1].isdigit() else 30
            time.sleep(min(max(ra, 5), 300) + 2); continue
        body = None if out else r.stdout.rsplit(b'\n', 1)[0].decode('utf-8', 'replace')
        return status, body
    return status, None
