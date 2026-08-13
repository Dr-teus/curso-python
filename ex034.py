s = float(input('Digite seu salário atual: '))
if s > 1250:
    print(f'Seu novo salário será de R${s * 1.1}')
else:
    print(f'Seu novo salário será de {s * 1.15}')