# Referee j22b, item 6 (check (d)): which text of round22 is given a statement of which other text of the round.
# My own program, over the ten final texts.  For each text:
#   (1) every "Given" stretch: from the word "Given" (as "*Given", "**Given", "Given:") to the end of its italic
#       stretch (a lone "*" that closes it), or for the list "**Given** (by name and place ...)" of the setting to the
#       line of statement 1;  every hit of one of the ten role stems in it is printed with its surroundings;
#   (2) the same for the rest of every line that begins a numbered statement;
#   (3) counts of every stem anywhere in the text, with and without a statement word before it;
#   (4) every hit of "round22/" or "this round" in a Given stretch.
import re, sys

EVEN = "/home/agent3/lean/lift-check/even/"
ROLES = ["t22", "r18a", "r18b", "w18", "u20", "r1444", "r1264", "r1084", "r1066", "r886"]
STEM = {r: r.upper() if r not in ("r18a", "r18b") else "R18" + r[-1] for r in ROLES}
WORDS = ("Lemma", "Lemmas", "Theorem", "Theorems", "Remark", "Remarks", "Statement", "Statements", "Fact", "Facts",
         "Proposition", "Propositions", "Corollary", "Corollaries", "and", "or")
SEVEN = ["t22", "r18a", "r1444", "r1264", "r1084", "r1066", "r886"]


def lines_of(role):
    return open(EVEN + "round22/%s/result.final.md" % role, encoding="utf-8").read().split("\n")


def given_stretches(line):
    """the stretches of a line that begin at 'Given' and end at the lone '*' closing the italics (or at the line's end)"""
    out = []
    for m in re.finditer(r"\*+Given\b|\bGiven:", line):
        start = m.start()
        k = m.end()
        end = len(line)
        # a lone * (not part of **) after the start
        for mm in re.finditer(r"(?<!\*)\*(?!\*)", line[k:]):
            end = k + mm.start()
            break
        out.append((start, end))
    return out


def stem_hits(text, own):
    hits = []
    for r in ROLES:
        s = STEM[r]
        for m in re.finditer(r"(?<![A-Za-z0-9])" + re.escape(s) + r"(?![0-9a-z])", text):
            before = text[max(0, m.start() - 30):m.start()].split()
            prev = before[-1] if before else ""
            named = prev.strip("(,;:") in WORDS[:14]
            # also "Lemmas U20, V20": a list after a statement word
            listed = bool(re.search(r"(Lemmas|Theorems|Remarks|Statements|Facts)\s+([A-Za-z0-9′″‴⁺]+( \([a-z]+\))*(, | and ))+$",
                                    text[max(0, m.start() - 80):m.start()]))
            hits.append((r, m.start(), named or listed, text[max(0, m.start() - 70):m.end() + 70]))
    return hits


matrix = {}       # (text, other) -> hits in Given stretches that are NOT a statement's name
print("=== (1) hits of the ten stems in the 'Given' stretches of each of the ten final texts")
for role in ROLES:
    L = lines_of(role)
    nst = 0
    ngiven = 0
    for i, line in enumerate(L):
        isstmt = bool(re.match(r"\*\*\d+\. ", line))
        if isstmt:
            nst += 1
        for a, b in given_stretches(line):
            ngiven += 1
            st = line[a:b]
            for r, pos, named, ctx in stem_hits(st, role):
                tag = "name of a statement" if named else "TEXT/ROLE"
                if r == role and not named:
                    tag = "own role"
                if not named and r != role:
                    matrix[(role, r)] = matrix.get((role, r), 0) + 1
                print("  %-6s line %3d %s [%s] %s: …%s…" % (role, i + 1, "(numbered statement)" if isstmt else "(other line)", STEM[r], tag, ctx))
            for m in re.finditer(r"round22/|this round|of the round", st):
                print("  %-6s line %3d 'Given' stretch has '%s': …%s…" % (role, i + 1, m.group(0), st[max(0, m.start() - 100):m.end() + 100]))
    print("  -- %s: %d numbered statements, %d 'Given' stretches searched" % (role, nst, ngiven))

print()
print("=== matrix: text -> other text of the round named in a 'Given' stretch NOT as a statement's name (count)")
for role in ROLES:
    row = {r: matrix.get((role, r), 0) for r in ROLES if r != role}
    print("  %-6s %s" % (role, {STEM[r]: c for r, c in row.items() if c}))

print()
print("=== (2) hits outside the 'Given' stretches, in lines that begin a numbered statement (the seven texts)")
for role in SEVEN:
    L = lines_of(role)
    for i, line in enumerate(L):
        mm = re.match(r"\*\*(\d+)\. ", line)
        if not mm:
            continue
        gs = given_stretches(line)
        for r, pos, named, ctx in stem_hits(line, role):
            if any(a <= pos < b for a, b in gs):
                continue
            if r == role or named:
                continue
            print("  %-6s statement %s (line %d) [%s]: …%s…" % (role, mm.group(1), i + 1, STEM[r], ctx))

print()
print("=== (3) every stem anywhere in each of the ten texts: total / of them after a statement word")
for role in ROLES:
    t = "\n".join(lines_of(role))
    row = []
    for r in ROLES:
        if r == role:
            continue
        hs = [h for h in stem_hits(t, role) if h[0] == r]
        if hs:
            row.append("%s %d/%d" % (STEM[r], len(hs), sum(1 for h in hs if h[2])))
    print("  %-6s %s" % (role, "; ".join(row)))

print()
print("=== (4) the titles (first lines) of R18b, W18, U20")
for role in ("r18b", "w18", "u20"):
    print("  %s: %s" % (role, lines_of(role)[0][:700]))
