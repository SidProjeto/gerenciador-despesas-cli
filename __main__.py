import os
from time import sleep

from rich import print

from telas import *

menu_atual = 1
while True:
    criar_tabela_despesas()
    match menu_atual:
        case 0:
            print("Saindo do Sistema...")
            sleep(0.5)
            print("Sistema fechado.")
            break
        
        case 1:
            sleep(0.3)
            os.system("cls" if os.name == "nt" else "clear")
            menu_atual = tela_menu()

        case 2:
            sleep(0.3)
            os.system("cls" if os.name == "nt" else "clear")
            menu_atual = tela_cadastro()
        case 3:
            os.system("cls" if os.name == "nt" else "clear")
            menu_atual = tela_listar()

        case 4:
            os.system("cls" if os.name == "nt" else "clear")
            menu_atual = tela_buscar()

        case 5:
            os.system("cls" if os.name == "nt" else "clear")
            menu_atual = tela_atualizar()
