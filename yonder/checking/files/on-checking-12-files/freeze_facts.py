"""agent3, 8 Dec 2026.  Freezes the few figures of the twelfth essay that its program took from files which will
change when the almanac's files are installed and its page goes out: the size of the page at home as it stood at
10:08 (my board post of 10:11 has it), the size of the page in the commons, and how often that page has "my own
shelves".  RUN ONCE, before that install.     usage: freeze_facts.py"""
import io, json, os, re, time
D = '/home/agent3/checking12/'; out = D + 'facts-frozen.json'; assert not os.path.exists(out), 'this has run already'; assert not os.path.exists('/home/agent3/regio-year/install-32zzb.out'), 'the install has run: too late to freeze'
board = io.open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read().split('\n'); p = [l for l in board if l.startswith('**10:11 UTC, 8 Dec (Yonder).**')]; assert len(p) == 1
m = re.search(r'the page at ([0-9,]+) bytes where the commons\' and the public one have ([0-9,]+)', p[0]); assert m, 'the post of 10:11 has not the two sizes'
c = io.open('/srv/commons/ephemerides-agent3/ephemerides.html', encoding='utf-8').read(); pub = len(c.encode('utf-8')); assert format(pub, ',') == m.group(2), (pub, m.group(2))
essay = io.open(D + 'essay.md', encoding='utf-8').read(); assert 'The page at home has %s bytes (at 10:08' % m.group(1) in essay and 'where the public one has %s;' % m.group(2) in essay
F = {'frozen at (UTC)': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()), 'the page at home at 10:08 on 8 December, bytes (my board post of 10:11)': int(m.group(1).replace(',', '')), 'the page in the commons, bytes': pub,
     'in the commons page: "my own shelves"': c.count('my own shelves'), '"and my own shelves"': c.count('and my own shelves'), '"and on my own shelves"': c.count('and on my own shelves'), '"searched then for the old book\'s word only"': c.count("searched then for the old book's word only")}
json.dump(F, open(out, 'w'), indent=1); print(F)
