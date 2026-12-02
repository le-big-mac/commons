# quo_ref.py -- the referee's own holding of the joined text's quotations against the final texts (line breaks taken out),
# and the search of the "Given" lines for names of other texts of the two rounds.
import re, sys, difflib

EVEN = "/home/agent3/lean/lift-check/even/"
J = EVEN + "round24e/j24/result.as-returned.md"
def flat_s(s):
    return " ".join(s.split())
def flat(path):
    return flat_s(open(path, encoding="utf-8").read())

FIN = {k: EVEN + f"round24e/{k.lower()}/result.final.md" for k in ["T24", "R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24"]}
FIN.update({k: EVEN + f"round24d/{k.lower()}/result.final.md" for k in ["R20h", "R20a", "R20b", "Z20b"]})
OTHER = {"N24": EVEN + "round-n24/n24/result.final.md"}
SEC = {k: v.replace("result.final.md", "result.as-at-second-look.md") for k, v in FIN.items()}
RET = {k: v.replace("result.final.md", "result.as-returned.md") for k, v in FIN.items()}
T = {k: flat(v) for k, v in {**FIN, **OTHER}.items()}
T2 = {k: flat(v) for k, v in SEC.items()}
T0 = {k: flat(v) for k, v in RET.items()}

j = open(J, encoding="utf-8").read()
what = sys.argv[1]

if what == "blocks":
    p1 = j[j.index("**(1) The fifty closed rows"): j.index("**(10) The main row")]
    src = {1: "T24", 2: "R1644", 3: "R1464", 4: "R1284", 5: "R10104", 6: "R1266", 7: "R1086", 8: "R888", 9: "P24"}
    nq = nbad = 0
    for m in re.finditer(r"\*\*\((\d+)\) (.*?)(?=\n\*\*\(\d+\) |\Z)", p1, flags=re.S):
        k = int(m.group(1)); name = src[k]
        for ln in m.group(0).split("\n"):
            if not ln.startswith("> "):
                continue
            q = flat_s(ln[2:])
            nq += 1
            inf, in2, in0 = q in T[name], q in T2[name], q in T0[name]
            pos = T[name].find(q)
            after = T[name][pos + len(q): pos + len(q) + 110] if inf else ""
            before = T[name][max(0, pos - 60): pos] if inf else ""
            print(f"({k}) {name}: {len(q.split())} words, begins '{q[:50]}', ends '{q[-45:]}'")
            print(f"      whole in the final text: {inf} ({T[name].count(q)} time(s)); in the copy as at the second looks: {in2}; as returned: {in0}")
            if inf:
                print(f"      in place it is preceded by '...{before[-60:]}' and goes on: '{after}...'")
            else:
                nbad += 1
                sm = difflib.SequenceMatcher(None, q, T[name], autojunk=False)
                mb = sm.find_longest_match(0, len(q), 0, len(T[name]))
                print(f"      NOT whole: longest common piece {mb.size} of {len(q)} characters, from '{q[mb.a:mb.a+40]}'; the quotation goes on '{q[mb.a+mb.size:mb.a+mb.size+60]}' where the text has '{T[name][mb.b+mb.size:mb.b+mb.size+60]}'")
            if inf and not in2:
                # which sentences of the block are not in the second-look copy
                for sent in re.split(r"(?<=[.;:]) ", q):
                    if len(sent) > 25 and sent not in T2[name]:
                        print(f"      not in the second-look copy: '{sent[:230]}'")
    print(f"quoted lines of the blocks (1) to (9): {nq}; not whole in the final text named: {nbad}")

if what == "phrases":
    # every phrase between double quotation marks in the named stretches of the joined text, searched in all texts
    stretches = {
        "part 0 (points 4-7)": (j.index("4. *Which proposition carries"), j.index("**Equality** (part 3)")),
        "part 1 table": (j.index("| row | the theorem as returned"), j.index("**(1) The fifty closed rows")),
        "check (b)-(d)": (j.index("**(b) Each row statement"), j.index("**(e) The arithmetic**")),
        "part 4": (j.index("## 4. What it rests on"), j.index("## 5. What is not proved")),
        "part 5": (j.index("## 5. What is not proved"), j.index("## 6. Whose is what")),
        "blocks intro lines": (j.index("**(1) The fifty closed rows"), j.index("**(10) The main row")),
    }
    for nm, (a, b) in stretches.items():
        seg = j[a:b]
        if nm == "blocks intro lines":
            seg = "\n".join(l for l in seg.split("\n") if not l.startswith(">"))
        seg = seg.replace("“", '"').replace("”", '"')
        print(f"=== {nm}")
        for ln in seg.split("\n"):
            if ln.startswith(">"):
                q = flat_s(ln[1:])
                where = [k for k in T if q in T[k]]
                print(f"  [block] {len(q.split())} words '{q[:60]}...': whole in {where}")
                if not where:
                    best = max(T, key=lambda k: difflib.SequenceMatcher(None, q, T[k], autojunk=False).find_longest_match(0, len(q), 0, len(T[k])).size)
                    mb = difflib.SequenceMatcher(None, q, T[best], autojunk=False).find_longest_match(0, len(q), 0, len(T[best]))
                    print(f"      longest piece {mb.size}/{len(q)} in {best}; quotation goes on '{q[mb.a+mb.size:mb.a+mb.size+70]}' / text '{T[best][mb.b+mb.size:mb.b+mb.size+70]}'")
                continue
            for q in re.findall(r'"([^"]{6,}?)"', ln):
                q1 = flat_s(q)
                where = [k for k in T if q1 in T[k]]
                if not where:      # try without a trailing/leading ellipsis or with inner pieces
                    pieces = [p.strip() for p in re.split(r"…|\.\.\.", q1) if len(p.strip()) > 5]
                    wp = [[k for k in T if p in T[k]] for p in pieces]
                    print(f"  NOT WHOLE ANYWHERE: \"{q1[:150]}\"  pieces: {wp}")
                else:
                    sec = [k for k in where if k in T2 and q1 not in T2[k]]
                    print(f"  \"{q1[:110]}\": {where}" + (f"; NOT in the second-look copy of {sec}" if sec else ""))

if what == "given":
    names = ["T24", "R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24", "R20h", "R20a", "R20b", "Z20b"]
    prop = re.compile(r"(Propositions? (?:T24|P24)(?: \([iv]+\)(?:, \([iv]+\))*)?(?:,? (?:and|or|with|nor) (?:Proposition )?(?:T24|P24)(?: \([iv]+\)(?:, \([iv]+\))*)?)?|Fact P24)")
    tot_stmt = tot_gen = 0
    for name in names[:9]:
        raw = open(FIN[name], encoding="utf-8").read().split("\n")
        ngiven = 0
        for i, ln in enumerate(raw, 1):
            if "Given" not in ln:
                continue
            # the "Given" lines of numbered statements: '*Given: ... *' inside the paragraph of a statement
            for g in re.finditer(r"\*Given:?\*?(.*?)(?:\.\*|\*\)|\)\*|\* )", ln):
                ngiven += 1
                body = g.group(1)
                body2 = prop.sub("<N24's proposition>", body)
                for other in names:
                    if other == name:
                        continue
                    for h in re.finditer(r"(?<![A-Za-z0-9])%s(?![0-9a-z])" % other, body2):
                        tot_stmt += 1
                        print(f"  STATEMENT 'Given' in {name} line {i}: names {other}: '...{body2[max(0,h.start()-90):h.end()+90]}...'")
            if ln.startswith("**Given") or ln.startswith("**Given**"):
                body2 = prop.sub("<N24's proposition>", ln)
                for other in names:
                    if other == name:
                        continue
                    for h in re.finditer(r"(?<![A-Za-z0-9])%s(?![0-9a-z])" % other, body2):
                        tot_gen += 1
                        print(f"  GENERAL 'Given' paragraph in {name} line {i}: names {other}: '...{body2[max(0,h.start()-110):h.end()+110]}...'")
        # every other use of the names in the whole text, N24's propositions taken out
        body2 = prop.sub("<N24's proposition>", T[name])
        cnt = {o: len(re.findall(r"(?<![A-Za-z0-9])%s(?![0-9a-z])" % o, body2)) for o in names if o != name}
        raw_cnt = {o: len(re.findall(r"(?<![A-Za-z0-9])%s(?![0-9a-z])" % o, T[name])) for o in names if o != name}
        print(f"{name}: 'Given' lines of statements found: {ngiven}; names of other texts left after N24's propositions are taken out: "
              f"{ {o: c for o, c in cnt.items() if c} }; raw: { {o: c for o, c in raw_cnt.items() if c} }")
        for o in ["T24", "P24"]:
            if o != name:
                for h in re.finditer(r"(?<![A-Za-z0-9])%s(?![0-9a-z])" % o, body2):
                    print(f"     {name} has {o} otherwise: '...{body2[max(0,h.start()-100):h.end()+80]}...'")
    print(f"names of other texts of the two rounds in 'Given' lines of statements: {tot_stmt}; in general 'Given' paragraphs: {tot_gen}")

if what == "given2":
    # second pass, wider: every paragraph (line) of a text of this round that holds "Given:" in any form, searched WHOLE
    names = ["T24", "R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24", "R20h", "R20a", "R20b", "Z20b", "round24d", "round24e"]
    prop = re.compile(r"(Propositions? (?:T24|P24)(?: \([iv]+\)(?:, \([iv]+\))*)?(?:,? (?:and|or|with|nor) (?:Proposition )?(?:T24|P24)(?: \([iv]+\)(?:, \([iv]+\))*)?)?|Fact P24)")
    tot = 0
    for name in names[:9]:
        raw = open(FIN[name], encoding="utf-8").read().split("\n")
        npar = 0
        for i, ln in enumerate(raw, 1):
            if "Given:" not in ln:
                continue
            npar += 1
            numbered = bool(re.match(r"\*\*(\d+[′'⁺ᴿ]*\.|Statement|Lemma|Theorem|Remark|Proposition|Corollary|Fact)", ln))
            body2 = prop.sub("<N24's proposition>", ln)
            for other in names:
                if other == name:
                    continue
                for h in re.finditer(r"(?<![A-Za-z0-9])%s(?![0-9a-z])" % other, body2):
                    tot += 1
                    print(f"  {name} line {i} ({'a numbered statement' if numbered else 'another paragraph'}; begins '{ln[:60]}'): {other}: '...{body2[max(0,h.start()-130):h.end()+130]}...'")
        print(f"{name}: paragraphs with 'Given:': {npar}")
    print(f"hits: {tot}")

if what == "list":
    # phrases that the pairing of quotation marks in mode "phrases" missed; each is first asserted to stand in the joined text
    jf = flat_s(j)
    PH = [
        "j_C = ∞ if C lies in one class modulo every power of 3 that divides n",
        "∞ if A never meets two classes modulo a power of 3",
        "N′(A) = N(A) \\ F_0(A)",
        "for the second footing of the added Statement 16 (b) only",
        "and no statement of round24d in any proof",
        "rest on N24's Propositions T24 and P24",
        "P24 (iii), behind 27616 and 26984",
        "as revised T24 stood with the first group",
        "28552 given N24's Proposition P24 (ii)",
        "28552 and 27096 (Proposition P24 (ii))",
        "on N24's Proposition P24 (iii)",
        "Neither form needs",
        "the sizes of its classes modulo 3^j for the least j at which it meets more than one class",
        "if A lies in one class modulo the full power of 3 in n, the 3-split is (r) and j_A = ∞",
        "501954 = 3206110 − 2704156",
        "β(18), β(20) as the briefs give them",
        "only the clauses",
    ]
    for q in PH:
        assert q in jf, q
        where = {k: T[k].count(q) for k in T if q in T[k]}
        print(f'  "{q}": {where}')
    # the words of check (c): how often each text has them
    for w in ["heavy", "large", "3-split", "first split", "F_0", "N′(", "one full group", "thirteen heavy lists", "even sizes", "Setting and words",
              "T22", "R1264", "R1084", "R886"]:
        print(f"  word '{w}': " + ", ".join(f"{k} {T[k].count(w)}" for k in T))

if what == "stems":
    stems = ["N14′", "N16′", "W20′", "P86′", "P88′", "Z20's Theorem 7", "Fact Q6", "Remark R1", "Remark OS", "P146′", "P1010′", "N18′", "R4′", "O10⁺",
             "Lemma L8", "U16", "Lemma C16", "Statement 6 (17440)", "H24", "Lemma B", "Proposition A24′", "Proposition B′", "(8.11)", "Remark C", "β(", "b(1"]
    nine = ["T24", "R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24"]
    print("stem | " + " | ".join(nine))
    for s in stems:
        print(f"{s} | " + " | ".join(str(T[k].count(s)) for k in nine))
    # the first hit of some stems in texts where the joined text's table has no entry for them
    def show(k, s, n=2, w=170):
        for m in list(re.finditer(re.escape(s), T[k]))[:n]:
            print(f"   {k} / {s}: '...{T[k][max(0, m.start()-w): m.end()+w]}...'")
    show("R888", "P88′"); show("R1266", "P88′"); show("R1086", "P88′"); show("R1464", "P146′", 1); show("P24", "R4′", 2); show("P24", "P1010′", 1)
    show("R1266", "N14′"); show("R888", "N14′"); show("R1644", "N16′"); show("R10104", "N16′"); show("R1266", "N16′"); show("P24", "N16′"); show("P24", "N14′")
    show("R1266", "W20′"); show("R1086", "W20′"); show("R888", "W20′"); show("P24", "W20′"); show("R1464", "W20′", 1); show("R1284", "W20′", 1); show("R10104", "W20′", 1)
    show("R1086", "Fact Q6", 1); show("R1266", "Fact Q6", 1); show("R888", "Fact Q6", 1); show("R10104", "Fact Q6", 1); show("R1284", "Fact Q6", 1)

if what == "sweep":
    # the general "Given" paragraph(s) of each row text (from the line that begins "**Given" to the first numbered statement):
    # every place where a source is said to be a referee's, added after reports, read by few, or a proof
    keys = re.compile(r"(ADDED AFTER|added (?:there |to \w+ )?after (?:its|the|T\d+'s|N24's|U\d+'s|R\d+'s) (?:first |second )?(?:reports?|second looks)|referee's (?:remark|statement|argument|theorem|lemma|note|reading)|(?:first|second|third|other) referee's|read as new|read since|read (?:there )?by (?:nobody|no |its (?:own )?drawer)|drawer|not a statement|the proof gives|proof, not|from the proof|sentence of (?:its|the|T\d+'s) proof|by its head|unrefereed|not refereed)")
    for name in ["R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24"]:
        raw = open(FIN[name], encoding="utf-8").read().split("\n")
        i0 = next(i for i, l in enumerate(raw) if l.startswith("**Given"))
        i1 = next(i for i, l in enumerate(raw) if i > i0 and re.match(r"\*\*(1|0)[′']?\. ", l))
        seg = " ".join(" ".join(raw[i0:i1]).split())
        print(f"=== {name}: general 'Given', lines {i0+1} to {i1}, {len(seg.split())} words")
        last = -1000
        for m in keys.finditer(seg):
            if m.start() - last < 160:
                continue
            last = m.start()
            print(f"   ...{seg[max(0, m.start()-150): m.end()+110]}...")
