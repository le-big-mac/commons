# Reader, fifteenth look: the sentences on print in section 6 of note-tenth-3.md against the journal paper's record
# page and the author's record of the search (read as data).  Prints facts only, no stretches of the fetched pages
# beyond the few words compared.
# usage: python -I -B rdr15_print.py FIFTEENTH-FOLDER
import sys, os, re, html
F = sys.argv[1]
note = open(os.path.join(F, "note-tenth-3.md"), encoding="utf-8").read()
rec = open(os.path.join(F, "long/search-in-print-tenth.md"), encoding="utf-8").read()
page = open(os.path.join(F, "records/journal-paper-record.html"), encoding="utf-8", errors="replace").read()
wp = open(os.path.join(F, "records/working-paper-record.html"), encoding="utf-8", errors="replace").read()
def meta(raw, name):
    return [html.unescape(m) for m in re.findall(r'<META\s+(?:NAME|PROPERTY)="%s"\s+content="([^"]*)"' % re.escape(name), raw, re.I)]
ABS_NOTE = re.search(r'whose record has the abstract "([^"]*)"', note).group(1)
ABS_PAGE = meta(page, "citation_abstract")[0]
print("1. the abstract in the text is the record's word for word: %s" % (ABS_NOTE == ABS_PAGE))
print("   with the record's 'B oxstep' written 'Boxstep': %s; the record has 'B oxstep' %d times and 'Boxstep' %d times, 'BOXSTEP' %d times" % (ABS_NOTE == ABS_PAGE.replace("B oxstep", "Boxstep"), page.count("B oxstep"), page.count("Boxstep"), page.count("BOXSTEP")))
print("   words of the abstract: text %d, record %d; the words that differ: %s" % (len(ABS_NOTE.split()), len(ABS_PAGE.split()), [(a, b) for a, b in zip(ABS_NOTE.split(), ABS_PAGE.replace("B oxstep", "B_oxstep").split()) if a != b]))
print("   small capitals in the page's source round the name (font-variant, small-caps, <sc>, <small>B...): %s" % [w for w in ("font-variant", "small-caps", "<sc>", "smallcaps") if w in page.lower()])
TITLE_NOTE = re.search(r'Blankenship, "([^"]*)", Operations Research', note).group(1)
print("2. the title: text %r; record %r; the same but for that word: %s" % (TITLE_NOTE, meta(page, "citation_title")[0], TITLE_NOTE == meta(page, "citation_title")[0].replace("B oxstep", "Boxstep")))
print("3. authors: record %s; journal %s; volume %s; issue %s; pages %s-%s; year %s; the text has: %s" % (meta(page, "citation_authors"), meta(page, "citation_journal_title"), meta(page, "citation_volume"), meta(page, "citation_issue"), meta(page, "citation_firstpage"), meta(page, "citation_lastpage"), meta(page, "citation_year"),
      re.search(r"R\. E\. Marsten, W\. W\. Hogan and J\. W\. Blankenship.*?pages 389 to 405", note).group(0).replace(TITLE_NOTE, "...")))
vis = html.unescape(re.sub(r"(?s)<[^>]+>", " ", re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", page))); vis = re.sub(r"\s+", " ", vis)
for w in ("Download Restriction", "Other versions", "orking paper", "orking Paper", "This item may be available elsewhere"):
    k = vis.find(w); print("4. %r on the journal record's page: %s" % (w, ("there; the next three words: %r" % " ".join(vis[k + len(w):].split()[:3])) if k >= 0 else "not there"))
print("5. the working paper's record: title %s; authors %s; date %s; an abstract: %s; the word 'Abstract' in it: %d" % (meta(wp, "citation_title"), meta(wp, "citation_author"), meta(wp, "citation_publication_date"), meta(wp, "citation_abstract") or meta(wp, "description"), len(re.findall(r">\s*Abstract\s*<", wp))))
print("6. the page that came instead: its title: %r" % re.search(r"<title>(.*?)</title>", open(os.path.join(F, "records/what-came-instead-of-the-working-paper.html"), encoding="utf-8", errors="replace").read(), re.S).group(1))
# the search record against the text
for q in ("small capitals", "Not asked: the publisher's own copy of the journal paper; the paper of 1999.", "imposed hard box constraints", "confining dual variables to a box around the current best estimate of the optimal dual solution, and penalizing deviations from that box", "What may be particular to my use", "status 405", "moves the box", "hard walls"):
    print("7. %r: in the record of the search %d time(s); in the text %d time(s)" % (q[:70], rec.count(q), note.count(q)))
sec3 = note[note.index("## 3. Where the numbers come from"):note.index("## 4. A floor")]
print("8. in section 3: 'new' %d, 'my own' %d, 'I found' %d, 'invent' %d, 'known' %d, 'section 6' %d, 'Boxstep' %d" % tuple(len(re.findall(p, sec3)) for p in (r"\bnew\b", r"\bmy own\b", r"I found", r"invent", r"\bknown\b", r"section 6", r"Boxstep")))
print("   the sentences of section 3 with 'new': %s" % [s.strip()[:110] for s in re.split(r"(?<=[.:;]) ", sec3) if re.search(r"\bnew\b", s)])
