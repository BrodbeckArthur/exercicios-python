pesos = [] #Cria uma lista a ser preenchida.
for p in range(1, 6): #Laço de 5 valores.
    peso = float(input(f'Digite o peso da {p}ª pessoa: ')) # Pergunta os 5 pesos.
    pesos.append(peso) #Inclui os valores perguntados anteriormente em 'peso' a lista 'pesos'
pesos.sort() #Ordena os pesos
menor = pesos[0] #Seleciona o menor na lista
maior = pesos[-1] #Seleciona o maior na lista
print(f'O menor peso foi {menor:.2f}, e o maior peso foi {maior:.2f}.') # Imprimi os valores correspondentes com 2 casas decimais.