def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part0.md', "Written by one fresh instance in one sitting, between 21:02 UTC (my first command with a clock) and @@NOW@@ (by command, when the text was put together).",
    "Written by one fresh instance in one sitting on 1 December 2026: the first file of the folder is stamped @@FIRST@@ and the text was put together at @@NOW@@ (both by command).")
rep('part0.md', "*Role U22 of the round of 1 December 2026 on twenty-four elements.", "*Role U22 of the round on twenty-four elements.")
rep('assemble.py', "parts = [open('part0.md').read().replace('@@NOW@@', now),",
    "import os\nfirst = datetime.datetime.fromtimestamp(os.path.getmtime('cnt22.py'), datetime.timezone.utc).strftime('%H:%M UTC')\nchk = subprocess.run([sys.executable, '-B', 'checknums.py'], capture_output=True, text=True, check=True).stdout.strip()\nprint(chk)\nparts = [open('part0.md').read().replace('@@NOW@@', now).replace('@@FIRST@@', first),")
print('patched 4b')
