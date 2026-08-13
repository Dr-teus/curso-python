a = input('Digite o 1º número: ')
b = input('Digite o 2º número: ')
c = input('Digite o 3º número: ')
d = input('Digite o 4º número: ')
e = input('Digite o 5º número: ')
f = input('Digite o 6º número: ')
k = [a, b, c, d, e, f]
s = 0
for c in range(0, 6):
    if float(k[c]) % 2 == 0:
        s += float(k[c])
print(f'A soma dos números pares é: {s}')