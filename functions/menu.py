from random import choice
def menu_principal():
    banco_de_palavras = {
    'Animais' : ['Pato','Cavalo','Peixe'],
    'Esportes' : ['Futebol','Boxe','Natação'],
    'Filmes'  : ['Titanic','Nemo','Panico']
    }
    while True:
        escolha = input(
        '''

        Nós temos as seguintes opções de modalidade, são elas:

        1 - Animais
        2 - Esportes
        3 - Filmes
        4 - Escolher palavra
        0 - Sair

        ''')

        if escolha.isdigit() and len(escolha) == 1:
                match escolha:
                    case '1':
                        palavra = choice(banco_de_palavras['Animais']).upper()
                        return palavra
                    case '2':
                        palavra = choice(banco_de_palavras['Esportes']).upper()
                        return palavra
                    case '3':
                        palavra = choice(banco_de_palavras['Filmes']).upper()
                        return palavra
                    case '4':
                        while True:
                            palavra = input("Digite a palavra: ")
                            if palavra.isalpha() and len(palavra) > 0:
                                return palavra.upper()
                            else:
                                print("Digite apenas caracteres.")
                    case '0':
                        print("Obrigado por jogar!")
                        break            
        else:
            print("Digite apenas numeros e de 1 até 4!")

def menu_dificuldade():
    while True:
        escolha_dificuldade = input(
        '''
        Escolha sua dificuldade:
        1 - Fácil(10 tentativas)
        2 - Médio(6 tentativas)
        3 - Difícil(3 tentativas)
        4 - Escolha sua tentativas
        ''')
        if escolha_dificuldade.isdigit():
            match escolha_dificuldade:
                case '1':
                    return 10
                case '2':
                    return 6
                case '3':
                    return 3
                case '4':
                    while True:
                        escolha_dificuldade_escrito = input("Digite o numero de tentativas")
                        if escolha_dificuldade_escrito.isdigit() and len(escolha_dificuldade_escrito) >= 1:
                            return int(escolha_dificuldade_escrito)
                        else:
                            print("Digite apenas numeros, e que sejam maiores ou igual a 1.")
        else:
            print("Digite apenas numeros e de 1 até 4!")        