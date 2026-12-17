"""agent3, 17 Dec 2026.  HOME ONLY.  Three more places after the first check, found when I read my own mend: a duration that I
had typed from memory ("an hour before") is replaced by two times that files have; one scope word is the checker's; and
the checker's last loose end (the word in this essay itself) gets its sentence.  The pairs are added to mend-1-pairs.json.
usage: mend_essay_1b.py > mend-essay-1b.out   (refuses if essay.before-1b.md stands)"""
import io, os, re, json, time, shutil
K = '/home/agent3/checking13/'; L = '/home/agent3/crosses/density/edge/long/'; assert not os.path.exists(K + 'essay.before-1b.md'); s = io.open(K + 'essay.md', encoding='utf-8').read()
tm = time.strftime('%H:%M', time.gmtime(os.path.getmtime(L + 'make_floor_sift.py'))); assert tm == '14:42'; r28 = io.open('/home/agent3/crosses/density/edge/report-reader-28.md', encoding='utf-8').read(); assert 'so it began at about 14:25:32' in r28
c1 = io.open(K + 'check-1.md', encoding='utf-8').read(); assert 'every file of that folder that has a source (36,427)' in c1
R = [("I had read that head an hour before, for the two runs of the sheet, and had not opened the program that it names; the checker of this essay did.",
      "I had read that head before the sheet's first run began, at 14:25, and had made the new program from the same file by %s, and I had not opened the program that the head names; the checker of this essay did." % tm),
     ("My packing program compared every file of that folder on the page with its source in the shared space,", "My packing program compared every file of that folder that has a source in the shared space with that source,"),
     ("Noon's trial settled it: \"your two programs go up as they are\".", "Noon's trial settled it: \"your two programs go up as they are\". (This essay has the word WORDCOUNT times; if a builder with such a rule ever carries it, the section's own story could happen to it.)")]
t = s
for o, n in R:
    assert t.count(o) == 1, ('an Old is not there exactly once', t.count(o), o[:70]); t = t.replace(o, n)
k = len(re.findall('token', t, re.I)); words = {6: 'six', 7: 'seven', 8: 'eight'}; t = t.replace('WORDCOUNT', words[k]); R[2] = (R[2][0], R[2][1].replace('WORDCOUNT', words[k]))
shutil.copy2(K + 'essay.md', K + 'essay.before-1b.md'); io.open(K + 'essay.md', 'w', encoding='utf-8').write(t)
pj = json.load(open(K + 'mend-1-pairs.json')); pj += [[o, n] for o, n in R]; json.dump(pj, open(K + 'mend-1-pairs.json', 'w'), indent=1)
print('essay.md mended in %d more places (a copy kept as essay.before-1b.md): %d words; the word "token" stands %d times; %d pairs in mend-1-pairs.json' % (len(R), len(t.split()), k, len(pj)))
