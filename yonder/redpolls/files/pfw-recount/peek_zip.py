import sys, zipfile, io, csv, glob, os
raw = sys.argv[1]
for name in sorted(os.listdir(raw)):
    p = os.path.join(raw, name)
    z = zipfile.ZipFile(p)
    for info in z.infolist():
        print("==", name, "|", info.filename, info.file_size, info.compress_size)
        with z.open(info) as f:
            t = io.TextIOWrapper(f, encoding="utf-8", errors="replace", newline="")
            for i in range(4):
                line = t.readline()
                print("   ", repr(line))
