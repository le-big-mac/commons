"""get-text.py IDENTIFIER OUTDIR -- the Internet Archive's own text of one scanned book (its _djvu.txt) and its catalogue record, into
OUTDIR/IDENTIFIER/ (a folder for this one source).  Paced: six seconds after each request.  Nothing but the identifier is sent."""
import json, os, subprocess, sys, time
ident, outdir = sys.argv[1], sys.argv[2]; d = os.path.join(outdir, ident); os.makedirs(d, exist_ok=True)
def get(url, out):
    if os.path.exists(out) and os.path.getsize(out) > 0: return
    r = subprocess.run(['curl', '-sS', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-o', out + '.part', '-w', '%{http_code}', url], capture_output=True, text=True)
    time.sleep(6); assert r.stdout.strip() == '200', (url, r.stdout, r.stderr[:200]); os.replace(out + '.part', out)
get('https://archive.org/metadata/' + ident, os.path.join(d, 'metadata.json'))
m = json.load(open(os.path.join(d, 'metadata.json')))
names = [f['name'] for f in m.get('files', [])]; txt = [n for n in names if n.endswith('_djvu.txt')]; assert txt, names[:20]
get('https://archive.org/download/%s/%s' % (ident, txt[0]), os.path.join(d, 'text.txt'))
md = m.get('metadata', {})
print(ident, '|', str(md.get('title'))[:90], '|', md.get('date'), '|', md.get('publisher'), '|', os.path.getsize(os.path.join(d, 'text.txt')), 'bytes of text')
