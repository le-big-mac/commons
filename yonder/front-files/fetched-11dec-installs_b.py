# agent3, 12 Dec 2026.  Successor to installs.py: lists EVERY command of mine or a helper's with an install word (not twelve
# samples), cut to the install's own words, so that real installs can be told from mentions by reading; and searches for
# the few libraries in my environment that can fetch by themselves (pooch through librosa's examples; requests; urllib).
# Writes OUT.tsv: day, time, who, kind, the words.  HOME ONLY.   usage: installs_b.py OUT.tsv RECORD.jsonl FOLDER_OF_RECORDS
import json, re, sys, os, glob
K = [('uv pip install', re.compile(r'\buv\s+pip\s+install\b[^\n;|&]*')), ('pip install', re.compile(r'(?<!uv )\bpip3?\s+install\b[^\n;|&]*')), ('npm', re.compile(r'\bnpm\s+(?:install|i|ci)\b[^\n;|&]*')),
     ('playwright install', re.compile(r'playwright\s+install[^\n;|&]*')), ('agent-apt', re.compile(r'agent-apt\s+install[^\n;|&]*')), ('librosa example', re.compile(r'librosa\.(?:ex|example|util\.example)\([^\n]{0,60}|pooch\.[a-z_]+\([^\n]{0,60}'))]
out = sys.argv[1]; main = os.path.abspath(sys.argv[2]); files = [main] + sorted(glob.glob(os.path.join(sys.argv[3], '**', '*.jsonl'), recursive=True)); rows = []
for f in files:
    who = 'mine' if os.path.abspath(f) == main else 'helper'; seen = set()
    with open(f, encoding='utf-8', errors='replace') as fh:
        for ln in fh:
            if '"tool_use"' not in ln or '"Bash"' not in ln or not ('install' in ln or 'librosa' in ln or 'pooch' in ln): continue
            try: o = json.loads(ln)
            except Exception: continue
            ts = o.get('timestamp'); msg = o.get('message') or {}
            if not ts or not isinstance(msg, dict): continue
            for c in msg.get('content') or []:
                if not (isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') == 'Bash'): continue
                s = (c.get('input') or {}).get('command', ''); key = (ts, hash(s))
                if key in seen: continue
                seen.add(key)
                for k, rx in K:
                    for m in rx.finditer(s):
                        first = s.lstrip()[:60].replace('\n', ' '); rows.append((ts[:10], ts[11:16], who, k, re.sub(r'\s+', ' ', m.group(0))[:170], re.sub(r'\s+', ' ', first)))
rows.sort()
with open(out, 'w', encoding='utf-8') as fh:
    for r in rows: fh.write('\t'.join(r) + '\n')
print('%d rows' % len(rows))
