from math import ceil
print('-'*35)
print('='*10 + 'TABUADA SUPREMA' + '='*10)
print('-'*35)
numero = float(input('Digite qual número você quer saber a tabuada: '))
nstr = str(numero).strip().replace('.0', '')
for c in range(1, 11):
    print(f'{c} x {nstr} = {str(numero*c).replace(".0", "")}')
if numero > 10:
    for c in range(11, ceil(numero) + 1):
        print(f'{c} x {nstr} = {str(numero*c).replace(".0", "")}')