p = float(input('Digite o valor do produto: '))
print('Escolha uma das opções a seguir.')
print('[ 1 ] à vista dinheiro/cheque')
print('[ 2 ] à vista cartão')
print('[ 3 ] em até 2x no cartão')
print('[ 4 ] 3x ou mais no cartão')
o = int(input('OPÇÃO: '))
if o == 1:
    print(f'Por esse método de pagamento o preço do produto com desconto será de R${0.9*p}.')
elif o == 2:
    print(f'Por esse método de pagamento o preço do produto com desconto será de R${0.95*p}')
elif o == 3:
    print(f'Com esse método de pagamento o seu produto mantem o preço de R${p}')
elif o == 4:
    q = input('Quantas parcelas você pretende fazer: ')
    if int(q) <= 8:
        print(f'Com esse método de pagamento o seu produto terá o novo preço de R${p*1.20}')
    else:
        print('Esse número de parcelas não é possível, o MAX É 8.')
else:
    print('ESSA OPÇÃO NÃO EXISTE, REINICIE O PROGRAMA!')