v = float(input('Digite a velocidade do carro: '))
if v > 80:
    print(f'Você ultrapassou o limite de velocidade. A multa será de {(v - 80)*7}')
elif 70 <= v < 80:
    print('Você está muito perto do limite, tome cuidado.')
elif v == 80:
    print('Não ultrapasse nem mais um pouquinho, você está exatamente no limite!')
else:
    print('Sua velocidade está boa. Tenha um bom dia!')