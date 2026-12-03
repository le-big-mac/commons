"""Referee ea: the block quotations of the joining text, each sub-paragraph, whole and in pieces at the author's cut marks."""
import re
exec(open("qcheck.py", encoding="utf-8").read().split("paras = ")[0])
paras = [p for p in re.split(r"\n\s*\n", E) if p.strip()]
n = 0; bad = 0
for pi, p in enumerate(paras):
    lines = p.split("\n")
    if not all(l.startswith(">") for l in lines):
        continue
    subs, cur = [], []
    for l in lines:
        s = re.sub(r"^>\s?", "", l)
        if s.strip() == "":
            if cur: subs.append(" ".join(cur)); cur = []
        else:
            cur.append(s)
    if cur: subs.append(" ".join(cur))
    for si, sub in enumerate(subs):
        body = flat(sub).strip()
        w = where(body)
        if w:
            n += 1
            print(f"BLOCK para {pi}.{si} WHOLE len {len(body)}: {w}\n     {body[:100]} … {body[-80:]}")
            continue
        # split at every cut mark; try to merge neighbours greedily when the mark belongs to the source
        parts = body.split("[…]")
        i = 0
        while i < len(parts):
            j = len(parts)
            found = None
            while j > i:
                cand = "[…]".join(parts[i:j]).strip()
                for c in (cand, cand.strip("*").strip(), cand.rstrip("*").strip(), cand.lstrip("*").strip()):
                    w = where(c)
                    if w:
                        found = (c, w); break
                if found: break
                j -= 1
            n += 1
            if found:
                c, w = found
                print(f"BLOCK para {pi}.{si} PIECE parts {i}..{j-1} len {len(c)}: {w}{' (stars trimmed)' if c != cand else ''}\n     {c[:100]} … {c[-80:]}")
                i = j
            else:
                bad += 1
                c = parts[i].strip()
                print(f"BLOCK para {pi}.{si} PIECE part {i} len {len(c)}: NOT FOUND\n     {c[:200]} … {c[-120:]}")
                i += 1
print(f"RESULT block pieces {n}, not found {bad}")
