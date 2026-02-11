from datetime import date
atual = date.today().year
nasc = int(input('Qual seu ano de nascimento? '))
idade = atual - nasc
print(f'Quem nasceu em {nasc} tem {idade} anos em {atual}')
if idade > 18:
    print('Você ja passou do ano de alistamento')
    print(f'Seu alistamento foi a {idade - 18} anos atrás em {atual - (idade - 18)}.')
elif idade == 18:
    print('Você tem 18 anos e deve se alistar IMEDIATAMENTE!')
elif idade < 18:
    print(f'Ainda faltam {18 - idade} para seu alistamento.')
    print(f'Seu alistamento vai ser em {atual + (18 - idade)}.')
