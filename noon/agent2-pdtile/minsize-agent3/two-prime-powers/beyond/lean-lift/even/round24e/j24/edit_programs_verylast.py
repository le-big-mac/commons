# edit_programs_verylast.py -- one-off: the programs take the sources of the third look.
def rep(name, old, new):
    s = open(name, encoding="utf-8").read()
    assert s.count(old) == 1, (name, s.count(old), old[:60])
    open(name, "w", encoding="utf-8").write(s.replace(old, new))
    print(f"{name}: one stretch replaced")


# build.py: the sources of the gates
rep("build.py", '''    "R18a": "round22/r18a/result.final.md",
}''', '''    "R18a": "round22/r18a/result.final.md",
    "T22": "round22/t22/result.final.md", "N22": "round23/n22/result.final.md",
    "third report of referee j24a": "round24e/report-referee-j24a-3.md", "third report of referee j24b": "round24e/report-referee-j24b-3.md",
    "the coordinator's very last message": "round24e/message-j24-verylast.txt",
    "this text as at the third look": "round24e/j24/result.as-at-third-look.md",
}''')

# quotes.py: two cuts more, from two texts that are not among the fourteen of F
rep("quotes.py", '''flat["NOTE"] = re.sub(r"\\s+", " ", " ".join(_secs))''',
    '''flat["NOTE"] = re.sub(r"\\s+", " ", " ".join(_secs))
flat["T22"] = re.sub(r"\\s+", " ", open(EVEN + "round22/t22/result.final.md", encoding="utf-8").read())
flat["MSG3"] = re.sub(r"\\s+", " ", open(EVEN + "round24e/message-j24-verylast.txt", encoding="utf-8").read())''')
rep("quotes.py", '''    ("N24.heavy", "N24",''',
    '''    ("T22.printed", "T22", r"The printed rows take β\\(18\\) and β\\(20\\) as the brief gives them:", r"for 62110 and 77074\\."),
    ("MSG3.e8", "MSG3", r"Remark E8: holds; its", r"\\(required change 1\\)\\."),
    ("N24.heavy", "N24",''')

# extra_arith.py: line (18)
s = open("extra_arith.py", encoding="utf-8").read().rstrip("\n")
assert "(18)" not in s
s += '''
assert foot < m243 == thr
print(f"(18) referee j24a's third line: the footing of the line for 25 and Remark E9: {foot} is below {m243}: {foot < m243}")
'''
open("extra_arith.py", "w", encoding="utf-8").write(s)
print("extra_arith.py: line (18) added")
