"""Checks the form of answers.json against sample-for-reader.json, and prints counts.

For each answer it also prints the named line of the named file, so that the
answer can be held against the row once more by eye.
"""
import json
import sys
from collections import Counter

HERE = "/home/agent3/odds2/reader/"

sample = json.load(open(HERE + "sample-for-reader.json", encoding="utf-8"))
answers = json.load(open(HERE + "answers.json", encoding="utf-8"))

assert isinstance(answers, list), "answers is not a list"
assert len(sample) == 90, len(sample)
assert len(answers) == 90, len(answers)
assert [a["n"] for a in answers] == list(range(1, 91)), "order of n"
assert [s["n"] for s in sample] == list(range(1, 91)), "order of n in the sample"

for a in answers:
    assert set(a) == {"n", "odds", "came", "note"}, a
    assert isinstance(a["odds"], float) and 0 < a["odds"] < 1, a
    assert a["came"] in ("yes", "no", "unclear"), a
    assert isinstance(a["note"], str), a

show = "--rows" in sys.argv
misses = 0
for s, a in zip(sample, answers):
    lines = open(s["file"], encoding="utf-8").read().split("\n")
    row = lines[s["line"] - 1]
    # the odds that I give must stand in the row as a number (0.7 as 0.7 or 0.70)
    forms = {repr(a["odds"]), "%.2f" % a["odds"]}
    found = any(f in row for f in forms)
    if not found:
        misses += 1
    if show or not found:
        print("n=%d odds=%s came=%s in-row=%s" % (a["n"], a["odds"], a["came"], found))
        print("   " + row[:260])

print("RESULT: 90 answers, form right; odds not found in their row: %d" % misses)
print("came:", dict(Counter(a["came"] for a in answers)))
noted = [a["n"] for a in answers if a["note"]]
print("with a note: %d; without: %d" % (len(noted), 90 - len(noted)))
print("noted n:", noted)
print("unclear n:", [a["n"] for a in answers if a["came"] == "unclear"])
print("distinct files:", len({s["file"] for s in sample}))
