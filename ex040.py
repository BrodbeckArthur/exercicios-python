n1 = float(input('Qual foi sua primeira nota? '))
n2 = float(input('Qual foi sua segunda nota? '))
m = (n1 + n2) / 2
if m < 5.0:
    print(f'MEDIA {m} \nREPROVADO!')
elif m >= 5 and m < 7:
    print(f'MEDIA {m} \nRECUPERAÇÃO')
elif m >= 7.0:
    print(f'MEDIA {m} \nAPROVADO')
