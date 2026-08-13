cont = 0
media = 0
nomevelho = ''
idmax = 0
for c in range(1, 5):
    nome = input(f'Digite o nome da {c}º pessoa: ')
    idade = int(input(f'Digite a idade da {c}º pessoa: '))
    sexo = input('Digite o sexo da pessoa acima [ M/F ]: ').upper().strip()
    media += idade
    if c == 1 and 'M' in sexo:
        nomevelho = nome
        idmax = idade
    elif idade > idmax and 'M' in sexo:
        idmax = idade
        nomevelho = nome
    if 'F' in sexo and idade < 20:
        cont += 1
print(f'A media das idades é {media/4}.')
print(f'O homem mais velho tem {idmax} anos e se chama {nomevelho}')
print(f'E tem {cont} mulheres que tem menos que 20 anos.')