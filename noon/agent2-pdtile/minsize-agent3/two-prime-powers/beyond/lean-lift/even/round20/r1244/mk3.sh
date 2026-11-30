#!/bin/bash
# builds part3.md and the test section of part 8 (part8t.md) from the fixed sentences (p3_*.md, p8_t.md, p8_u.md) and the
# programs' output files; long lines are cut at N characters and marked with " …"
set -e
cd /home/agent3/lean/lift-check/even/round20/r1244/
c() { awk -v N="$1" '{ if (length($0) > N) print substr($0, 1, N) " …"; else print }'; }
{
cat p3_a.md
grep -v "^    mod " p20-named.out | c 340
cat p3_b.md
echo "t_row-all-2.out:"; grep -e "^seed" -e "largest out:" -e "largest S:" -e "largest N:" t_row-all-2.out | c 280
echo "t_row-built-3.out (one more run, of the built family alone):"; grep -e "^seed" -e "largest out:" -e "largest S:" t_row-built-3.out | c 280
echo "t_h44-B-3.out:"; grep -e "^part B" -e "largest |S'| when" -e "largest |N'|:" -e "largest |S'| otherwise" t_h44-B-3.out | c 190
cat p3_c.md
grep -e "y = 1, z = 1" -e "y = 4, z = 2" -e "^seed" -e "^largest" built146-1.out | c 190
cat p3_d.md
echo "s1-whole.out:"; grep -e "^K 10" -e "^   Z_" -e "^RECORD" s1-whole.out | c 200
echo "s2-level1.out:"; grep -e "^K 10" -e "^   Z_105" -e "^   Z_1365" -e "^RECORD" s2-level1.out | c 200
echo "recount.out:"; c 200 < recount.out
cat p3_e.md
grep -v "^   (" t_o12-2.out | c 200
cat p3_f.md
echo "hw.out:"; grep "^sizes" hw.out | c 200
echo "t_w16-2.out (first version):"; grep -e "^seed" -e "^multisets" t_w16-2.out | c 230
echo "t_w16-4.out (second version, with A5 and even5R):"; grep -e "^seed" -e "^multisets" -e "largest |N'| " -e "largest W - W_5" -e "largest W with N_5 empty" -e "largest W :" t_w16-4.out | c 190
cat p3_g.md
echo "t_h44-A-3.out:"; c 200 < t_h44-A-3.out
echo "t_h44-B-3.out: (its lines stand under (1))"
echo "hw.out:"; grep "^Lemma S44" hw.out | c 200
echo "c10.out:"; c 200 < c10.out
cat p3_h.md
cat p3_i.md
echo "chk_t20final.out:"; c 150 < chk_t20final.out
echo "cnt_ref.out:"; c 215 < cnt_ref.out
for f in t_e1-c-11.out t_e1-s-12.out; do echo "$f:"; grep -e "^kind" -e "largest" $f | c 250; done
echo "recount2.out:"; grep -v "classes modulo" recount2.out | c 330
echo "cnt_33832.out (after the second looks):"; c 420 < cnt_33832.out
cat p3_j.md
} > part3.md
{
cat p8_t.md
echo "k5.out:"; c 330 < k5.out
echo "t_884-all-5.out:"; grep -e "^named" -e "^seed" -e "largest S:" -e "largest III:" -e "largest S with N_5" -e "largest N when" t_884-all-5.out | c 200
echo "t_884-built-6.out:"; grep -e "^seed" -e "largest S:" -e "largest S with N_5" t_884-built-6.out | c 200
echo "t_884b-all-7.out (the second version, with the assertions of Remark R884′ and the family u8):"; grep -e "^seed" -e "^multisets with" -e "largest S:" -e "largest S when" -e "largest S with N_5" t_884b-all-7.out | c 200
cat p8_u.md
cat p8_v.md
echo "t_884c-all-8.out:"; grep -e "^seed" -e "^multisets" -e "S when level" -e "S when B is" -e "largest S:" -e "cases 2 and 3" t_884c-all-8.out | c 230
cat p8_w.md
} > part8t.md
wc -c part3.md part8t.md
