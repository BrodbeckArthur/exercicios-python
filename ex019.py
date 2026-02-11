import random
nome1 = str(input('Qual nome do primeiro aluno? '))
nome2 = str(input('Qual nome do segundo aluno? '))
nome3 = str(input('Qual nome do terceiro aluno? '))
nome4 = str(input('Qual nome do quarto aluno? '))
lista = [nome1, nome2, nome3, nome4]
escolhido = random.choice(lista)
print(f'O aluno escolhido foi {escolhido}')
