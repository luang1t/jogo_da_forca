from functions.menu import menu
from IPython.display import clear_output
from random import choice

banco_de_palavras = {
    'Animais' : ['Pato','Cavalo','Peixe'],
    'Esporte' : ['Futebol','Boxe','Natação'],
    'Filmes'  : ['Titanic','Nemo','Panico']
}

while True:
    escolha_jogador = menu()
    if escolha_jogador == 0:
        print("Saindo do game...")
        break

    elif escolha_jogador == 1:
        tentativas = 0
        palavra = choice(banco_de_palavras['Animais']).upper()
        lista_template = ['_' for _ in range(len(palavra))]
        lista_letras_usadas = list()

        while (tentativas !=6 ) and (palavra != "".join(lista_template)):

            print(" ".join(lista_template))
            letra_chutada = input(f"{tentativas+1}º tentativa\nDigite uma letra:")[0].upper()
            clear_output()

            if(letra_chutada in palavra) and (letra_chutada not in lista_letras_usadas):
                for indice, letra_real in enumerate(palavra):
                    if letra_real == letra_chutada:
                        lista_template[indice] = letra_chutada
                        print("Acertou")

            elif letra_chutada in (lista_letras_usadas or palavra):
                continue

            else:
                print(f"Você errou, tem ainda mais {6-(tentativas+1)} tentativas.")
                lista_letras_usadas.append(letra_chutada)
                tentativas+=1

        if "".join(lista_template) == palavra:
            print("Win")
            continue
        else:
            print(f'''
            Você perdeu =(
            A resposta certa era {palavra.capitalize()}.
            Suas tentativas foram {lista_letras_usadas}
            ''')
            continue


    elif escolha_jogador == 2:
        tentativas = 0
        palavra = choice(banco_de_palavras['Esportes']).upper()
        lista_template = ['_' for _ in range(len(palavra))]
        lista_letras_usadas = list()

        while (tentativas !=6 ) and (palavra != "".join(lista_template)):

            print(" ".join(lista_template))
            letra_chutada = input(f"{tentativas+1}º tentativa\nDigite uma letra:")[0].upper()
            clear_output()

            if(letra_chutada in palavra) and (letra_chutada not in lista_letras_usadas):
                for indice, letra_real in enumerate(palavra):
                    if letra_real == letra_chutada:
                        lista_template[indice] = letra_chutada
                        print("Acertou")

            elif letra_chutada in (lista_letras_usadas or palavra):
                continue

            else:
                print(f"Você errou, tem ainda mais {6-(tentativas+1)} tentativas.")
                lista_letras_usadas.append(letra_chutada)
                tentativas+=1

        if "".join(lista_template) == palavra:
            print("Win")
            continue
        else:
            print(f'''
            Você perdeu =(
            A resposta certa era {palavra.capitalize()}.
            Suas tentativas foram {lista_letras_usadas}
            ''')
            continue

    elif escolha_jogador == 3:
        tentativas = 0
        palavra = choice(banco_de_palavras['Filmes']).upper()
        lista_template = ['_' for _ in range(len(palavra))]
        lista_letras_usadas = list()

        while (tentativas !=6 ) and (palavra != "".join(lista_template)):

            print(" ".join(lista_template))
            letra_chutada = input(f"{tentativas+1}º tentativa\nDigite uma letra:")[0].upper()
            clear_output()

            if(letra_chutada in palavra) and (letra_chutada not in lista_letras_usadas):
                for indice, letra_real in enumerate(palavra):
                    if letra_real == letra_chutada:
                        lista_template[indice] = letra_chutada
                        print("Acertou")

            elif letra_chutada in (lista_letras_usadas or palavra):
                continue

            else:
                print(f"Você errou, tem ainda mais {6-(tentativas+1)} tentativas.")
                lista_letras_usadas.append(letra_chutada)
                tentativas+=1

        if "".join(lista_template) == palavra:
            print("Win")
            continue

        else:
            print(f'''
            Você perdeu =(
            A resposta certa era {palavra.capitalize()}.
            Suas tentativas foram {lista_letras_usadas}
            ''')
            continue

    elif escolha_jogador == 4:
        tentativas = 0
        palavra = input("Digite uma palavra para começarmos.").upper()
        lista_template = ['_' for _ in range(len(palavra))]
        lista_letras_usadas = list()

        while (tentativas !=6 ) and (palavra != "".join(lista_template)):

            print(" ".join(lista_template))
            letra_chutada = input(f"{tentativas+1}º tentativa\nDigite uma letra:")[0].upper()
            clear_output()

            if(letra_chutada in palavra) and (letra_chutada not in lista_letras_usadas):
                for indice, letra_real in enumerate(palavra):
                    if letra_real == letra_chutada:
                        lista_template[indice] = letra_chutada
                        print("Acertou")

            elif letra_chutada in (lista_letras_usadas or palavra):
                continue

            else:
                print(f"Você errou, tem ainda mais {6-(tentativas+1)} tentativas.")
                lista_letras_usadas.append(letra_chutada)
                tentativas+=1

        if "".join(lista_template) == palavra:
            print("Win")
            continue
        
        else:
            print(f'''
            Você perdeu =(
            A resposta certa era {palavra.capitalize()}.
            Suas tentativas foram {lista_letras_usadas}
            ''')
            continue