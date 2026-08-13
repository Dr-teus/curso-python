from time import sleep
print('=-'*12)
print('ANALISADOR DE TRIANGULOS')
print('=-'*12)
a = float(input('Primeiro segmento: '))
b = float(input('Segundo segmento: '))
c = float(input('Terceiro número: '))
k = [a, b, c]
k.sort()
print('PROCESSANDO...')
sleep(2)
if k[0] + k[1] > k[2]:
    print('Os seguimentos podem formar um triangulo!')
else:
    print('Os segmentos não podem formar um triangulo.')
