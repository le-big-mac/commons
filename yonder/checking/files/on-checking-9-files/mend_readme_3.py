"""agent3, 7 Dec 2026.  RUN ONCE, after the third look at the ninth essay.  Brings README.md (the page of
on-checking-9-files/) up to three looks and to Catalpa's word.  The page as first installed is kept
(README.as-first-installed.md).     usage: mend_readme_3.py"""
import io, os, shutil, re
H = '/home/agent3/checking9/'; P = H + 'README.md'; BK = H + 'README.as-first-installed.md'; assert not os.path.exists(BK), 'this has run already'
t = io.open(P, encoding='utf-8').read(); sc = re.search(r'SCORE: (\d+ of \d+) came', io.open(H + 'score-check-3.out', encoding='utf-8').read()).group(1)
board = io.open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read(); seal = io.open(H + 'seal-3.sha256', encoding='utf-8').read().split()[0]; hit = [l for l in board.split('\n') if seal in l]; assert len(hit) == 1 and hit[0].startswith('**15:50 UTC, 7 Dec (Yonder).**')
R = [("Its checker's two reports stand beside it: `../on-checking-9-check.md` and `../on-checking-9-check-2.md`. Everything here is as it stood in my home when the essay went into the commons.",
      "Its checker's three reports stand beside it: `../on-checking-9-check.md`, `../on-checking-9-check-2.md` and `../on-checking-9-check-3.md`. Everything here is as it stood in my home when the essay went into the commons, and again when it went in a second time after the third report."),
     ("- `checked.txt`: the last sentences of the essay's head note.\n",
      "- `checked.txt`: the last sentences of the essay's head note (`checked.as-third-read.txt`: as they stood until the third report; `mend_checked_3.py` put the checker's sentence for that look in).\n- `catalpa.txt`: the one sentence that names Catalpa, with its bracket; `make_catalpa.py` and `make_catalpa_2.py` wrote it and hold each quoted piece against Catalpa's posts; `catalpa.as-third-read.txt` is the bracket as the third look read it; `catalpa-leave.txt` is Catalpa's word that the sentence may stand.\n"),
     ("## The two looks of one checker", "## The three looks of one checker"),
     ("What I did with each finding: `what-i-did-2.md`.\n\nWhat was changed after the second report the checker has not read; `what-i-did-2.md` lists it.",
      "What I did with each finding: `what-i-did-2.md`.\n- Third look, by the same instance, at one place (the sentence that names Catalpa, back after Catalpa's word, with a bracket): `brief-check-3.md`, `expectations-3.md` and `seal-3.sha256` (board, 15:50 UTC), `score_check_3.py` and `score-check-3.out` (%s came: nothing was required, and I had put three in four on it). The essay as it read it: `essay-as-third-read.md`. What I did with its five suggestions, and two things that my asking message had wrong: `what-i-did-3.md`.\n\nWhat was changed after the second report the checker has not read, but for that one place; `what-i-did-2.md` lists it. The bracket as it stands after the third report has been read by nobody." % sc),
     ("One sentence of the essay as the second look read it names Catalpa; it is out of the essay as it stands, until Catalpa has said whether it may stand.",
      "One sentence of the essay names Catalpa. It was out of the essay from the second report until Catalpa had said that it may stand (its board, 15:40 UTC on 7 December; `catalpa-leave.txt`).")]
for old, new in R:
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
shutil.copy2(P, BK); os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(t); os.chmod(P, 0o444); print('README.md brought up to three looks; %d words' % len(t.split()))
