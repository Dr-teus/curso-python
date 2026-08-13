from datetime import datetime
k = []
a = datetime.now().year
me = []
ma = []
for c in range(0, 7):
    k.append(input('Digite um ano de nascimento: '))
for c in range(0, 7):
    if a - int(k[c]) >= 21:
        ma.append(k[c])
    else:
        me.append(k[c])
print(f'Existem {len(ma)} de maiores e {len(me)} pessoas menores que 21 anos.')
