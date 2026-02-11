tabela: tuple[str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str] = ('Palmeira', 'Flamengo', 'Cruzeiro',  'Mirassol', 'Bahia', 'Botafogo',
          'Fluminense', 'Vasco da Gama', 'São Paulo', 'Corinthians', 'Grêmio',
          'Bragantino', 'Atlético MG', 'Ceará', 'Internacional', 'Santos', 'Vitória',
          'Fortaleza', 'Juventude', 'Sport')
print('-=' * 15)
print(f'a) Os primeiros 5 colocados são: {tabela[0:5]}')
print('-=' * 15)
print(f'b) Os últimos 4 colocados são: {tabela[-4:]}')
print('-=' * 15)
print(f'C) OS time em ordem alfabetica: {sorted(tabela)}')
print('-=' * 15)
print(f'd) O Internacional está na {tabela.index('Internacional') + 1} posição.')
print('-=' * 15)
