s = 0
for c in range(1, 7):
    num = float(input(f'Digite o {c}º número: '))
    if num % 2 == 0:
        s += num
print(f'A soma dos números pares digitados é {s}')