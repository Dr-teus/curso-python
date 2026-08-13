n = int(input('Digite um número inteiro: '))
print('Escolha uma das bases para conversão:')
print('[ 1 ] Para BINÁRIO.')
print('[ 2 ] Para OCTAL.')
print('[ 3 ] Para HEXADECIMAL.')
a = int(input('Sua opcão: '))
b = bin(n).replace('0b', '')
o = oct(n).replace('0o', '')
h = hex(n).replace('0x', '')
if a == 1:
    print(f'Convertido para BINÁRIO: {b}.')
elif a == 2:
    print(f'Convertido para OCTAL: {n}')
elif a == 3:
    print(f'Convertido para HEXADECIMAL: {h}')
else:
    print('Essa opção não existe, reinicie o programa.')