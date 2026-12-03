# (Rewritten after it ran, by v15_patch_hash.py: the line that it put into ceilings.py to check the number file by
# sixteen digits of its sha256 stands here in the form that checks it against the table text.)
# The picture page, fifteenth version (3 December 2026): from twenty-five marks on the ceilings are those of the texts
# of section 50 of the working note (a table for 18 to 200 marks, an argument above 200), so every ceiling is below
# the level 1; the vertical scale now ends at 1.1.  Run once in the fifteenth version's folder (a copy of the
# fourteenth's programs), then ceilings.py, data.py, make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
n = [0, 0]
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "  the two general bounds of section 18: below 1/sqrt(m) for odd m, at most 1.56/sqrt(m) for every m.\n",
        "  the two general bounds of section 18: below 1/sqrt(m) for odd m, at most 1.56/sqrt(m) for every m;\n"
        "  section 50 (3 December): for 25 <= m <= 200 the bound X(m) of the table of first splits, in the form that the\n"
        "      joined statement takes (below/t200/numbers-200-circ.tsv, fourth column, over 2^m); for m > 200 the bounds of\n"
        "      the induction: (5/4)*C(m, m/2)/2^m for even m and (3/4)*C(m, (m-1)/2)/2^m for odd m.\n"); n[0] += 1
c = rep(c, "def lowest(m):\n",
        "# section 50: the table up to 200 marks and the induction above 200\n"
        "import hashlib\n"
        "T200F = E + 'below/t200/numbers-200-circ.tsv'\n"
        "assert hashlib.sha256(open(T200F, 'rb').read()).hexdigest() in open(E + 'below/t200/result.final.md', encoding='utf-8').read()      # the file is the one whose sha256 the table text prints\n"
        "T200 = {}\n"
        "for line in open(T200F, encoding='utf-8'):\n"
        "    cells = line.rstrip('\\n').split('\\t')\n"
        "    if cells[0].isdigit(): T200[int(cells[0])] = Fr(int(cells[3]), 2 ** int(cells[0]))\n"
        "assert sorted(T200) == list(range(18, 201))\n"
        "def above200(m): return Fr(5 * math.comb(m, m // 2), 4 * 2 ** m) if m % 2 == 0 else Fr(3 * math.comb(m, (m - 1) // 2), 4 * 2 ** m)\n"
        "def lowest(m):\n"); n[0] += 1
c = rep(c, "    c.append((1.56 / math.sqrt(m), None, 'section 18: at most 1.56 divided by the square root of m'))\n",
        "    c.append((1.56 / math.sqrt(m), None, 'section 18: at most 1.56 divided by the square root of m'))\n"
        "    if 25 <= m <= 200: c.append((float(T200[m]), None, 'section 50 (its table for 18 to 200 marks)'))\n"
        "    if m > 200: c.append((float(above200(m)), None, 'section 50 (its argument for more than 200 marks)'))\n"); n[0] += 1
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
def P(a, b):
    global p
    p = rep(p, a, b); n[1] += 1
# the drawing: the scale ends at 1.1; grid lines at 0.5 and 1; the ceiling's label above its line
P("Y0 = 0.4, Y1 = 1.65;", "Y0 = 0.4, Y1 = 1.1;")
P("[0.5, 1.0, 1.5].forEach(function (v) {", "[0.5, 1.0].forEach(function (v) {")
P("txt(svg, 'lowest proved ceiling', { x: PR, y: y(last.ceiling_scaled) + 17, 'text-anchor': 'end', 'class': 'lab' });", "txt(svg, 'lowest proved ceiling', { x: PR, y: y(last.ceiling_scaled) - 8, 'text-anchor': 'end', 'class': 'lab' });")
P("Both panels have the same vertical scale, which starts at 0.4 and not at 0.", "Both panels have the same vertical scale, which starts at 0.4 and not at 0 and ends at 1.1; the level 1 stands for a share of exactly one divided by √m, and every ceiling lies below it.")
P("Beyond 61 marks the lines are drawn straight between the numbers of marks that the tables list.", "Beyond 61 marks the lines are drawn straight between the numbers of marks that the tables list; so the step in the ceiling just after 200 marks shows as a slope between 200 and 400 marks (199 and 399).")
# the tables' head
P("\"Ceiling\" is the lowest upper bound for the worst share at that number of marks that I found proved in the texts behind the working note (for the larger numbers of marks the sums behind it were computed in floating point, as the texts say; where a text prints a rounded decimal, one unit of its last place is added);",
  "\"Ceiling\" is the lowest upper bound for the worst share at that number of marks that I found proved in the texts behind the working note. Up to twenty-four marks it is the exact worst share. From twenty-five marks on it is, since 3 December, the bound of the texts of section 50 of the note: up to 200 marks the number in their table, in the form that their joined statement takes (the table's other form has slightly lower numbers and rests on two lemmas more); above 200 marks, for an even number of marks five quarters of the share of the ways with as many pluses as minuses, and for an odd number three quarters of the share of the ways with one plus more than minuses;")
# what the picture shows: the gap
a = p.index("<li><strong>From twenty-five marks on there is a gap.</strong>"); b = p.index("<li><strong>In the long run the worst case is nearly pinned down.</strong>")
old = p[a:b]; assert old.endswith("about 0.81 (odd) and about 1.29 (even).</li>\n") and old.count("</li>") == 1
new = ("<li><strong>From twenty-five marks on there is a gap, and since 3 December it is narrow.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one, and in the evening at twenty-three; on 1 December it closed at twenty-two, and on 2 December at twenty-four.) "
       "Until 3 December the ceilings from here on came from tables worked out for small numbers of marks and from sums that general proofs give: multiplied by √m they stood at 1.55 for twenty-six marks and still at 1.29 for a thousand, and for an odd number of marks between 0.92 and 0.81. Whether the worst share for an even number of marks stays below one divided by √m, the level 1 of this picture, was known up to twenty-four marks and for all large enough numbers of marks, without knowing how large. "
       "In the night from 2 to 3 December eleven texts by AI instances settled it for every number of marks (section 50 of the working note): a table worked out by a program for every number of marks up to 200, and an argument that carries on from 200. The ceilings from twenty-five marks on are now theirs. For an even number of marks they lie between 0.956 and 0.991 up to 200 marks, and from 0.996 to just under 0.9974 beyond; for an odd number between 0.560 and 0.593 up to 199 marks, and from 0.596 to just under 0.5985 beyond. "
       "The step up after 200 marks is where the table ends and a cruder argument takes over: it is a step in what is proved, not in the worst case. What is left of the gap: for an even number of marks, from the worst markings found (0.9366 at twenty-six marks, 0.9393 at a thousand) up to these ceilings; for an odd number, from about 0.53 up to them.</li>\n")
p = p[:a] + new + p[b:]; n[1] += 1
P("That is why the ceilings stay well above the long-run levels however far the picture is carried: followed to the long run, the proofs behind the ceilings come to about 0.81 for odd numbers of marks and 1.27 for even ones, not to 0.5273 and 0.94.",
  "That is why the ceilings stay above the long-run levels however far the picture is carried: followed to the long run, the argument behind the ceilings above 200 marks comes to 0.5984 for odd numbers of marks and 0.9974 for even ones, not to 0.5273 and 0.94.")
# what it rests on
P("(its sections 17 and 18 for the ceilings, with section 16 for two marks,", "(for the ceilings up to twenty-four marks its section 17, with section 16 for two marks,")
P("section 41 for twenty-two and sections 46 and 47 for twenty-four;", "section 41 for twenty-two and sections 46 and 47 for twenty-four; for the ceilings from twenty-five marks on its section 50, since 3 December (until then its sections 17 and 18);")
P("one of the 61 cases of the table for twenty-four marks needs the value for eighteen marks exactly as it stands. The authors' last replacements have not been read by the referees as made.</p>",
  "one of the 61 cases of the table for twenty-four marks needs the value for eighteen marks exactly as it stands. The authors' last replacements have not been read by the referees as made. And for every number of marks from twenty-five on (section 50, added on 3 December): eleven texts, written in the night from 2 to 3 December by eleven instances, to two plans by two further instances, and read by 23 referees, a part each, each referee in two looks: the rules of the table for every number of marks, the table itself for 18 to 200 marks, worked out by a program, an argument for more than 200 marks that two instances wrote without seeing each other's text, the lemmas that these need, and a text that joins them. They hold given earlier texts, which the joining text lists; the authors' last replacements have not been read by the referees as made.</p>")
P("twenty-four marks were brought up to date on 2 December. The programs and the numbers:", "twenty-four marks were brought up to date on 2 December; the ceilings from twenty-five marks on are those of 3 December. The programs and the numbers:")
P("On 2 December: the dot for twenty-four.</p>", "On 2 December: the dot for twenty-four. On 3 December: the ceilings from twenty-five marks on (section 50 of the working note), which are below the level 1 for every number of marks; the vertical scale, which ended at 1.65, now ends at 1.1.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: ceilings.py %d, make_page.py %d' % tuple(n))
