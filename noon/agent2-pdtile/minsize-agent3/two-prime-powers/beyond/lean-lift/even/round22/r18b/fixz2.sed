s/^            mx('Z(D) minus the number of the row, rows other than (10,2,2)', zc - ROWS14\[split\])$/            if ROWS14[split] > 0:\
                mx('Z(D) minus the number of the row, rows other than (10,2,2) whose number is not 0', zc - ROWS14[split])\
                mx('Z(D) in the row %s (T14: at most %d)' % (split, ROWS14[split]), zc)\
            else:\
                STAT['[number] multisets of fourteen in a row whose number is 0 (Z empty: asserted)'] += 1/
