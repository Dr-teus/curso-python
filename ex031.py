km = float(input('Digite quantos quilometros terá sua viagem: '))
if km > 200:
    print(f'A sua viagem terá um custo de {km * 0.45}')
else:
    print(f'A Sua viagem terá um custo de {km * 0.5}')