tot18 = toth = totm20 = 0
while True:
    print('=' * 20)
    print('CADASTRE UMA PESSOA')
    print('=' * 20)
    idade = int(input('Qual sua idade? '))
    sexo = str(input('Qual seu sexo? (F/M)')).upper().strip()[0]
    print('=' * 20)
    p = str(input('Quer continuar?(S/N) ')).upper().strip()[0]
    if idade > 18:
        tot18 += 1
    if sexo == 'M':
        toth +=1
    if sexo == 'F' and idade < 20:
        totm20 += 1
    if p == 'N':
        break
print('=' * 20)
print(f'''a)Tem {tot18} pessoas com mais de 18 anos.
b)Foram cadastrados {toth} homens.
c)Tem {totm20} mulheres com menos de 20 anos.''')
