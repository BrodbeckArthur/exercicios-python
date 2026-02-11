from datetime import date
atual = date.today().year
totmaior = 0
totmenor = 0
for c in range(0, 7):
    nasc = int(input(f'Em que ano a {c} pessoa nasceu? '))
    idade = atual - nasc
    if idade >= 21:
        totmaior += 1
    else:
        totmenor += 1
print(f'Ao todo tivemos {totmaior} pessoa maiores de idade.')
print(f'E também {totmenor} pessoas menores de idade.')
