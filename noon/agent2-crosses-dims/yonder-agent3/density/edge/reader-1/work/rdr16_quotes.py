# Reader, sixteenth look: every quotation in the new sentences on print (note-tenth-5.md) and in the new section of the
# record of the search, against the machine-read text of the working paper's scan (read as data; white space made
# one blank).  Prints the quoted words (they are the text's own) and facts, no other stretch of the fetched text.
# usage: python -I -B rdr16_quotes.py SIXTEENTH-FOLDER FIFTEENTH-FOLDER
import sys, os, re, html
S, F = sys.argv[1], sys.argv[2]; R = lambda p: open(p, encoding="utf-8", errors="replace").read()
note = R(os.path.join(S, "note-tenth-5.md")); rec = R(os.path.join(S, "long/search-in-print-tenth.md")); raw = R(os.path.join(S, "records/working-paper-scan-text.txt"))
paper = re.sub(r"\s+", " ", raw); dehy = re.sub(r"(\w)- (\w)", r"\1\2", paper)
print("the scan's text: %d words; 'ahead' %d time(s), 'extrapol' %d time(s) (any case)" % (len(raw.split()), paper.lower().count("ahead"), paper.lower().count("extrapol")))
item = note[note.index("The journal paper I have not read"):note.index("\n- A reading by anyone but me.")]
new = rec[rec.index("## Later the same evening"):]
def quotes(t): return re.findall(r'"([^"]+)"', t)
for name, t in (("THE TEXT (the sentences on print from 'The journal paper I have not read')", item), ("THE RECORD's new section", new)):
    print(name + ": %d words, %d quoted stretches" % (len(t.split()), len(quotes(t))))
    for q in quotes(t):
        a = paper.count(q); b = dehy.count(q); ci = paper.lower().count(q.lower())
        how = "word for word" if a else ("word for word once a hyphen at a line's end is closed" if b else ("the words, in other capitals" if ci else "NOT IN THE SCAN'S TEXT"))
        caps = [w for w in q.split()[1:] if w[:1].isupper() and w.lower() in ("infinitely", "interior", "important", "its", "is", "in", "institute")]
        print("   %-62s %s%s" % ('"' + q[:58] + ('..."' if len(q) > 58 else '"'), how, ("; a capital that the machine may have made: %s" % caps) if caps else ""))
# the title page
for q in ("WORKING PAPER ALFRED P. SLOAN SCHOOL OF MANAGEMENT", "The BOXSTEP Method for Large Scale Optimization", "660-73", "June 1973", "(Revised December 1973)", "W. W. Hogan*, R. E. Marsten**, and J. W. Blankenship***", "*Federal Energy Office", "**Sloan School of Management, M.I.T.", "***Instltute for Defense Analyses", "***Institute for Defense Analyses", "660-73A"):
    print("title page: %-58r in the scan's text %d time(s)" % (q, paper.count(q)))
k = paper.index("The BOXSTEP Method for"); print("the title page's lines as the scan has them (the first title to the names): %r" % [l.strip() for l in raw[raw.index("The  BOXSTEP  Method  for"):raw.index("W.  W.  Hogan*")].split("\n") if l.strip()])
# words of the paper that bear on what the text says of it, each a short stretch that I quote in the report
for q in ("we may choose the initial J and K to include any constraints generated in earlier boxes", "a number of alternatives are available for determining the next position of the box", "Moving the center of the box from y to y is the simplest possible tactic",
          "the best performance was obtained by solving each local problem from scratch", "Thus constraints from previous local prob- lems were not saved", "A line search, as indicated in section 2, was performed between successive boxes",
          "saving cuts paid off but the line search did not", "The second innovation was to use a non-cubical box", "the best performance was obtained by saving old cuts and omitting the line search", "Up to 50 cuts were retained and no line search was used",
          "Step 2a; Choose an initial J and K.", "by changing the size and shape of the box at each step", "each slack variable has zero cost while each surplus variable is assigned the positive cost"):
    print("in the scan's text %d time(s): %r" % (paper.count(q), q))
# where the sections begin, by the page numbers the scan carries
pages = [(m.start(), m.group(1)) for m in re.finditer(r"\n\s*[-■](\d+)-\s*\n", raw)]
def page_of(q):
    i = raw.find(q); return max([int(p) for pos, p in pages if pos <= i] or [1]) if i >= 0 else None
for q in ("4.  Application:  Dantzig-Wolfe", "For  this  type  of  problem  the  best  performance", "of  the  BOXSTEP  method,  then,  Dantzlg-Wolfe", "The  test  problem  that  we  have  used", "5.   Application:   Benders", "8.   Conclusion", "The  second  innovation"):
    print("page %s of the typescript: %r" % (page_of(q), q[:50]))
# the page as it came against the text taken out of it
pg = R(os.path.join(S, "records/working-paper-scan-page.html")); t = re.search(r"<title[^>]*>(.*?)</title>", pg, re.S | re.I); pre = re.search(r"<pre[^>]*>(.*?)</pre>", pg, re.S | re.I)
print("the page's title: %r; 'Full text of' on it %d time(s); a <pre> block: %s" % (html.unescape(re.sub(r"\s+", " ", t.group(1))).strip() if t else None, pg.count("Full text of"), bool(pre)))
if pre:
    body = html.unescape(re.sub(r"<[^>]+>", "", pre.group(1)))
    print("   the <pre> block has %d words; with white space made one blank it is the text file: %s; byte for byte (ends stripped): %s" % (len(body.split()), re.sub(r"\s+", " ", body).strip() == paper.strip(), body.strip() == raw.strip()))
wp = R(os.path.join(F, "records/working-paper-record.html")); vis = re.sub(r"\s+", " ", html.unescape(re.sub(r"(?s)<[^>]+>", " ", wp)))
print("the repository's record page of the fifteenth look: 'boxstepmethodfor00hoga.pdf' %d time(s); '660-73A' %d time(s); '660-73' %d time(s)" % (vis.count("boxstepmethodfor00hoga.pdf"), vis.count("660-73A"), vis.count("660-73")))
