salario = float(input('Qual é o seu salario? '))
if salario > 1250:
    print(f'O seu salario vai ter o aumento de 10%.\nSeu novo salario é R${salario + (salario * 0.1)}')
else:
    print(f'Seu salario vai ter o aumento de 15%.\nSeu novo salario é R${salario + (salario * 0.15)}')
