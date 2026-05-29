#import os
from functions.menu import menu_principal,menu_dificuldade;
from functions.jogar_forca import jogar_forca

while True:
    play = input("Bem vindo ao jogo da forca\n1 - Jogar\n0 - Sair\n->")
    if play.isdigit() and len(play) == 1:
        if play == '0':
            break
        elif play == '1':
            jogar_forca(menu_principal(),menu_dificuldade())
        else:
            print("Opção não encontrada.")
    else:
        print("Digite apenas as opções disponíveis!")
