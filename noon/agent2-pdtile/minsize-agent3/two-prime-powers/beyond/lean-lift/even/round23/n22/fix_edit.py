"""N22: makes edit_parts.py safe to run again (a replacement whose new text already stands is skipped) and corrects one old string."""
s = open('edit_parts.py').read()
a = """    for a, b in pairs:
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)"""
b = """    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue          # already made
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)"""
assert s.count(a) == 1; s = s.replace(a, b)
a = ' ("(the structure ((1^11); 11) is there with the eleven others in groups that are not full)", "(for the structure'
b = ' ("`tab22.out`; the structure ((1^11); 11) is there with the eleven others in groups that are not full)", "`tab22.out`; for the structure'
assert s.count(a) == 1; s = s.replace(a, b)
a = 'or as a second full group (1^11), whichever gives more)"),'
assert s.count(a) == 1
open('edit_parts.py', 'w').write(s)
print('edit_parts.py corrected')
