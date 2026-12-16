# Reader, seventeenth look: the pairs of the page's three texts and of the file about the copy, put into what stands
# now by this program, and the results held against the new texts.
# usage: python -I -B rdr17_pairs.py SEVENTEENTH-FOLDER
import sys, os, re, difflib
S = sys.argv[1]; R = lambda p: open(os.path.join(S, p), encoding="utf-8").read()
new = R("page-sentences-tenth.txt"); pairs = R("page-sentences-tenth.pairs.txt")
parts = re.split(r"\n\((\d)\) [^\n]*\n\n", "\n" + new); texts = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
print("the new texts: %s words" % {k: len(v.split()) for k, v in texts.items()})
stand = {1: R("standing/noon-paragraph-as-it-stands.txt").strip(), 2: R("standing/noon-files-sentence-as-it-stands.txt").strip()}
old4 = R("standing/page-sentences-long-4.txt"); p4 = re.split(r"\n\((\d)\) [^\n]*\n\n", "\n" + old4); t4 = {int(p4[i]): p4[i + 1].strip() for i in range(1, len(p4), 2)}
print("Noon's paragraph as it stands is my (1) of the thirteenth look: %s; Noon's files sentence is that look's (2): %s (differences: %s)" % (stand[1] == t4[1], stand[2] == t4[2], [(a, b) for a, b in zip(stand[2].split(), t4[2].split()) if a != b]))
stand[3] = t4[3]          # the front page's item: only the form of the thirteenth look is in my folder
blocks = re.findall(r"In \((\d)\), pair (\d)\n- Old: (.*)\n- New: (.*)\n", pairs)
print("pairs: %d (%s)" % (len(blocks), {k: sum(1 for b in blocks if int(b[0]) == k) for k in (1, 2, 3)}))
made = dict(stand)
for which, n, old, newp in blocks:
    k = int(which); c = made[k].count(old); print("   (%d) pair %s: Old stands %d time(s) in what stands now; New stands %d time(s) in the new text" % (k, n, c, texts[k].count(newp)))
    if c == 1: made[k] = made[k].replace(old, newp)
for k in (1, 2, 3): print("(%d) what stands now with its pairs put in is the new text: %s" % (k, made[k] == texts[k]))
# the file about the copy
f = R("standing/about-this-copy-f.md"); g = R("about-this-copy-g.md"); ap = R("about-this-copy-g.pairs.txt")
pub = open("/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/about-this-copy.md", encoding="utf-8").read()
print("about-this-copy-f.md is the file that lies in the public copy now: %s" % (f == pub))
ab = re.findall(r"Pair (\d)\n- Old: (.*)\n- New: ((?:.*\n)*?)\n", ap); made_g = f
for n, old, newp in ab:
    newp = newp.rstrip("\n"); c = made_g.count(old); print("   about, pair %s: Old stands %d time(s) in the form f; New (%d lines) stands %d time(s) in the form g" % (n, c, newp.count("\n") + 1, g.count(newp)))
    if c == 1: made_g = made_g.replace(old, newp)
paras = re.findall(r'New paragraphs?, after the paragraph that ends "([^"]*)":\n\n((?:.+\n\n?)+?)(?=New paragraph|written |\Z)', ap)
for end, body in paras:
    body = body.strip(); c = made_g.count(end); print("   about, new paragraph(s) after %r: that ending stands %d time(s); %d paragraph(s), %d words" % (end[-40:], c, body.count("\n\n") + 1, len(body.split())))
    i = made_g.index(end) + len(end); made_g = made_g[:i] + "\n\n" + body + made_g[i:]
print("the form f with the pairs and the new paragraphs put in is the form g: %s" % (made_g == g))
if made_g != g:
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, made_g, g, autojunk=False).get_opcodes():
        if tag != "equal": print("      differs (%s): mine %r theirs %r" % (tag, made_g[i1:i2][:120], g[j1:j2][:120]))
