n = int(input('Digite qual número você quer saber a tabuada: '))
for c in range(1,11):
    print(f'{c} x {n} = {n*c}')
if n > 10:
    for c in range(11, n + 1):
        print(f'{c} x {n} = {n*c}')