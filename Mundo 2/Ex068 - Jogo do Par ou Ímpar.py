from random import randint

print ('=-'*15)
print ('VAMOS JOGAR PAR OU ÍMPAR')
print ('=-'*15)
wins = 0

while True:

    n = int(input('Diga um valor: '))
    jogada = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    while jogada not in ('P', 'I'):
        jogada = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    comp = randint(0,11)
    soma = n + comp
    print ('-'*30)
    print (f'Você jogou {n} e o computador {comp}.', end=' ')
    if soma % 2 == 0:
        print (f'Total de {soma} DEU PAR')
        resultado = 'P'
    else:
        print (f'Total de {soma} DEU ÍMPAR')
        resultado = 'I'
    print('-' * 30)
    if jogada == resultado:
        print ('Você VENCEU!!')
        print ('Vamos jogar novamente...')
        print('=-' * 15)
        wins += 1
    else:
        print('Você PERDEU!')
        print('=-' * 15)
        break
print ('GAME OVER! Você venceu', end=' ')
if wins == 1:
    print (f'1 vez')
else:
    print (f'{wins} vezes')