# Second look: the builders of tt.py with the assertions of chk2.py (R16b's Fact K, Lemma I6, Lemma S20+) added to those of chk.py.
# usage as tt.py: tt2.py MODE SEED SECONDS   (modes x18, h18)
import sys
import chk, chk2
chk.check18 = chk2.check18k; chk.new18 = chk2.new18k
exec(compile(open('tt.py').read(), 'tt.py', 'exec'))
