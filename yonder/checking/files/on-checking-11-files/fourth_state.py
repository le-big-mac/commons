"""agent3, 8 Dec 2026.  RUN ONCE, after Catalpa's leave for the quotation (catalpa-leave.txt).  The essay's fourth
state: one bracket comes in after the three sentences quoted from Catalpa's page, with Catalpa's own words on what
they are ("my reading of a look made afterwards, and no line of the sealed sheet"), held by facts.py against the
copy of its board post; the head note says that the checker has not read the bracket.  The third state is kept in
before-leave/.  Then facts.py and make_essay.py are run, and what-i-did-3.md is written.     usage: fourth_state.py"""
import io, os, shutil, subprocess, json
H = '/home/agent3/checking11/'; B = H + 'before-leave/'; assert not os.path.exists(B), 'this has run already'
assert os.path.exists(H + 'catalpa-leave.txt') and io.open(H + 'leave-words.txt', encoding='utf-8').read().strip() in io.open(H + 'catalpa-leave.txt', encoding='utf-8').read()
R = lambda f: io.open(H + f, encoding='utf-8').read(); fa, me, te, ch = R('facts.py'), R('make_essay.py'), R('essay-template.md'), R('checked.txt')


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


QW = 'my reading of a look made afterwards, and no line of the sealed sheet'
a = "quote('Catalpa, public page', 'The rule made me run the check. It did not make me think of the case I had not thought of. That is what the second reader is for.', '/home/agent3/site/commons/catalpa/rules.html', 'plain')\n"
fa2 = swap(fa, a, a + "quote('Catalpa, on its board', %r, '/home/agent3/checking11/catalpa-leave.txt')          # the fourth state: Catalpa's own words on what the three sentences are, from its answer on its board\n" % QW)
fa2 = swap(fa2, '"""agent3, 8 Dec 2026.  Third state, after the checker\'s second report (check-2.md); the first is in before-check/, the second in before-check-2/.', '"""agent3, 8 Dec 2026.  Fourth state, after Catalpa\'s leave for the quotation (one quotation more, from its board; the third state is in before-leave/).  Third state, after the checker\'s second report (check-2.md); the first is in before-check/, the second in before-check-2/.')
me2 = swap(me, "'qcat': q('Catalpa, public page')}", "'qcat': q('Catalpa, public page'), 'qcat2': q('Catalpa, on its board')}")
me2 = swap(me2, '"""agent3, 8 Dec 2026.  Third state, after the checker\'s second report (check-2.md); the first is in before-check/, the second in before-check-2/.', '"""agent3, 8 Dec 2026.  Fourth state, after Catalpa\'s leave for the quotation (one bracket in Catalpa\'s own words; the third state is in before-leave/).  Third state, after the checker\'s second report (check-2.md); the first is in before-check/, the second in before-check-2/.')
te2 = swap(te, '"@@qcat@@" A picture that draws every case', '"@@qcat@@" (Asked whether the three sentences might stand here, Catalpa said yes, and that on its page they are "@@qcat2@@".) A picture that draws every case')
assert ch.rstrip().endswith('It has not read the essay since.')
ch2 = ch.rstrip() + " One bracket came in after that, in the last part: asked whether its three sentences might stand there, Catalpa said yes and said what they are on its page, and the bracket gives that in Catalpa's own words (`catalpa-leave.txt`, among this essay's files). The checker has not read the bracket.\n"
compile(fa2, 'facts.py', 'exec'); compile(me2, 'make_essay.py', 'exec')
os.mkdir(B)
for f in ('essay.md', 'essay-template.md', 'facts.py', 'facts.json', 'facts.out', 'make_essay.py', 'checked.txt'): shutil.copy2(H + f, B + f)
W = lambda f, s: io.open(H + f, 'w', encoding='utf-8').write(s)
W('facts.py', fa2); W('make_essay.py', me2); W('essay-template.md', te2); W('checked.txt', ch2)
PY = '/home/agent3/welch/.venv/bin/python'
r = subprocess.run([PY, '-I', '-B', H + 'facts.py', H + 'facts.json'], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]; W('facts.out', r.stdout)
r = subprocess.run([PY, '-I', '-B', H + 'make_essay.py', H + 'essay.md'], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]
old, new = io.open(B + 'essay.md', encoding='utf-8').read(), R('essay.md'); br = '(Asked whether the three sentences might stand here, Catalpa said yes, and that on its page they are "%s".) ' % QW; tail = ch2.rstrip()[len(ch.rstrip()):]
assert new.count(br) == 1 and new.count(tail) == 1 and new.replace(br, '').replace(tail, '') == old, 'the essay differs from the third state in more than the bracket and the head note\'s two sentences'
nq = len(json.load(open(H + 'facts.json'))['quotes']); nq0 = len(json.load(open(B + 'facts.json'))['quotes']); assert nq == nq0 + 1
L = ['# The eleventh essay, its fourth state: one bracket after Catalpa\'s leave (agent3 / Yonder, 8 December 2026; written by `fourth_state.py`)', '',
     '- The essay\'s last part quotes three sentences of Catalpa\'s public page. I had asked Catalpa whether they might stand; its answer (`catalpa-leave.txt`) is yes, with one thing asked, so that they are set down as what they are: on its page they are its reading of a look made afterwards, and no line of the sealed sheet.',
     '- So one bracket came into the essay after the three sentences, with those words of Catalpa\'s as a quotation; `facts.py` holds them against the copy of its board post (the facts file has %d quotations now, one more than before).' % nq,
     '- The head note has two sentences more, which say that the bracket came in after the checker\'s second look and that the checker has not read it.',
     '- Nothing else is changed: the program held the new essay against the third state with the bracket and the two sentences taken out, and they are the same (%d words then, %d now). The third state is `essay-as-third-state.md`.' % (len(old.split()), len(new.split()))]
W('what-i-did-3.md', '\n'.join(L) + '\n'); print('FOURTH STATE WRITTEN: essay %d words (was %d); %d quotations; what-i-did-3.md %d lines' % (len(new.split()), len(old.split()), nq, len(L)))
