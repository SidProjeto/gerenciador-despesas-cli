import os
from time import sleep

from banco import *
from reportes import *
from validadores import *

menu_prin = {
    "1": "Cadastrar despesa",
    "2": "Listar despesas",
    "3": "Buscar despesa por ID",
    "4": "Atualizar despesa",
    "5": "Excluir despesa",
    "6": "Relatórios",
    "0": "Sair",
}
menu_categ = {
    "1": "Moradia",
    "2": "Alimentação",
    "3": "Transporte",
    "4": "Saúde",
    "5": "Educação",
    "6": "Finanças",
    "7": "Lazer",
    "8": "Outros",
}
menu_atual = 1
while True:
    criar_tabela_despesas()
    match menu_atual:
        case 1:
            sleep(0.3)
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{'=' * 50}\n{'GERENCIADOR DE DESPESA'.center(50)}\n{'=' * 50}")

            for num, opc in menu_prin.items():
                print(f"[ {num} ] {opc}")
            print()

            resp_menu = str(input("Digite a opção: ")).strip()
            match resp_menu:
                case "1":
                    menu_atual = 2

                case _:
                    print("Opção invalida. Tente novamente.")

        case 2:
            categ = ""
            sleep(0.3)
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{'=' * 50}\n{'CADASTRO DE DESPESA'.center(50)}\n{'=' * 50}")
            print("Escolha uma das categorias abaixo:")
            for num, opc in menu_categ.items():
                print(f"[ {num} ] {opc}")
            print()
            while True:
                resp_categ = str(input("Digite o número da opção: ")).strip()
                if resp_categ in menu_categ:
                    categ = menu_categ[resp_categ]
                    break

                else:
                    print("Opção invalida. Tente novamente.")

            os.system("cls" if os.name == "nt" else "clear")
            try:
                desc = validar_descricao(
                    input("Escreva a descrição da despesa: ").strip()
                )
                print()
                valor = validar_valor(float(input("Valor da despesa: R$")))
                print()
                data = validar_data(
                    input("Qual foi a data da despesa (DD/MM/AAAA): ").strip()
                )
                print("Adicionando despesa...")
                inserir_despesa(desc, valor, categ, data)
                print("Despesa adicionada com sucesso.")
                menu_atual = 1

            except ValueError as e:
                print(e)
                sleep(0.5)

            
