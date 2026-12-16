# Reader, thirteenth look: every Old string of the report must stand exactly once in the file it is said of and hold no backtick.
# usage: python -I -B rdr13_old_strings.py THIRTEENTHDIR
import sys, io, os
T = sys.argv[1]
X = lambda p: io.open(os.path.join(T, p), encoding="utf-8").read()
files = {"about-this-copy-d.md": X("about-this-copy-d.md"), "page-sentences-long-3.txt": X("page-sentences-long-3.txt"), "note-long-3.md": X("note-long-3.md"), "long/make_small_file.py": X("long/make_small_file.py")}
PAIRS = [
 ("1", "about-this-copy-d.md", "The numbers as they came from the solver never left my home; the files here are what the checks read.",
       "The numbers as they came from the solver never left my home. What the checks read are the two full files, which the smaller forms here give again byte for byte, and box-1.json as it is."),
 ("2", "note-long-3.md", "None of those runs was stopped at a time limit.",
       "The first of those runs had a limit of 6,900 seconds set on it (the reader saw it under that limit at 06:51 UTC, nine minutes old); @@HOW IT ENDED, AND WHEN, FROM ITS PRINT-OUT@@. The print-outs of these runs (long/sift-2.out, long/sift-3.out, long/boxexact-1-n10.out) are not among the files of the public copy, and the reader has not seen them."),
 ("3", "about-this-copy-d.md", "which is that of the file my check and the reader's check read;",
       "which is that of the file my check and the reader's check read (the reader made it from the smaller form at its thirteenth look and found it the same, byte for byte); the program that makes it is no part of the proof, since the check reads the file made and judges that file, whatever made it;"),
 ("4", "page-sentences-long-3.txt", "two earlier files of the same kind (packed),",
       "two earlier files of the same kind (packed, one of them in the smaller form too),"),
 ("5", "long/make_small_file.py", "expand_small_file.py makes the full file for long_check_b.py from it again, byte for byte.",
       "expand_small_file_b.py makes the full file for long_check_b.py from it again, byte for byte.  This program reads a making program's own file, which is not in the public copy."),
 ("6a", "note-long-3.md", "*After the readings (mine; nobody has read these lines):* this paragraph only.",
        "*After the readings (mine; read by the same reader at its thirteenth look, which could not see the print-outs of the three runs told of below):* this paragraph only."),
 ("6b", "note-long-3.md", "The program that made this form reckoned the figures",
        "The program that made the second form (make_notes_after_k.py) reckoned the figures"),
 ("6c", "note-long-3.md", "The reader's programs and print-outs of this look are in",
        "The reader's programs and print-outs of the eleventh look are in"),
]
ok = True
for tag, f, old, new in PAIRS:
    n = files[f].count(old); tick = "`" in old or "`" in new
    if n != 1 or tick: ok = False
    print("%-3s in %-26s %d time(s); backtick: %s%s" % (tag, f, n, "YES" if tick else "no", "" if n == 1 and not tick else "   <-- LOOK"))
print("every Old once and no backtick:", ok)
print()
for tag, f, old, new in PAIRS:
    print("[%s, %s]" % (tag, f)); print("- **Old:** `%s`" % old); print("- **New:** `%s`" % new); print()
