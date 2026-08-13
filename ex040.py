n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite o segunda nota: '))
m = (n1 + n2)/2
if 0 > m < 5:
    print('Você foi reprovado.')
elif m == 0:
    print('Seu lixo, como conseguiu tirar zero, hein?? Se eu pudesse colocaria você dois anos atrás.')
elif 6.9 >= m > 5:
    print('Você está de recuperação!(seu feioso)')
elif 10 > m >= 7:
    print('Você foi aprovado!')
elif m == 10:
    print('Que isso meu filho, calma. Papaizinho andou colando é??')
elif m > 10:
    print('Ummmmmm, ta mentindo, é impossível tirar uma média maior que 10, REPROVADO!')