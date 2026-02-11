preço = float(input('Qual o preço do produto? R$'))
print('''[1] À vista (dinheiro/cheque): 10% de desconto
[2] À vista (cartão): 5% de desconto
[3] Em até 2x no cartão: Preço normal
[4] 3x ou mais no cartão: 20% de juros''')
pagamento = int(input('Qual a melhor opção para você? '))
if pagamento == 1:
    print(f'O valor do produto R${preço} vai ficar R${preço - (preço * 0.1)} com 10% de desconto.')
elif pagamento == 2:
    print(f'O valor do produto R${preço} vai ficar R${preço - (preço * 0.05)} com 5% de desconto.')
elif pagamento == 3:
    print(f'O valor do produto R${preço} vai ser o preço final, ja que não tem desconto em 2x no cartão.')
elif pagamento == 4:
    print(f'O valor do produto R${preço} em 3x ou mais vai ficar R${preço + (preço * 0.2)}')
