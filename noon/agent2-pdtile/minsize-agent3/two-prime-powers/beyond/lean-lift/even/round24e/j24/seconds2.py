# seconds2.py -- what is newer than the second looks among ALL that the text quotes:
# (1) every block that the template cuts by {{Q:key}} or {{QI:key}}: is it whole, word for word, in the copy
#     of its text that the referees read at their second looks (result.as-at-second-look.md)?
# (2) every short phrase that I typed between quotation marks and that stands in a final text of the two
#     rounds or in N24: does it stand in the second-look copy of EVERY text in which the final has it?
#     (Rule changed after the referees' second looks: as it stood, a phrase counted as old when the copy of ANY
#     text held it, and three phrases that are newer in the text they are quoted from were missing in the table.)
# Writes table_newer.md (the blocks and phrases that are NOT in the second-look copies).  Reads only.
import contextlib
import importlib.util
import io
import json
import os
import re

spec = importlib.util.spec_from_file_location("quotes_mod", "quotes.py")
mod = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)
EVEN = mod.EVEN
Q = mod.out
cuts = {k: t for k, t, s, e in mod.CUTS}
tpl = open("result.tpl.md", encoding="utf-8").read()
used = []
for m in re.finditer(r"\{\{QI?:([^}]+)\}\}", tpl):
    if m.group(1) not in used:
        used.append(m.group(1))
second = {}
third = {}
for key, path in mod.F.items():
    folder = os.path.dirname(EVEN + path)
    p2 = os.path.join(folder, "result.as-at-second-look.md")
    if os.path.exists(p2):
        second[key] = re.sub(r"\s+", " ", open(p2, encoding="utf-8").read())
    p3 = os.path.join(folder, "result.as-at-third-look.md")
    if os.path.exists(p3):
        third[key] = re.sub(r"\s+", " ", open(p3, encoding="utf-8").read())
print(f"second-look copies found for: {sorted(second)}; a third-look copy for: {sorted(third)}")
lines = ["| quoted block or phrase | text | in the copy as at the second looks |", "|---|---|---|"]
whole = notwhole = 0
print("(1) the blocks:")
for key in used:
    text = cuts[key]
    if text not in second:
        print(f"  {key} ({text}): no second-look copy (not a text of the rounds)")
        continue
    q = Q[key]
    ok = q in second[text]
    whole += ok
    notwhole += not ok
    extra = ""
    if not ok and text in third:
        extra = "; whole in the third-look copy" if q in third[text] else "; not whole in the third-look copy either"
    print(f"  {key} ({text}): {'whole' if ok else 'NOT whole'} in the second-look copy{extra}")
    if not ok:
        lines.append(f"| block `{key}`: {q[:90].replace('|', '/')}… | {text} | not whole{extra} |")
print(f"  blocks compared: {whole + notwhole}; whole in the second-look copy: {whole}; not whole: {notwhole}")
# (2) the phrases
typed = re.sub(r"\{\{[^}]*\}\}", " ", tpl)
frags = []
for ln in typed.split("\n"):
    pos = [i for i, ch in enumerate(ln) if ch == '"']
    for a, b in zip(pos[0::2], pos[1::2]):
        fr = ln[a + 1:b]
        if len(fr) >= 12 and fr not in frags:
            frags.append(fr)
final = {k: mod.flat[k] for k in second}
n_in = n_new = 0
print("(2) the phrases of twelve characters or more that stand in a final text of the rounds or in N24:")
for fr in frags:
    where = [k for k, v in final.items() if fr in v]
    if not where:
        continue
    newer = [k for k in where if fr not in second[k]]        # since the second looks of THAT text: the rule of both referees
    if not newer:
        n_in += 1
    else:
        n_new += 1
        old_in = [k for k in where if k not in newer]
        print(f"  NEWER in {', '.join(newer)}: [{fr[:110]}]" + (f" (also in {', '.join(old_in)}, old there)" if old_in else ""))
        lines.append(f"| phrase: {fr[:110].replace('|', '/')}{'…' if len(fr) > 110 else ''} | {', '.join(newer)} | not there" + (f" (the phrase also stands in {', '.join(old_in)}, and in the second-look copy there)" if old_in else "") + " |")
print(f"  phrases compared: {n_in + n_new}; in the second-look copy of every text that holds them: {n_in}; missing from the second-look copy of a text that holds them: {n_new}")
open("table_newer.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")
