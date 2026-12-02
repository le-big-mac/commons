"""one-off: tab24.body.py: three more assertions (the numbers by class of Lemma F24; the largest p + t under rule E; the two-level number 8640) and one printed line"""
s = open('tab24.body.py').read()
old = "    print('all assertions hold')\n"
new = """    assert [plain(u) for u in range(2, 8)] == [2, 0, 6, 2, 20, 6] and [withfull(u) for u in range(7, 13)] == [2, 0, 6, 2, 20, 6]
    assert max(v[0] + v[1] for v in RULEE.values()) == 15384 and RULEE[(((10, 4, 4, 2, 2),), 2)][:2] == (13440, 576)
    two = {k: v for k, v in OTHER5.items() if second_levels(k)}
    assert max(two.values()) == 8640 and two[(((4, 4, 2, 2, 2),), 10)] == 8640
    print('two levels of 5 with the class of ten or more outside the full group, from the top:', line(top(two, 5)))
    print('all assertions hold')
"""
assert s.count(old) == 1; open('tab24.body.py', 'w').write(s.replace(old, new))
