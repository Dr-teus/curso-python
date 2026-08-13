from time import sleep
from random import randint
print('-'*59)
print('='*20 + 'PEDRA PAPEL TESOURA' + '='*20)
print('-'*59)
n = input('Qual o seu nome (não coloque seu nome real): ').strip()
print('Suas opções: ')
print('[ 1 ] PEDRA')
print('[ 2 ] PAPEL')
print('[ 3 ] TESOURA')
o = int(input('Qual é sua jogada?! '))
k = randint(1,3)
if o == 1 or o == 2 or o ==3:
    print(f'COMPUTADOR X {n.upper()}')
    sleep(2)
    print('QUEM VAI GANHAR?!?')
    sleep(1)
    print('PEDRA')
    sleep(1)
    print('PAPEL')
    sleep(1)
    print('TE', end="")
    sleep(0.5)
    print('SOU', end="")
    sleep(1)
    print('RA!')
    sleep(0.2)
    if k == 1:
        c = '✊'
    elif k == 2:
        c = '✋'
    elif k == 3:
        c = '✌️'
    if o == 1:
        j = '✊'
    elif o == 2:
        j = '✋'
    elif o == 3:
        j = '✌️'
    print(f'COMPUTADOR: {c}')
    print(f'{n.upper()}: {j}')
    if k == o:
        print('EMPATE!')
    elif k == 1 and o == 3 or k == 2 and o == 1 or k == 3 and o == 2:
         print('O COMPUTADOR VENCEU!')
    elif o == 1 and k == 3 or o == 2 and k == 1 or o == 3 and k == 2:
        print(f'{n.upper()} VENCEU!')
else:
    print('JOGADA INVÁLIDA, REINICIE O PROGRAMA!')