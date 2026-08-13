import random
print('=-'*26)
print('Vou pensar em um número de 0 a 5. Tente adivinhar...')
print('=-'*26)
n = input('Qual o número em que pensei? ')
k = [0, 1, 2, 3, 4, 5]
z = random.choice(k)
print('Processando...')
if int(z) == int(n):
    print('Certeza que foi sorte de principiante.')
else:
    print(f'Errou feio feioso,seu lixo, eu escolhi o {z} e não o {n}.')