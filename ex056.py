from numpy import max
from numpy import array
p1 = []
p2 = []
p3 = []
p4 = []
pessoas = [p1, p2, p3, p4]
n = ['1', '2', '3', '4']
print('OPÇÕES DE SEXO\n[ F ] PARA FEMININO\n[ M ] PARA MASCULINO')
for c in range(0, 4):
    pessoas[c].append(input(f'Digite o nome da {n[c]}º pessoa: '))
    pessoas[c].append(input(f'Digite a idade da {n[c]}º pessoa: '))
    pessoas[c].append(input('Digite o sexo da pessoa acima: ').upper().strip())
homens = []
mulheres = []
for c in range(0, 4):
    if 'M' in ''.join(pessoas[c]):
         homens.append(pessoas[c])
    elif 'F' in ''.join(pessoas[c]):
        mulheres.append(pessoas[c])
idade_homens = []
for c in range(0, len(homens)):
    idade_homens.append(int((homens[c])[1]))
maior_idade = str(array(idade_homens).max())
pessoa_maior = []
for c in range(0, len(homens)):
    if maior_idade in homens[c]:
        pessoa_maior.append(homens[c])
idade_mulheres = []
for c in range(0, len(mulheres)):
    idade_mulheres.append(int((mulheres[c])[1]))
menor_idade = []
for c in range(0, len(idade_mulheres)):
    if idade_mulheres[c] < 20:
        menor_idade.append(idade_mulheres[c])
media = (int(p1[1]) + int(p2[1]) + int(p3[1]) + int(p4[1]))/4
print(f'A média das idades é {media}.')
if len(pessoa_maior) == 1:
    print(f'O homem mais velho é o {(pessoa_maior[0])[0].title()}, com seus {maior_idade} anos.')
elif len(pessoa_maior) == 2:
    print(f'Existem 2 homens com a maior idade do grupo o {pessoa_maior[0]} e o {pessoa_maior[1]} e eles tem {maior_idade}.')
elif len(pessoa_maior) == 3:
    print(f'Existem 3 homens com a maior idade do grupo, {pessoa_maior[0]}, {pessoa_maior[1]} e o {pessoa_maior[2]}, com a idade de {maior_idade}')
else:
    print(f'Os 4 participantes do grupo tem a mesma idade que é {maior_idade}')
print(f'No grupo existem {len(menor_idade)} mulheres menores de 20 anos.')