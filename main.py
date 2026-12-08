import ManipularLista as M

def menu():
    print()
    print('+' + '='*20 + '+')
    print(' LISTA DE PERSONAGENS')
    print('+' + '='*20 + '+')
    print()

    print('''1- Adicionar personagem.
2- Exibir lista.
3- Sair''')
    print()

while True:
    menu()
    try:
        com = int(input('Opção: '))
    except ValueError:
        print('Digite o número da opção.')
        continue

    match com:
        case 1:
            print('Adicione um personagem!\n')
            M.adicionar_personagem()
        case 2:
            print('Exiba a lista!\n')
            M.listar_personagens()
        case 3:
            print('Saindo... Até mais!')
            break