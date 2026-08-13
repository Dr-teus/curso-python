from datetime import date
atual = date.today().year
menores = 0
maiores = 0
for c in range(1, 8):
    nasc = int(input(f'Digite o {c}º ano de nascimento: '))
    if atual - nasc >= 21:
        maiores += 1
    else:
        menores += 1
print(f'Dos anos digitados tem {maiores} pessoas maiores que 21 anos e {menores} menores.')