# seconds.py -- for every statement that Theorem J24 uses: does the quoted passage stand word for word
# in the copy that the referees read at their second looks (result.as-at-second-look.md) and in the
# copy as returned (result.as-returned.md)?  Where it does not, the words that differ are printed.
# The cuts are those of quotes.py (same start and end patterns).  Reads only.
import difflib
import importlib.util
import io
import contextlib
import os
import re

spec = importlib.util.spec_from_file_location("quotes_mod", "quotes.py")
mod = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)          # runs the cuts again (writes quotes.json again, the same)
EVEN = mod.EVEN
USED = ["T24.stmt", "T24.end", "R1644.stmt", "R1644.i", "R1644.iii", "R1644.iv", "R1464.stmt", "R1464.form", "R1284.stmt",
        "R10104.stmt", "R1266.stmt", "R1086.stmt", "R888.stmt", "P24.stmt", "R20h.core", "R20h.stmt", "R20a.vi", "Z20b.s3"]
cuts = {k: (t, s, e) for k, t, s, e in mod.CUTS}


def cut(path, start, end):
    if not os.path.exists(path):
        return None
    t = re.sub(r"\s+", " ", open(path, encoding="utf-8").read())
    ms = list(re.finditer(start, t))
    if len(ms) != 1:
        return f"(start pattern matches {len(ms)} times)"
    me = re.search(end, t[ms[0].start():])
    if not me:
        return "(no end)"
    return t[ms[0].start(): ms[0].start() + me.end()]


for key in USED:
    text, start, end = cuts[key]
    final = mod.out[key]
    folder = os.path.dirname(EVEN + mod.F[text])
    for name in ("result.as-at-second-look.md", "result.as-returned.md"):
        other = cut(os.path.join(folder, name), start, end)
        if other is None:
            print(f"{key}: {name}: no such file")
        elif other == final:
            print(f"{key}: {name}: the same, word for word ({len(final.split())} words)")
        elif other.startswith("("):
            print(f"{key}: {name}: not found there {other}")
        else:
            a, b = other.split(), final.split()
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            ch = [(tag, " ".join(a[i1:i2]), " ".join(b[j1:j2])) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
            print(f"{key}: {name}: DIFFERS in {len(ch)} place(s):")
            for tag, x, y in ch:
                print(f"      there: [{x[:400]}]")
                print(f"      final: [{y[:400]}]")
