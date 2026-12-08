def adicionar_personagem():
    with open('personagens.txt', 'a', encoding='utf-8') as personagens:
        while True:
            personagens.write(input('Nome do personagem: ') + '\n')
            parar = input('Adicionar mais? (S ou qualquer opção/N): ').upper()

            if parar == 'N':
                break

def listar_personagens():
    with open('personagens.txt', 'r', encoding='utf-8') as personagens:
        pergunta = input('Exibir lista de personagens? (S/N ou qualquer opção): ').upper()

        if pergunta == 'S':
            while True:
                try:
                    qtd = int(input('Quantos personagens? (0 para todos): '))
                except ValueError:
                    print('Digite um valor valido.')
                    continue
                else:
                    break
                
            
            print()

            if qtd > 0:
                for index, personagem in enumerate(personagens, start=1):
                    if index <= qtd:
                        print(f'{index}: {personagem}'.strip())
            if qtd == 0:
                for index, personagem in enumerate(personagens, start=1):
                    print(f'{index}: {personagem}'.strip())