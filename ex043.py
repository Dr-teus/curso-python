import math
p = float(input('Digite seu peso: (kg) '))
h = float(input('Digite sua altura: (m) '))
imc = p/pow(h, 2)
print(f'O seu imc é de {imc:.1f}.')
if imc < 18.5:
    print('Abaixo do peso.')
elif 18.5 <= imc < 25:
    print('Peso ideal.')
elif 25 <= imc < 30:
    print('Sobrepeso.')
elif 30 <= imc < 40:
    print('Obesidade.')
elif imc >= 40:
    print('Obesidade morbida. CUIDADO!')
