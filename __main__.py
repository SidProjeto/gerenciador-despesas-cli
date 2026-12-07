import os
from datetime import datetime
from time import sleep

from rich import print
from rich.table import Table

from banco import *
from reportes import *
from validadores import *


def data_brasil(data: str, formato_entrada: str = "%Y-%m-%d"):
    data_obj = datetime.strptime(data, formato_entrada)
    return data_obj.strftime("%d/%m/%Y")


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
                case "0":
                    print("Saindo do Sistema...")
                    sleep(0.5)
                    print("Sistema fechado.")
                    break

                case "1":
                    menu_atual = 2

                case "2":
                    menu_atual = 3

                case "3":
                    menu_atual = 4

                case "4":
                    menu_atual = 5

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
                print(f"Categoria: {categ}")
                desc = validar_descricao(
                    input("Escreva a descrição da despesa: ").strip()
                )
                print()
                valor = validar_valor(float(input("Valor da despesa: R$")))
                print()
                data = validar_data(
                    input("Qual foi a data da despesa (DD/MM/AAAA): ").strip()
                )
                resp = str(input("Deseja adicionar a despesa? [S/N]: ")).strip().upper()
                if resp == "S":
                    print("Adicionando despesa...")
                    inserir_despesa(desc, valor, categ, data)
                    print("Despesa adicionada com sucesso.")
                else:
                    print("Despesa não adicionada.")

                input("Enter para continuar...")
                menu_atual = 1

            except ValueError as e:
                print(e)
                sleep(0.5)
        case 3:
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{'=' * 50}\n{'LISTAGEM DE DESPESAS'.center(50)}\n{'=' * 50}")
            tabela = Table(title="Despesas")
            tabela.add_column("Id")
            tabela.add_column("Descricao")
            tabela.add_column("Valor")
            tabela.add_column("Categoria")
            tabela.add_column("Data")

            for despesa in listar_despesas():
                tabela.add_row(
                    str(despesa["id"]),
                    despesa["descricao"],
                    str(despesa["valor"]),
                    despesa["categoria"],
                    data_brasil(despesa["data"]),
                )
            print(tabela)
            input("Enter para continuar...")
            menu_atual = 1

        case 4:
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{'=' * 50}\n{'BUSCA DE DESPESA POR ID'.center(50)}\n{'=' * 50}")
            id_despesa = validar_id(input("Qual é o id da despesa? "))
            tabela = Table(title="Despesa")
            tabela.add_column("Id")
            tabela.add_column("Descricao")
            tabela.add_column("Valor")
            tabela.add_column("Categoria")
            tabela.add_column("Data")
            id, desc, valor, categ, data = buscar_despesa_por_id(id_despesa).values()
            tabela.add_row(str(id), desc, str(valor), categ, data_brasil(data))
            print(tabela)

            input("Enter para continuar...")
            menu_atual = 1

        case 5:
            desc_nova = None
            valor_novo = None
            categ_nova = None
            data_nova = None
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{'=' * 50}\n{'ATUALIZAR DESPESA'.center(50)}\n{'=' * 50}")
            id_despesa = validar_id(input("Digite o id da despesa: "))
            tabela = Table(title="Despesa")
            tabela.add_column("Id")
            tabela.add_column("Descricao")
            tabela.add_column("Valor")
            tabela.add_column("Categoria")
            tabela.add_column("Data")
            id, desc, valor, categ, data = buscar_despesa_por_id(id_despesa).values()
            tabela.add_row(str(id), desc, str(valor), categ, data_brasil(data))
            print(tabela)
            resp = str(input('Essa é a despesa que deseja atualizar? [S/N]: ')).strip().upper()
            if resp == 'S':

                resp_desc = str(input('Deseja atualizar a descrição? [S/N]: ')).strip().upper()
                if resp_desc == 'S':
                    desc_nova = validar_descricao(input('Nova Descrição: ')).strip()

                resp_valor = str(input('Deseja atualizar o valor? [S/N]: ')).strip().upper()
                if resp_valor == 'S':
                    valor_novo = validar_valor(float(input('Novo Valor: ')))

                resp_categ = str(input('Deseja atualizar a categoria? [S/N]: ')).strip().upper()
                if resp_categ == 'S':
                    print('Escolha a nova categoria:')
                    for num, opc in menu_categ.items():
                        print(f"[ {num} ] {opc}")
                    print()
                    while True:
                        resp_categ = str(input("Digite o número da opção: ")).strip()
                        if resp_categ in menu_categ:
                            categ_nova = menu_categ[resp_categ]
                            break

                resp_data = str(input('Deseja atualizar a Data? [S/N]: ')).strip().upper()
                if resp_data == 'S':
                    data_nova = validar_data(input('Nova Data: ')).strip()

                atualizar_despesa(id, desc_nova, valor_novo, categ_nova, data_nova)
            


            input("Enter para continuar...")
            menu_atual = 1
