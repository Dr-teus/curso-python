n = input('Digite uma frase qualquer: ').strip().replace(' ', '').lower()
k = len(n)
x = []
for c in range(k, 0, -1):
    x.append(n[c - 1])
if ''.join(x) == n:
    print('Essa frase é um palíndromo!')
else:
    print('Essa frase não é um palíndromo.')