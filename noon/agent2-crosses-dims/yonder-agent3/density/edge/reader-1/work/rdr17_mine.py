# Reader, seventeenth look: which files of my fourteenth to sixteenth looks are in the list and which are not; and
# my program rdr14_seed.py run again on the unpacked small-1.json, the pickle held against the one of the look.
# usage: python -I -B rdr17_mine.py SEVENTEENTH-FOLDER [REMADE.pickle]
import sys, os, re, hashlib
S = sys.argv[1]; W = os.path.dirname(os.path.abspath(__file__)); P = "/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/reader-1/work/"
lst = {l[len("reader-1/work/"):] for l in open(os.path.join(S, "list/tenth-public-files.txt")).read().split("\n") if l.startswith("reader-1/work/")}
mine = sorted(os.path.relpath(os.path.join(d, f), W) for d, _, fs in os.walk(W) for f in fs)
m = [f for f in mine if re.match(r"rdr1[456]", f) or re.match(r"rdr11-(boxfull-2-corner-6|spoiled|boxfull-3)", f)]
print("files of my fourteenth to sixteenth looks in work/: %d; in the list: %d; of the list's %d files of mine, not in work/ now: %s" % (len(m), sum(1 for f in m if f in lst), len(lst), sorted(lst - set(mine))))
print("in work/ and not in the list: %s" % [f for f in m if f not in lst])
print("files of my seventeenth look (not in the list, made after it): %d" % sum(1 for f in mine if f.startswith("rdr17") or "boxfull-3" in f))
pub = set(os.listdir(P)); need = ["rdr11_long.py", "rdr11_box.py", "rdr8_long.py", "rdr12_lines.py", "rdr13_same.py", "rdr13_small.py", "rdr11_arrs.json.xz", "rdr11_arrs_b.json.xz", "rdr11-boxfull-1.poly.json", "rdr11-boxfull-2-corner.poly.json"]
print("programs and files of earlier looks that those of the fourteenth use, in the public copy now: %s" % {n: (n in pub) for n in need})
if len(sys.argv) > 2:
    a = open(os.path.join(W, "rdr14/floor/seed-1.pickle"), "rb").read(); b = open(sys.argv[2], "rb").read(); h = lambda x: hashlib.sha256(x).hexdigest()
    print("seed-1.pickle of the fourteenth look: %d bytes, sha256 %s...; made again now: %d bytes, sha256 %s...; the same, byte for byte: %s" % (len(a), h(a)[:16], len(b), h(b)[:16], a == b))
