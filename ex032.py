import datetime
import time
n = input('Qual ano quer analisar? Se quiser o ano atual digite "ano": ')
z = datetime.date.today().year
print('PROCESSANDO...')
time.sleep(2)
if str(n).lower().strip() == 'ano':
   if z % 4 == 0 and z % 100 != 0 or z % 4 == 0 and z % 100 == 0 and z % 400 == 0:
       print(f'O ano atual de {z} é BISSEXTO!')
   else:
       print('O ano atual não é BISSEXTO.')
elif int(n) % 4 == 0 and int(n) % 100 != 0 or int(n) % 4 == 0 and int(n) % 100 == 0 and int(n) % 400 == 0:
    print(f'O ano {n} é BISSEXTO!')
else:
    print(f'O ano {n} não é BISSEXTO.')