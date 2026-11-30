import random

print('\nBem-vindo ao jogo do N̳ú̳m̳e̳r̳o̳ ̳S̳e̳c̳r̳e̳t̳o̳!\n')

jogar = 'S'
placar = []

while jogar == 'S':

    numero_secreto = random.randint(1,100)
    chute = 0
    tentativas = 0
    texto_pergunta = 'Por favor, digite um número entre 1 e 100: '

    print('1. Nível Fácil - Sem limite de tentativas')
    print('2. Nível Médio - 10 tentativas')
    print('3. Nível Difícil - 5 tentativas')
    nivel_dificuldade = input('\nSelecione o nível de dificuldade desejado: ')

    if nivel_dificuldade == '1':
        print('\nNível escolhido: Fácil.\n')
        limite_tentativas = 0
    elif nivel_dificuldade == '2':
        print('\nNível escolhido: Médio.')
        limite_tentativas = 10
    elif nivel_dificuldade == '3':
        limite_tentativas = 5
        print('\nNível escolhido: Difícil.')
    else:
        print('\nEscolha inválida. Tente novamente.')
        continue

    while chute != numero_secreto:
        try:
            chute = int(input(texto_pergunta))
        except ValueError:
            print('\nChute inválido. *Por favor, utilize apenas números inteiros*.')
            continue
    
        if chute > 100 or chute < 1:
            print('\nTentativa inválida. Tente novamente com um número entre 1 e 100.')
            continue
    
        tentativas += 1

        if chute > numero_secreto:
            print('\nO número secreto é menor que o número chutado.')
            texto_pergunta = f'Tente novamente com um número menor que *{chute}*: '
        elif chute < numero_secreto:
            print('\nO número secreto é maior que o número chutado.')
            texto_pergunta = f'Tente novamente com um número maior que *{chute}*: '
        if limite_tentativas > 0 and tentativas == limite_tentativas:
                print(f'\n*Game Over!* Você atingiu o limite de tentativas. O número secreto era: *{numero_secreto}*.')
                break

    if numero_secreto == chute:        
        if tentativas == 1:
            print(f'\nParabéns! Você acertou o número secreto, *{numero_secreto}*, com {tentativas} tentativa!')
        else:
            print(f'\nParabéns! Você acertou o número secreto, *{numero_secreto}*, com {tentativas} tentativas!')
        
        iniciais = input('\nPor favor, digite suas iniciais (3 letras): ')[:3].upper()
        placar.append((tentativas, iniciais))
        placar.sort()
        placar = placar[:3]

        print('\n--- PLACAR TOP 3 --- 🏆\n')
        for pontos, nomes in placar:
            print(f'{nomes} - {pontos} tentativas')

    jogar = input('\nDigite S para jogar novamente, ou qualquer outra tecla para sair: ').upper()