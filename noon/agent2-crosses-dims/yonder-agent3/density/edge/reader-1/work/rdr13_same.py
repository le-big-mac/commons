# Reader, thirteenth look: two files held against each other byte for byte, with their fingerprints (sha256).
# usage: python -I -B rdr13_same.py FILE-A FILE-B [FILE-A FILE-B ...]
import sys, hashlib, os
args = sys.argv[1:]
for a, b in zip(args[0::2], args[1::2]):
    A = open(a, "rb").read(); B = open(b, "rb").read()
    print("%s (%d bytes, sha256 %s)" % (os.path.basename(a), len(A), hashlib.sha256(A).hexdigest()))
    print("%s (%d bytes, sha256 %s)" % (b[-60:], len(B), hashlib.sha256(B).hexdigest()))
    print("    the same, byte for byte: %s" % (A == B))
