s = open('pieces1284.py').read()
old = "IIIoE=c(IIIo & E), IIIoSp=c(IIIo & Sp), union=c(cover))"
assert s.count(old) == 1
open('pieces1284.py', 'w').write(s.replace(old, "IIIoE=c(IIIo & E), IIIoSp=c(IIIo & Sp), union=c(cover), SpuNp=c(Sp | Np))"))
s = open('t_row.py').read()
old = """        upd("S' u N' (outside F_0, E, III°: total - F_0 - E - III° + overlaps not counted)", res['union'] - res['E'], w)"""
assert s.count(old) == 1
open('t_row.py', 'w').write(s.replace(old, """        upd("|S' u N'|", res['SpuNp'], w)"""))
