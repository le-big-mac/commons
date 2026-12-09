"""gather3.py DATADIR -- sheet 3's sweep, run AFTER its fingerprint stands on the board: pages 2 to 6 of every number of the New-York Tribune
(sn83030214) from 22 November to 24 December 1875 that the Library of Congress has, each read in the Library's own words (20 s after each
request; a page without data is asked once more after 60 s; three such pages running end the sweep).  Pages already kept are read from
the disk.  Writes sweep.tsv (date, address, admitted, joiner, word, houssaye) and sweep-status.txt, and prints each admitted page."""
import datetime, json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE); import gather2 as G
D = sys.argv[1].rstrip('/') + '/'; P = D + 'loc-pages/'; os.makedirs(P, exist_ok=True); rows = []; nread = 0; bad = 0; ended = False
day = datetime.date(1875, 11, 22)
while day <= datetime.date(1875, 12, 24) and not ended:
    for sp in (2, 3, 4, 5, 6):
        a = 'https://www.loc.gov/resource/sn83030214/%s/ed-1/?sp=%d' % (day.isoformat(), sp); key = re.sub(r'[^A-Za-z0-9]', '_', a)[-60:]; w = P + key + '.words'
        if not os.path.exists(w):
            pj = None
            for attempt in (1, 2):
                j = P + key + '.json'
                if not os.path.exists(j): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', j, a + '&fo=json']); time.sleep(20)
                try: pj = json.load(open(j, encoding='utf-8')); break
                except Exception: os.remove(j); pj = None; time.sleep(60 if attempt == 1 else 0)
            if pj is None:
                bad += 1; print('%s p%d | no data' % (day, sp), flush=True)
                if bad >= 3: ended = True; break
                continue
            ft = (pj.get('resource') or {}).get('fulltext_file') or (pj.get('page') or [{}])[0].get('fulltext_file')
            if not ft: print('%s p%d | no words named (no such number or page?)' % (day, sp), flush=True); bad = 0; break
            subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', w, ft]); time.sleep(20)
        bad = 0; raw = open(w, encoding='utf-8', errors='replace').read()
        try:
            m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
        except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
        s = re.sub(r'\s+', ' ', s); nread += 1; k = G.admitted(s)
        if not k: rows.append((day.isoformat(), a, 'no', 'unread', 'unread', 'no')); continue
        t = s[max(0, k.start() - 200):k.start() + 500]; h = 'yes' if re.search(r'(?i)houssaye', s[max(0, k.start() - 8000):k.start()]) else 'no'
        rows.append((day.isoformat(), a, 'yes', G.joiner(t), G.word(t), h)); print('%s p%d | ADMITTED: ...%s...' % (day, sp, t[100:440]), flush=True)
    day += datetime.timedelta(days=1)
open(D + 'sweep.tsv', 'w', encoding='utf-8').write('date\twhere\tadmitted\tjoiner\tword\thoussaye\n' + ''.join('\t'.join(r) + '\n' for r in rows))
st = 'read %d pages%s' % (nread, '; ended by pages without data' if ended else ''); open(D + 'sweep-status.txt', 'w', encoding='utf-8').write(st + '\n'); print(st + '; admitted: %d' % sum(1 for r in rows if r[2] == 'yes'), flush=True)
