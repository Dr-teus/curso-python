for c in range(0, 5):
    peso = float(input(f'Digite o {c + 1}º peso: '))
    if c == 0:
        pmax = peso
        pmin = peso
    elif peso > pmax:
        pmax = peso
    elif peso < pmax:
        if peso < pmin:
            pmin = peso
print(f'Maior peso: {pmax}\nMenor peso: {pmin}')