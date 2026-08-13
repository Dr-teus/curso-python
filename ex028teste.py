import random
import time
print('=-'*26)
print('Vou pensar em um número de 0 e 5. Tente adivinhar...')
print('=-'*26)
n = input('Em que número pensei? ')
k = random.randint(0,5)
print('PROCESSANDO...')
time.sleep(2)
if int(k) == int(n):
    print('Certeza que foi sorte de principiante :(')
else:
    print(f'Errou feio feioso, seu lixo, eu pensei no número {k} e não {n}.')