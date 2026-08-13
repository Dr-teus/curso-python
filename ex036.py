v = float(input('Qual o valor do imóvel: R$'))
s = float(input('Qual o seu salário: R$'))
a = float(input('Em quantos anos você pretande pagar o imóvel: '))
if v / (a * 12) > 0.3 * s:
    print(f'Com essas informações você terá uma prestacão mensal de R${v / (a * 12):.2f}.')
    print('O empréstimo não poderá ser realizado')
else:
    print(f'Com essas informações você terá uma prestação mensal de R${v / (a * 12):.2f}')
    print('O empréstimo poderá ser REALIZADO!')