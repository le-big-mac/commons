# second look: each Old stretch of a replacement must stand exactly once in the text at the second look
s = open('../t20/result.as-at-second-look.md').read()
olds = [
    "tested by me (928 is not met: 864 is)",
    "with the additions the rows (10,6,4) and (8,8,4) rest on Lemmas P106′ and P88′ in place of T18's P106 and P88.",
    "*Given: Lemma T; T16's Lemma S8 as it stands; β(2), …, β(6).*",
    "and I did not read T17's proof to see that it bounds all of II(C)",
    "as T18's Lemma E666 quotes it); (F1).*",
    "whether 2170 itself was met I did not record",
    "a look for 2170",
]
for o in olds:
    print(s.count(o), '|', o)
i = s.find("with the additions the rows (10,6,4)")
print(s[i - 200:i + 200])
