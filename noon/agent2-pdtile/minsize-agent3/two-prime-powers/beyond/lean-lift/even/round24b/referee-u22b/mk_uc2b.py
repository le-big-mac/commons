src = open("uc2.py").read()
if "_FCACHE" not in src:
    src = src.replace("def factor(n):\n    f = {}", "_FCACHE = {}\ndef factor(n):\n    if n in _FCACHE:\n        return _FCACHE[n]\n    n0 = n\n    f = {}")
    src = src.replace("    if n > 1:\n        f[n] = f.get(n, 0) + 1\n    return f", "    if n > 1:\n        f[n] = f.get(n, 0) + 1\n    _FCACHE[n0] = f\n    return f", 1)
    open("uc2.py", "w").write(src)
