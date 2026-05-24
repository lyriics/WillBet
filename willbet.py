import random
import time
import os

menu = (
    '\033[1;31mWillBet 🎰\033[0m\n'
    '\033[33m1. Jogar\n2. Adicionar saldo\n3. Instruções\n4. Sair\033[0m'
)

instrucoes = (
    '\033[36;40mGirando a roleta, você pode tirar os seguintes prêmios:\n'
    'Dupla de qualquer símbolo = R$ 5,00\n'
    'Trinca de qualquer símbolo = R$ 10,00\n'
    'Trinca de bola oito = R$ 30,00\n'
    'Dupla de proibido = - R$ 10,00\n'
    'Trinca de proibido = Perde tudo\033[0m'
)

saldo = 25
valor = 5

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

def girar_roleta():
    global saldo

    roleta = ['🐍', '\033[1;31m7\033[0m', '🃏', '💎', '🎲', '🎭', '🎱', '🚫']

    for _ in range(10):
        limpar()

        r1 = random.choice(roleta)
        r2 = random.choice(roleta)
        r3 = random.choice(roleta)

        print('Girando a roleta...\n')
        print(f"[ {r1} ] [ {r2} ] [ {r3} ]\n")

        time.sleep(0.2)

    limpar()

    print('Resultado:\n')
    print(f'({r1}) ({r2}) ({r3})')

    if r1 == r2 == r3:

        if r1 == '🎱':
            print('\033[1;32mJACKPOT\033[0m')
            saldo += 30

        elif r1 == '🚫':
            print('\033[1;33mPERDEU TUDO\033[0m')
            saldo = 0

        else:
            print('!!!\n+ R$ 10,00')
            saldo += 10

    elif (
        (r1 == '🚫' and r2 == '🚫') or
        (r2 == '🚫' and r3 == '🚫') or
        (r1 == '🚫' and r3 == '🚫')
    ):
        print('\033[33mDupla de proibido = - R$ 10,00\033[0m')
        saldo -= 10

    elif r1 == r2 or r1 == r3 or r2 == r3:
        print('\n+ R$ 5,00')
        saldo += 5

    else:
        print('Derrota :(')
        saldo -= valor

    print(f'\nSaldo: R$ {saldo:.2f}')

    time.sleep(0.5)

while True:

    limpar()

    print(menu)

    escolha_menu = input('\nEscolha uma opção: ')

    if escolha_menu == '1':

        while True:

            if saldo < valor:
                print(f'\nValor do giro: R$ {valor:.2f}')
                print('Saldo insuficiente!')
                input('\nPressione ENTER para voltar ao menu...')
                break

            limpar()

            print('ROLETA 🎰')
            print(f'Custo do giro: R$ {valor:.2f}')
            print(f'Saldo atual: R$ {saldo:.2f}\n')

            jogar = input(
                'Pressione ENTER para girar\n'
                'Digite qualquer coisa para voltar ao menu: '
            )

            if jogar != '':
                break

            girar_roleta()

            input('\nPressione ENTER para continuar...')

    elif escolha_menu == '2':

        limpar()

        print('Adicionar saldo')
        print(f'Seu saldo é R$ {saldo:.2f}')

        try:
            add_saldo = float(
                input('Digite "0" para cancelar\nQuanto de saldo deseja adicionar? ')
            )

            if add_saldo == 0:
                print('Cancelado')

            elif add_saldo > 0:
                saldo += add_saldo
                print(f'Seu saldo agora é R$ {saldo:.2f}')

            else:
                print('Saldo inválido!')

        except ValueError:
            print('Digite um valor válido.')

        input('\nPressione ENTER para continuar...')

    elif escolha_menu == '3':

        limpar()

        print(instrucoes)

        input('\nPressione ENTER para continuar...')

    elif escolha_menu == '4':

        limpar()

        print('Obrigado por jogar!')
        break

    else:

        print('Opção inválida!')
        time.sleep(1)
