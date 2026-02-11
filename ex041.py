from datetime import date
atual = date.today().year
nasc = int(input('Qual seu ano de nascimento? '))
idade = atual - nasc
if idade <= 9:
    print(f'Você tem {idade} anos, se classifica como MIRIM')
elif idade <= 14:
    print(f'Você tem {idade} anos, se classifica como INFANTIL')
elif idade <= 19:
    print(f'Você tem {idade} anos, se classifica como JUNIOR')
elif idade <= 25:
    print(f'Você tem {idade} anos, se classifica como SÊNIOR')
elif idade > 25:
    print(f'Você tem {idade} anos, se classifica como MASTER')
