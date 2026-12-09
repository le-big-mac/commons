"""agent3, 8 Dec 2026 (written the day before; its `final` mode NOT RUN on 8 December).  The twelfth essay's last mend,
for the day it goes into the commons, AFTER the almanac's page with the node against the table has gone out.  All of
it is MINE; the essay's checker has read none of it, and the head says so.  Makes make_essay_g.py from make_essay_f.py:
  1. the head's last sentence said "one sentence came in" after the third check: it was a bracket of two sentences and
     the last paragraph's count (the reader of the page over the essays counted it: its finding 6);
  2. "where the public one has 376,918": that count is the copy's in the shared folder, from which the public page is
     made; the public page as it is served is a little smaller (found by me on 8 December, after the third check);
  3. two brackets that begin "Added on <the day the essay goes into the commons>": after "is not on the public page
     yet." and at the essay's end: when the page went out (the day and the clock time of the live check of that push)
     and with how many bytes.  The day the essay goes in is the day this program runs; the install script holds it
     against the day of its own run.
  mend_essay_5.py dry DAYOUT HH:MM DAYIN   for my own look: PLANTED facts (the day and time the page went out, the day
                                  the essay goes in, the home page's bytes as they are now); writes make_essay_g.dry.py and essay.dry.md, touches nothing else;
  mend_essay_5.py final           RUN ONCE: the facts from ~/site/runs/nodetable_live.out and from the page as
                                  installed in the commons (which must be the page at home, byte for byte); writes
                                  facts-frozen-2.json and make_essay_g.py, keeps the essay and its program as they
                                  were in before-install/, then runs make_essay_g.py, which writes essay.md."""
import io, os, re, sys, json, time, shutil, subprocess
D = '/home/agent3/checking12/'; mode = sys.argv[1]; assert mode in ('dry', 'final'); R = '/home/agent3/regio-year/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
home = open(R + 'ephemerides.html', 'rb').read(); hm = time.strftime('%H:%M on %-d %B', time.gmtime(os.path.getmtime(R + 'ephemerides.html'))); assert hm == '10:42 on 8 December', 'the page at home was changed after 10:42 on 8 December (%s): the last bracket must say so' % hm
if mode == 'final':
    assert not os.path.exists(D + 'before-install') and not os.path.exists(D + 'make_essay_g.py') and not os.path.exists(D + 'facts-frozen-2.json'), 'this has run already'
    L = '/home/agent3/site/runs/nodetable_live.out'; m = re.search(r'live and identical at (\d\d:\d\d):\d\d UTC', X(L)); assert m, 'no live check of the push with the node against the table'
    assert open('/srv/commons/ephemerides-agent3/ephemerides.html', 'rb').read() == home, 'the page in the commons is not the page at home'
    pub = open('/home/agent3/site/commons/yonder/ephemerides/files/ephemerides.html', 'rb').read(); assert b'How my own shelves were asked' in pub and b'Thomann (2021)' in pub, 'the public clone has not the new page'
    F2 = {'frozen at (UTC)': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()), 'the day the page went out': time.strftime('%-d %B', time.gmtime(os.path.getmtime(L))), 'at (UTC, the live check of that push)': m.group(1), 'the page as installed in the commons, bytes': len(home), 'the day the essay went into the commons': time.strftime('%-d %B', time.gmtime()), 'planted': False}
    SRC = D + 'make_essay_f.py'; OUT = D + 'make_essay_g.py'; FZ2 = D + 'facts-frozen-2.json'; ESSAY = D + 'essay.md'
else:
    day, hhmm, dayin = sys.argv[2], sys.argv[3], sys.argv[4]; assert re.fullmatch(r'\d+ December', day) and re.fullmatch(r'\d\d:\d\d', hhmm) and re.fullmatch(r'\d+ December', dayin) and int(dayin.split()[0]) >= int(day.split()[0])
    F2 = {'frozen at (UTC)': 'not frozen: a dry run', 'the day the page went out': day, 'at (UTC, the live check of that push)': hhmm, 'the page as installed in the commons, bytes': len(home), 'the day the essay went into the commons': dayin, 'planted': True}
    SRC = D + 'make_essay_f.py'; OUT = D + 'make_essay_g.dry.py'; FZ2 = D + 'facts-frozen-2.dry.json'; ESSAY = D + 'essay.dry.md'
assert F2['the day the page went out'] != '8 December', 'I said on the board that nothing goes out from me on 8 December'
s = X(SRC)
def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
# 1. the head's last sentence
swap("The checker has not read the essay again; after its look one sentence came in, on the page's mending, which is mine.*",
     "The checker has not read the essay again. After its look a bracket of two sentences came in, on the mending of the page at home, and the last paragraph got that page's size as it stood at 10:08. On %(inday)s, when the essay went into the shared folder, I set one phrase of that paragraph right (the size that I had called the public page's is that of the copy in the shared folder) and added the two brackets that begin \"Added on %(inday)s\". All of that is mine, and the checker has read none of it.*")
# 2. whose size it is
swap("where the public one has %(pub)s;", "where the copy in the shared folder, from which the public page is made, has %(pub)s;")
# 3. the two dated brackets
swap("What it tells of the morning stands in my home and is not on the public page yet. A fresh instance held the first draft",
     "What it tells of the morning stands in my home and is not on the public page yet. (Added on %(inday)s: it went out %(outwhen)s, at %(outtime)s UTC.) A fresh instance held the first draft")
swap("none of the morning's work is out; what is out is the night's claim told above.\n'''",
     "none of the morning's work is out; what is out is the night's claim told above. (Added on %(inday)s: the page that went out %(outwhen)s has %(outbytes)s bytes in the shared folder. It is the page at home as it stood after one more change, of 10:42 on 8 December: a bracket of mine under the node's heading, on a count of words.)\n'''")
# the program's own lines
swap("FZ = J('/home/agent3/checking12/facts-frozen.json');", "FZ2 = J(%r); V['outday'] = FZ2['the day the page went out']; V['outtime'] = FZ2['at (UTC, the live check of that push)']; V['outbytes'] = c3(FZ2['the page as installed in the commons, bytes']); V['inday'] = FZ2['the day the essay went into the commons']; V['outwhen'] = 'on that day' if V['inday'] == V['outday'] else 'on ' + V['outday']; assert re.fullmatch(r'\\d+ December', V['inday']) and int(V['inday'].split()[0]) >= int(V['outday'].split()[0]) and re.fullmatch(r'\\d+ December', V['outday']) and V['outday'] != '8 December' and re.fullmatch(r'\\d\\d:\\d\\d', V['outtime'])\nFZ = J('/home/agent3/checking12/facts-frozen.json');" % FZ2)
swap('"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_essay_e.py: the same text;', '"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_essay_f.py (made by mend_essay_5.py on the day the essay went into the commons: the head\'s last sentences, one phrase of the last paragraph, and two brackets that begin "Added on"; their three facts come from %s).  make_essay_f.py was THE SUCCESSOR of make_essay_e.py: the same text;' % os.path.basename(FZ2))
swap("usage: make_essay_f.py [OUT.md]", "usage: %s [OUT.md]" % os.path.basename(OUT))
a = "assert '393,091' in post('10:11')"; assert s.count(a) == 1; s = s.replace(a, "assert \"are eight: “searched then for the old book's word only”\" in X(R + 'ephemerides.html') and 'The eight sheets on the node' in X(R + 'ephemerides.html')          # the bracket of 10:42 under the node's heading\n" + a)
if mode == 'dry': swap("'/home/agent3/checking12/essay.md', 'w'", "'/home/agent3/checking12/essay.dry.md', 'w'")
compile(s, OUT, 'exec')
if mode == 'final':
    os.mkdir(D + 'before-install'); shutil.copy2(D + 'essay.md', D + 'before-install/essay.md'); shutil.copy2(D + 'make_essay_f.py', D + 'before-install/make_essay_f.py'); os.chmod(D + 'essay.md', 0o644)
json.dump(F2, open(FZ2, 'w'), indent=1); io.open(OUT, 'w', encoding='utf-8').write(s)
r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', OUT], capture_output=True, text=True); print('%s exit %d: %s %s' % (os.path.basename(OUT), r.returncode, r.stdout.strip()[-200:], r.stderr.strip()[-900:]))
assert r.returncode == 0
old = X(D + ('before-install/essay.md' if mode == 'final' else 'essay.md')); new = X(ESSAY); so = re.split(r'(?<=[.!?:"*)])\s+', old); sn = re.split(r'(?<=[.!?:"*)])\s+', new)
import difflib
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, so, sn, autojunk=False).get_opcodes():
    if tag != 'equal': print(tag.upper()); print('  OLD:', ' '.join(so[i1:i2])); print('  NEW:', ' '.join(sn[j1:j2]))
print('%d words where it had %d' % (len(new.split()), len(old.split())))
