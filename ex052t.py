s = 0
num = int(input('Digite um número inteiro qualquer: '))
for c in range(1, num + 1):
    if num % c == 0:
        s += c
if s == num + 1:
    print(f'O número {num} é primo!')
else:
    print(f'O número {num} não é primo.')