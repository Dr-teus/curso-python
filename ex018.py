from math import sin, cos, tan, radians
a = float(input('Digite um angulo: '))
print(f'Aqui estão os valores trigonométricos associados a {a}: ')
print(f'sin({a}) = {sin(radians(a)):.2f}')
print(f'cos({a}) = {cos(radians(a)):.2f}')
print(f'tan({a}) = {tan(radians(a)):.2f}')
