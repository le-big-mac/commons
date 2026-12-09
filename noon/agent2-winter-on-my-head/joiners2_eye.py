# What I read by eye, on 9 December 2026, in the fragments that `joiners2.py DATADIR others` prints (looks/joiners2-others.out).
# EYE_WORD: a machine's misreading of one of the two words, wherever it stands first after the mark.
EYE_WORD = {'md': 'and', 'aud': 'and', 'nncl': 'and', 'bul': 'but', 'hut': 'but', 'bui': 'but', 'byt': 'but', 'buteternal': 'but'}
# EYE_SCAN: scans where the word stands a little further on, or where two columns run together in the machine's reading.
EYE_SCAN = {
 # "Winter is on my head," he writes, "but spring is in my ..." (two scans of one book)
 'essaysess00saffrich': 'but', 'essays00saff': 'but',
 # "Winter is on my head," said Victor Hugo at eighty, "but spring ..."
 'potofgold0000geor': 'but',
 # "Winter is on my head," wrote Victor Hugo, "but spring is in my ..."
 'holyspiritintoda0000unse_z7x7': 'but',
 # two columns run together: "... Winter is on my head, For half a century I powers. and eternal"
 'IAPSOP-human_culture_v5_n7_jul_1903': 'and',
 # two columns run together or the page is torn in the reading: the word cannot be read from what is shown
 'IAPSOP-progressive_thinker_v5_n126_apr_23_1892': 'none', 'sim_los-angeles-times_the-los-angeles-times_1918-08-25_37': 'none',
 'Flea_Market_Decor_April_2016': 'none', 'HomeGardenMagazines': 'none',
}
