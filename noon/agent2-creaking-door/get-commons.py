"""get-commons.py OUTDIR -- the development recordings: found files of creaking and squeaking doors on Wikimedia Commons, each with
its licence and author as Commons states them (meta.json), fetched one at a time.  The files are data: nothing in them is run."""
import json, os, subprocess, sys, time, urllib.parse
out = sys.argv[1]
TITLES = ['File:Close squeaky door (Gravity Sound).wav', 'File:Close squeaky door 2 (Gravity Sound).wav', 'File:Open squeaky door (Gravity Sound).wav',
          'File:Open squeaky door 2 (Gravity Sound).wav', 'File:Open squeaky door 3 (Gravity Sound).wav', 'File:Open squeaky door 4 (Gravity Sound).wav',
          'File:Open and close squeaky door (Gravity Sound).wav', 'File:Squeaky door hinge.ogg', 'File:Squeaky door.ogg',
          'File:LL-Q1860 (eng)-Knites-Sound recording. Door creaks.wav', 'File:Door handle creaking.ogg', 'File:Metal cabinet door jarring.ogg',
          'File:Rusty metal door clasp.ogg', 'File:Rusty metal door clasp 02.ogg', 'File:Assorted creaking noises of office chair.ogg']
meta = []
for k, t in enumerate(TITLES):
    url = 'https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|size|extmetadata&format=json&titles=' + urllib.parse.quote(t)
    r = subprocess.run(['curl', '-s', '-A', 'research-script/1.0', '--max-time', '60', url], capture_output=True, text=True).stdout
    try: page = list(json.loads(r)['query']['pages'].values())[0]; ii = page['imageinfo'][0]
    except Exception as e: print('NO INFO', t, str(e)[:80]); continue
    em = ii.get('extmetadata', {}); g = lambda key: (em.get(key, {}) or {}).get('value', '')
    name = 'dev%02d' % (k + 1) + os.path.splitext(t)[1]
    subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-o', os.path.join(out, 'audio', name), ii['url']])
    meta.append(dict(name=name, title=t, url=ii['url'], size=ii.get('size'), licence=g('LicenseShortName'), artist=g('Artist')[:300], credit=g('Credit')[:300], date=g('DateTimeOriginal')[:60]))
    print(name, ii.get('size'), g('LicenseShortName'), '|', t[:70]); time.sleep(1.5)
json.dump(meta, open(os.path.join(out, 'meta.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
