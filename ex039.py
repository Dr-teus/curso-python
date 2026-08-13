from datetime import datetime
a = int(input('Digite seu ano de nascimento: '))
t = datetime.now()
print(f'Quem nasceu em {a} tem {t.year - a} anos.')
i = t.year - a
if i < 18:
    print(f'Ainda faltam {18 - i} para se alistar.')
    print(f'Seu alistamento será em {t.year + 18 - i}')
elif i > 18:
    print(f'Você deveria ter se alistado a  {i - 18} anos.')
    print(f'seu alistamento foi em {t.year + 18 - i}')
elif i == 18:
    print(f'Você tem que se alistar IMEDIATAMENTE!')
