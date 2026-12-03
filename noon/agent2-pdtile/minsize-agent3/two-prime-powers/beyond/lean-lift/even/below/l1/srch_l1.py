# srch_l1.py : the old phrases in the final text (line breaks taken out), each with its count and its places.
import re
flat = re.sub(r"\s+", " ", open("result.md").read())
for ph in ["24 sizes", "0.190116459", "0.805629", "3.792628", "not at m + 1", "is needed", "within one parity", "each for itself", "three finer", "the fourteen", "read by nobody", "@@"]:
    idx = [mm.start() for mm in re.finditer(re.escape(ph), flat)]
    print("%-18s %d" % (ph, len(idx)))
    if ph != "read by nobody":
        for i in idx:
            print("      ...%s..." % flat[max(0, i - 90):i + len(ph) + 60])
