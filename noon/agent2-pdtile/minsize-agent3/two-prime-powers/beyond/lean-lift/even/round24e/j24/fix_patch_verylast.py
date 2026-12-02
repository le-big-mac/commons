# fix_patch_verylast.py -- one-off: three stretches of patch_verylast.py reworded (readings of E2 and E3; which reader of section 36).
s = open("patch_verylast.py", encoding="utf-8").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
rep("what was changed in E1 to E3 after the second looks, and what is changed after the third look, is read by nobody:\")",
    "what else was changed here after the second looks was read at the third look only as far as the third reports say (of the \\\"given\\\" of E2 and E3, referee j24a's: \\\"Remarks E2, E3, E4, E5 are each given what they take.\\\"); what is changed after the third look is read by nobody:\")")
rep("# ---------------- part 4 ----------------",
    '''for _n in ("first", "second"):
    rep("- *Remark E%s (referee j24b's %s line; its \\"given\\" sharpened at the second looks by both referees, and that read by nobody).*" % ({"first": "2", "second": "3"}[_n], _n),
        "- *Remark E%s (referee j24b's %s line; its \\"given\\" sharpened at the second looks by both referees; of that, referee j24a's third report: \\"Remarks E2, E3, E4, E5 are each given what they take.\\").*" % ({"first": "2", "second": "3"}[_n], _n))

# ---------------- part 4 ----------------''')
rep("among the changes that the reader of section 36 required,", "among the five changes that the reader of the numbers of section 36 required,")
rep("(whose counter has the 3206100; \"read by nobody\" of Remarks E7, E8 and E9); part 6; the headings of this part.",
    "(whose counter has the 3206100; \"read by nobody\" of Remarks E7, E8 and E9); the heads of Remarks E2 and E3 and the sentence before the remarks of part 3, which said \"read by nobody\" of the sharpened \"given\" of E2 and E3: by referee j24a's third report that is no longer so, and they now have the report's sentence, which is one sentence more of the readings than the coordinator's message gave me; part 6; the headings of this part.")
open("patch_verylast.py", "w", encoding="utf-8").write(s)
print("patch_verylast.py: four stretches reworded")
