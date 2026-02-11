totidade = 0
maioridadeh = 0
nomevelho = ''
totmulher20 = 0
for c in range(1, 5):
    print('=' * 5, f'{c}pessoa', '=' * 5)
    nome = str(input(f'Qual nome da {c} pessoa? ')).strip()
    idade = int(input(f'Qual a idade da {c} pessoa? '))
    sexo = str(input(f'Qual sexo da {c} pessoa [M/F]? ')).strip()
    totidade += idade
    if c == 1 and sexo in 'Mm':
        maioridadeh = idade
        nomevelho = nome
    if sexo in 'Mm' and idade > maioridadeh:
        maioridadeh = idade
        nomevelho = nome
    if sexo in 'Ff' and idade < 20:
        totmulher20 += 1
print(f'A media de idade do grupo é {totidade / 4} anos.')
print(f'O homem mais velho tem {maioridadeh} e se chama {nomevelho}.')
print(f'Ao todo são {totmulher20} mulheres com menos de 20 anos.')
