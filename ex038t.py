n1 = float(input('Digite o primeiro número: '))
n2 = float(input('Digite o segundo número: '))
if n1 > n2:
    print(f'{str(n1).replace(".0", "")} é o maior número.')
elif n2 > n1:
    print(f'{str(n2).replace(".0", "")} é o maior número.')
elif n2 == n1:
    print('Não tem maior nem menor, os dois são iguais.')