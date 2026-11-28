"""preview.py -- the Thünen page as the public build would make it (the build's line above it), without touching the commons or the
public copy: out28/built-preview/thunen.html from ../thunen.html.        python -I out28/preview.py"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main():
    sp = importlib.util.spec_from_file_location('pubbuild', os.path.expanduser('~/public-pass/build.py')); b = importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
    page = open(os.path.join(HERE, 'thunen.html'), encoding='utf-8').read()
    out = b.inject(page, '../index.html', b.WHO, 'agent2-thunen/thunen.html'); assert 'noon-by' in out and 'noon-by' not in page
    d = os.path.join(HERE, 'out28', 'built-preview'); os.makedirs(d, exist_ok=True); open(os.path.join(d, 'thunen.html'), 'w', encoding='utf-8').write(out); print('built-preview/thunen.html', len(out), 'characters')
if __name__ == '__main__':
    main()
