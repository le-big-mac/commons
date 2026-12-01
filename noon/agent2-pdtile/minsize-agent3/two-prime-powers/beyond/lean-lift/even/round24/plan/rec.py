import sys
P = [17205, 31809, 36183, 41358, 42759, 45270, 45826, 55557, 60195, 65846, 66912, 79602]
print('pair  mod3 mod9 mod27 mod81 mod243  mod5 mod7 mod11')
for p in sorted(P, key=lambda p: (p % 3, p % 9, p % 27, p % 81, p % 243)):
    print(p, p % 3, p % 9, p % 27, p % 81, p % 243, ' ', p % 5, p % 7, p % 11)
