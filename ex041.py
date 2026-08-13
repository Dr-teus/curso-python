from datetime import datetime
from datetime import date
a = int(input('Digite o ano de nascimento do atleta: '))
t = datetime.now().year
i = t - a
print(f'O ano atual é {t}.')
print(f'O atleta tem {i} anos.')
if 0 < i <= 9:
    print('A categoria do atleta é MIRIM.')
elif 9 < i <= 14:
    print('A categoria do atleta é INFANTIL.')
elif 14 < i <= 19:
    print('A categoria do atleta é JUNIOR')
elif 19 < i <= 25:
    print('A categoria do atleta é SÊNIOR.')
elif i > 25:
    print('A categoria do atleta é MASTER.')
