import time, random
import cnt24, build24
rng = random.Random(5)
t = time.time(); c = cnt24.count_all([36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835); print('twenty elements on Z_2835 (T20 test list):', c, 'want 219190', '%.1f s' % (time.time() - t)); assert c == 219190
REC = [17205, 17205, 31809, 31809, 36183, 36183, 41358, 41358, 42759, 42759, 45270, 45270, 45826, 45826, 55557, 55557, 60195, 60195, 65846, 65846, 66912, 66912, 79602, 79602]
t = time.time(); r = build24.show('the brief record on Z_93555 (its part prime to 3: 385)', REC, 93555); print('%.1f s' % (time.time() - t)); assert r['Nprime'] == 30928
B, n = build24.build([build24.from_sizes((6, 6, 4, 4, 4), 5, rng), build24.from_sizes((4, 4, 4, 4, 4, 2, 2), 7, rng), build24.from_sizes((4,) + (2,) * 10, 11, rng)], [5, 7, 11])
t = time.time(); r = build24.show('built, not pairs', B, n); print('%.1f s' % (time.time() - t)); assert r['Nprime'] == 30928
