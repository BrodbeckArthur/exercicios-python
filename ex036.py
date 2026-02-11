valor = float(input('Qual o valor da casa?R$ '))
salario = float(input('Qual seu salario?R$ '))
anos = int(input('Em quantos anos você quer pagar? '))
meses = anos * 12
prestaçao = valor / meses
print(f'A PRESTAÇÃO SERÁ DE R${prestaçao:.2f}')
if prestaçao > (0.3 * salario):
    print('EMPRESTIMO NEGADO!')
else:
    print('EMPRESTIMO APROVADO!')
