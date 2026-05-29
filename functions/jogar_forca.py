def jogar_forca(palavra:str,tentativa_maximas:int = 6):

    # Iniciando as variáveis

    lista_letras_usadas = list() #Lista para armazenar as variáveis ja usadas.
    lista_template = ['_' for _ in range(len(palavra))] #Criando uma lista para representar a estética da forca.
    tentativas = tentativa_maximas #Armazenando quantas tentativas o jogador vai ter. 

    # Condição de existencia do jogo
    # Laço de repetição continua enquanto a palavra in game for diferente da junção de todos as letras que compõem a palavra acertada pelo jogador.
    # E se o numero de tentativas for superior a 0.

    while (palavra != "".join(lista_template) and (tentativas > 0)): 
        print("\n"+" ".join(lista_template))
        print(f"Tentativas restantes: {tentativas}")
        print(f"Letras já usadas: {lista_letras_usadas}")

        while True:
            chute = input("Digite aqui seu chute: ").upper()
            if chute.isalpha() and len(chute) == 1:
                print(f"{chute} - Válido")
                break 
            else:
                print("Digite apenas um caractere.\nCaracteres especiais e numeros não são permitidos.")

        if chute in lista_letras_usadas:
            print("Essa letra já foi usada, tente novamente!")
            continue
        else:    
            lista_letras_usadas.append(chute)

        if chute in palavra:
            for index,letra_real in enumerate(palavra):
                if letra_real == chute:
                    lista_template[index] = chute
            print(lista_template)
        else:
            tentativas-=1

    if "_" not in lista_template:
        print("Vitória")
    else:
        print("Derrota.")    
   