l = []
for c in range(0, 5):
    l.append(float(input('Digite algum peso em kg: ')))
l.sort()
print(f'O menor peso é de {l[0]} e o maior de {l[4]}')