n = input('Digite uma frase: ').strip().lower().split()
k = ' '.join(n)
print(f'Seu nome tem {k.count("a")} letras a.')
if k.find('a') == k.rfind('a'):
    print(f'O nome só tem uma letra a que está na posição {k.find("a") + 1}.')
else:
    print(f'A primeira letra a está na posição {k.find("a") + 1}.')
    print(f'A ultima letra a está na posição {k.rfind("a") + 1}.')