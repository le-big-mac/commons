# Looks up each quotation of the changed sentences at its source (line breaks taken out),
# and the stems by which other final texts of the round could take what changed in role R.
import re

E = "/home/agent3/lean/lift-check/even/"
B = E + "below/"
SRC = {
    "RA1": B + "report-referee-ra.md",
    "RB1": B + "report-referee-rb.md",
    "RA2": B + "report-referee-ra-2.md",
    "RB2": B + "report-referee-rb-2.md",
    "OLD": B + "r/result.as-at-second-look.md",
    "RET": B + "r/result.as-returned.md",
    "NEW": B + "r/result.final.md",
    "T20": E + "round20/t20/result.final.md",
    "T22": E + "round22/t22/result.final.md",
    "T24": E + "round24e/t24/result.final.md",
    "J24": E + "round24e/j24/result.final.md",
    "MSG": B + "message-r-last.txt",
}


def norm(s):
    return re.sub(r"\s+", " ", s)


TXT = {k: norm(open(p, encoding="utf-8").read()) for k, p in SRC.items()}
# the referees' own words begin at "## Report (the referee)"
for k in ("RA1", "RB1", "RA2", "RB2"):
    i = TXT[k].find("## Report (the referee)")
    print(k, "referee's words begin at char", i, "of", len(TXT[k]))
    TXT[k + "own"] = TXT[k][i:]

Q = [
    ("RA1own", "(R0) to (R3), (R5), (R6) for an even total other than twenty-four stand nowhere as statements."),
    ("RB1own", "This text states for every number only Statement 1."),
    ("OLD", "both said that the Rules for an even number of elements stand in no text as statements for every number"),
    ("T20", "Let B have twenty elements"),
    ("T22", "Let B have twenty-two elements"),
    ("RA2own", "Statement 4 is proved as written; I went through each rule against T24's part 2 and its proof of Lemma L996 and found no step that fails."),
    ("RB2own", "Statement 4 stands in my part: by counts of my own on 8242 multisets of an even number of elements no rule was exceeded, my own table at twenty-four equals T24's printed table in 61 of 61 rows, and the cover holds for every first split of every even m from 6 to 38."),
    ("OLD", "with that slack"),
    ("OLD", "(R0), (R1), (R2), (R6″) and rule D take no half. Each half bounds a whole number of signings, so it is rounded down where it is not whole, as written above"),
    ("OLD", "Each bounds a whole number, so the integer part serves"),
    ("RB1own", "said of its own families only, and is true of them"),
    ("OLD", "additions of mine in this text, and I did not search T12 to T22 for them"),
    ("OLD", "A table for 27 or more elements takes b(24) from there, not from here"),
    ("J24", "This is the role's full statement, and it is a GIVEN statement"),
    ("J24", "**Theorem J24.** *Given: the ten statements (1) to (10) quoted below, each with all that its own \"Given\" line names."),
    ("J24", "Let n be odd and B a multiset of twenty-four elements of Z_n. Then at most 3206110 of the 16777216 signings of B are bad, that is at most 501954 outside \"sum 0\"; and a multiset on Z_467775 has exactly 3206110 bad signings. So, given the same, β(24) = 3206110/16777216."),
    ("T24", "3206110/16777216 ≤ β(24) ≤ 3261692/16777216"),
    ("RB2own", "the joining of the note's section 47"),
    ("RET", "by multiples of 10 or 14"),
    ("OLD", "by multiples of 10 or 14"),
    ("OLD", "its own and read by nobody"),
    ("OLD", "read by nobody but its referee and me"),
    # "in its words" / "word for word": the referee's wording, and that the final text has it
    ("RA2own", "for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4), and the numbers b(r), os(r) of T24's \"Given\""),
    ("NEW", "for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4), and the numbers b(r), os(r) of T24's \"Given\""),
    ("RA2own", "are the numbers by the Rules in the columns \"equal sums\", \"II other\", \"III\", \"N′\" and \"row\" of T24's table (in the nine rows where a cell holds two numbers, the first)"),
    ("NEW", "are the numbers by the Rules in the columns \"equal sums\", \"II other\", \"III\", \"N′\" and \"row\" of T24's table (in the nine rows where a cell holds two numbers, the first)"),
    ("RA2own", "which at twenty-four elements give the Rules' numbers of T24's table row by row"),
    ("NEW", "which at twenty-four elements give the Rules' numbers of T24's table row by row"),
    ("RA2own", "δ takes no half (the u beside it do, through t)"),
    ("NEW", "δ takes no half (the u beside it do, through t)"),
    ("RA2own", "T12 to T17 and T19 were not searched"),
    ("RA2own", "both said that T24 states the Rules for twenty-four elements only"),
    ("RB2own", "In t_X, t_Y, t_Z, in (R5) and in (R6) each half bounds a whole number of signings and is rounded down."),
    ("NEW", "In t_X, t_Y, t_Z, in (R5) and in (R6) each half bounds a whole number of signings and is rounded down"),
    ("RB2own", "In PP the half is subtracted: there the whole expression is rounded down (the pairs outside F_0 are a whole number, at most the expression), which rounds that half up; with that half rounded down instead the number is larger by one when the product is odd, and still a bound."),
    ("NEW", "In PP the half is subtracted: there the whole expression is rounded down (the pairs outside F_0 are a whole number, at most the expression), which rounds that half up; with that half rounded down instead the number is larger by one when the product is odd, and still a bound."),
    ("RB2own", "The table takes b(24) from twenty-six elements on: its row (24,2) takes O(24) = b(24) − Z(24) by (R2), and from twenty-seven on the odd rows take b(24) by (O2)"),
    ("NEW", "The table takes b(24) from twenty-six elements on: its row (24,2) takes O(24) = b(24) − Z(24) by (R2), and from twenty-seven on the odd rows take b(24) by (O2)"),
    ("RB2own", "and a table takes U(25), …, U(37) as they are; whether they lie as far above the truth is not known (no NU(m) is known for m ≥ 25)"),
    ("NEW", "and a table takes U(25), …, U(37) as they are; whether they lie as far above the truth is not known"),
    ("RB2own", "four elements: Remark F4"),
    ("RA2own", "ζ a root of order d"),
    ("NEW", "ζ a root of unity of order d"),
    ("RA2own", "which Statement 4 does not give"),
    ("RA2own", "My own program gives T24's printed table from Statement 4 in all 61 rows"),
    ("NEW", "Its own program gives T24's printed table from Statement 4 in all 61 rows"),
    ("RB2own", "Mine and unread"),
    ("RA2own", "Mine and unread"),
    ("MSG", "13 and 20"),
    ("MSG", "J24"),
    ("NEW", "(8.4))"),
    ("NEW", "read by nobody"),
    ("NEW", "T24's table"),
    ("NEW", "T24's printed table"),
    ("NEW", "as referee rb says"),
    ("NEW", "with that slack"),
]
for k, q in Q:
    n = TXT[k].count(norm(q))
    print(f"{n:3d}  {k:7s} {q[:110]}")

# every place of the final text with "read by nobody" / "T24's table" / "T24's printed table", with context
for stem in ("read by nobody", "T24's printed table", "gives T24's table", "give T24's table"):
    print("\nPLACES in NEW of:", stem)
    for m in re.finditer(re.escape(stem), TXT["NEW"]):
        a, b = max(0, m.start() - 170), min(len(TXT["NEW"]), m.end() + 60)
        print("   ...", TXT["NEW"][a:b], "...")

# the coordinator's message: the minutes and the J24 line
for stem in ("minutes after", "J24", "section 47"):
    print("\nMSG:", stem)
    for m in re.finditer(re.escape(stem), TXT["MSG"]):
        a, b = max(0, m.start() - 250), min(len(TXT["MSG"]), m.end() + 200)
        print("   ...", TXT["MSG"][a:b], "...")

# other final texts of the round: where do they name role R, and which of the changed things
roles = ["j", "t26", "sa", "sb", "l1", "n1", "t200", "l2a", "l2b", "e"]
stems = ["Halves", "OS≤", "Remark T26", "Remark P1", "At twenty-four", "below/r/", "role R", "Statement 4", "rule D", "Rule D", "(R6″)", "PP(", "rounded down", "os(23)", "701110", "737202", "U(25)", "1241204"]
for r in roles:
    p = B + r + "/result.final.md"
    try:
        t = norm(open(p, encoding="utf-8").read())
    except OSError as ex:
        print("\nROLE", r, "no final text:", ex)
        continue
    print("\nROLE", r, "words:", len(t.split()), " counts of stems:", {s: t.count(s) for s in stems if t.count(s)})
