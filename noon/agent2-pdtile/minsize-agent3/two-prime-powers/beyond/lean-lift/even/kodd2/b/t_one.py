from kb import values, terms, terms_mitm
D = [0, 3, 5, 7, 8, 12, 13, 14, 18, 19, 21, 23, 26]
print('Z_35', D, terms(35, D, [35], values(35, D, [1, 5, 7, 35]))[35], terms_mitm(D, [35])[35])
