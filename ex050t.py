x = []
s = 0
for c in range(0, 6):
    x.append(input(f'Digite o {c + 1}º número: '))
for c in range(0,6):
    if float(x[c]) % 2 == 0:
        s += float(x[c])
print(f'A soma dos números pares digitados é {s}.')