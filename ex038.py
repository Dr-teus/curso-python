n1 = input('Digite o primeiro valor: ')
n2 = input('Digite o segundo valor: ')
k = [n1, n2]
k.sort()
if float(k[0]) == float(k[1]):
    print('Não tem maior nem menor, os dois são iguais.')
else:
    print(f'O maior valor é o {k[1]}')
