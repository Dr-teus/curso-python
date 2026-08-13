n = int(input('Digite um número inteiro: '))
x = []
for c in range(2, n):
    if n % c == 0:
        x.append(c)
if x == []: #Pode ser usado também if len(x) == 0
    print(f'O número {n} é primo.')
else:
    print(f'O número {n} não é primo.')