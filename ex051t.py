a1 = float(input('Digite o primeiro termo da PA: '))
r = float(input('Digite a razão da PA: '))
for c in range(0, 10):
    print(f'{c + 1}º termo: {a1 + c*r}')