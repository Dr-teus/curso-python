v1 = float(input('Primeiro valor: '))
v2 = float(input('Segundo valor: '))
v3 = float(input('Terceiro valor: '))
if v1 > v2 > v3:
    print(f'O menor valor digitado foi o {v3}.')
    print(f'O maior valor digitado foi o {v1}.')
elif v2 > v3 > v1:
    print(f'O menor valor digitado foi o {v1}.')
    print(f'O maior valor digitado foi o {v2}.')
elif v3 > v2 > v1:
    print(f'O menor valor digitado foi o {v1}.')
    print(f'O maior valor digitado foi o {v3}.')
elif v1 > v3 > v2:
    print(f'O menor valor digitado foi o {v2}.')
    print(f'O maior valor digitado foi o {v1}.')
elif v3 > v1 > v2:
    print(f'O menor valor digitado foi o {v2}.')
    print(f'O maior valor digitado foi o {v3}.')
elif v2 > v1 > v3:
    print(f'O menor valor digitado foi o {v3}.')
    print(f'O maior valor digitado foi o {v2}')