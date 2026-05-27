from IPython.display import clear_output

def menu():
    while True:

      escolha = int(input(
      '''
      Bem vindo ao jogo da Forca!

      Nós temos as seguintes opções de modalidade, são elas:

      1 - Animais
      2 - Esporte
      3 - Filmes
      4 - Escolher palavra
      0 - Sair

      '''))

      if escolha in (1,2,3,4,0):
          return escolha
      else:
          clear_output()
          print(f"Escolha um número correspondente ao menu. Você digitou {escolha}, volte e tente de novo.\n")