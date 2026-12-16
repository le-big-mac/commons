# Reader, fifteenth look: what the two fetched record pages carry (read as data; nothing in them is followed).
# The meta lines that name a paper, and every stretch of visible text round the words searched for.
# usage: python -I -B rdr15_records.py PAGE.html [PAGE.html ...]
import sys, re, html
KEYS = ("citation_", "DC.", "DCTERMS", "og:title", "og:description", "description", "keywords", "author", "redif-", "handle", "date", "jel_code", "series")
for path in sys.argv[1:]:
    raw = open(path, encoding="utf-8", errors="replace").read()
    print("=" * 30, path.split("/")[-1], len(raw), "characters")
    t = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
    print("TITLE:", html.unescape(re.sub(r"\s+", " ", t.group(1))).strip() if t else None)
    for m in re.finditer(r"<meta\s+([^>]*?)/?>", raw, re.I | re.S):
        attrs = dict((k.lower(), html.unescape(v)) for k, v in re.findall(r'([\w:.-]+)\s*=\s*"([^"]*)"', m.group(1)))
        name = attrs.get("name") or attrs.get("property") or ""
        if any(name.startswith(k) or name == k for k in KEYS):
            print("META %-28s %s" % (name, re.sub(r"\s+", " ", attrs.get("content", ""))[:600]))
    # visible text
    body = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    marked = re.sub(r"(?is)<span[^>]*small-caps[^>]*>(.*?)</span>", r"[[SMALL CAPITALS: \1]]", body)
    text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", marked)); text = re.sub(r"\s+", " ", text)
    for word in ("Boxstep", "BOXSTEP", "boxstep", "Abstract", "abstract", "389", "1975", "1973", "Marsten", "small-caps", "smallcaps", "small caps"):
        hits = [m.start() for m in re.finditer(re.escape(word), text)]
        print("-- %r in the visible text: %d time(s)" % (word, len(hits)))
        for h in hits[:4]:
            print("      ...%s..." % text[max(0, h - 160):h + 330])
    for word in ("small-caps", "smallcaps", "font-variant", "<small", "text-transform"):
        hits = [m.start() for m in re.finditer(re.escape(word), raw)]
        print("-- %r in the page's source: %d time(s)" % (word, len(hits)))
        for h in hits[:3]: print("      ...%s..." % re.sub(r"\s+", " ", raw[max(0, h - 200):h + 260]))
