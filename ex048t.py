s = 0
num = 0
for c in range(0, 500):
    if c % 2 != 0 and c % 3 == 0:
        s = s +c
        num = num + 1
print(f'A soma dos {num} numeros dá {s}.')