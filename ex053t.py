frase = input('Digite uma frase qualquer: ').upper().strip()
junto = ''.join(frase.split())
spnum = len(frase.split()) - 1
s = ''
for c in range(len(junto), 0, -1):
    s += junto[c - 1]
if s == junto:
    print(f'{junto} = {s} logo a frase é um palíndromo!')
else:
    print(f'{junto} é diferente de {s}, logo a frase não é um palíndromo.')