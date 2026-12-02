p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
rep("by Remark J1 below, a referee's of this text and unread, two statements as returned close it by one sum).",
    "by Remark J1 below two statements as returned close it by one sum).")
rep("(two do, by one sum: Remark J1, referee j20b's, read by nobody).",
    "(two do, by one sum: Remark J1, whose shorter road is referee j20b's).")
rep("By Remark J1 the step itself is one sum from two statements that stood as returned; that remark is a referee's of this text and has been read by nobody.",
    "By Remark J1 the step itself is one sum from two statements that stood as returned; the shorter road is referee j20b's, referee j20a formed it again at its second look by its report, and what I changed in the remark after those looks has been read by nobody.")
rep("each is marked in its head and has been read by nobody.",
    "each is marked in its head and has been read by nobody. (So at the first revision. By its second report referee j20a formed each of the three again, and the credit of Remark J1 was narrowed: the second list.)")
open(p, 'w', encoding='utf-8').write(s)
print("ok")
