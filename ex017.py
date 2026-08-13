from math import pow, sqrt
c = float(input('Digite o primeiro cateto: '))
b = float(input('Digite o segundo cateto:'))
a = sqrt(pow(b, 2) + pow(c, 2))
print(f'O valor da hipotenusa desse triangulo é: {a}')