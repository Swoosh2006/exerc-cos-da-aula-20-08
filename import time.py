import time
from random import randint

lista = []
jogos = []
cont = 0
print('-=' * 6, 'Jogo do dado', '-=' * 6)

quant = int(input('quantos jogadas voce vai fazer? '))
total = 1
while total <= quant:
    cont = 0
    while True:
        num = randint(1, 6)
        if num not in lista:
            lista.append(num)
            cont += 1
            if cont >= 1:
                break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    total += 1

print('-=' * 6, f'jogando o dado', '-=' * 6)
for i, n in enumerate(jogos):
    time.sleep(1)
    print(f'{i+1}º dado: {n}')
time.sleep(1)
print('-=' * 6, 'Boa Sorte', '-=' * 6)