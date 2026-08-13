s = 0
n = []
for c in range(0, 500, 3):
    if c % 2 != 0:
        s += c
        n.append(c)
print(f'A soma dos {len(n)} números é {s}.')