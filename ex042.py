s1 = float(input('Digite o primeiro segmento: '))
s2 = float(input('Digite o segundo segmento: '))
s3 = float(input('Digite o terceiro segmento: '))
k = [s1, s2, s3]
k.sort()
if k[0] + k[1] > k[2]:
    if k[0] == k[1] != k[2] or k[1] == k[2] != k[0]:
        print('Com esses segmentos é possível formar um triangulo isóceles.')
    elif k[0] != k[1] != k[2]:
        print('Com esses segmentos é possível formar um triangulo escaleno.')
    elif k[0] == k[1] == k[2]:
        print('Com esses segmentos é possível formar um tirangulo equilátero.')
else:
    print('Com esses segmentos NÃO é possível formar um tirangulo.')
