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


def confirmar_sn(msg):
    while True:
        resp = str(input(f"{msg} [S/N]: ")).strip().upper()
        if resp in ("S", "N"):
            return resp

        else:
            print("Opção Inválida. Digite S ou N. ")

def tabela_despesa(listar: bool = False, buscar: bool = False):
    try:
        tabela = Table(title="Despesas")
        tabela.add_column("Id")
        tabela.add_column("Descricao")
        tabela.add_column("Valor")
        tabela.add_column("Categoria")
        tabela.add_column("Data")
        if listar:
            despesas = listar_despesas()
            if not despesas:
                return 'Não existe despesas'
            
            for despesa in despesas:
                tabela.add_row(
                    str(despesa["id"]),
                    despesa["descricao"],
                    str(despesa["valor"]),
                    despesa["categoria"],
                    data_brasil(despesa["data"]),
                )
        if buscar:
            id_despesa = validar_id(input("Digite o id da despesa: "))
            tabela.title = 'Despesa'
            despesa = buscar_despesa_por_id(id_despesa)
            if despesa is None:
                return 'Despesa não encontrada!'
                
            else:
                id_item, desc, valor, categ, data = despesa.values()
                tabela.add_row(str(id_item), desc, str(valor), categ, data_brasil(data))

        return (tabela, id_item) if buscar else tabela

    except (ValueError, TypeError, RuntimeError):
        raise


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


def tela_menu():
    menu_atual = 1
    print(f"{'=' * 50}\n{'GERENCIADOR DE DESPESA'.center(50)}\n{'=' * 50}")

    for num, opc in menu_prin.items():
        print(f"[ {num} ] {opc}")
    print()

    resp_menu = str(input("Digite a opção: ")).strip()
    match resp_menu:
        case "0":
            menu_atual = 0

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

    return menu_atual


def tela_cadastro():
    categ = ""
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
        valor = validar_valor(float(input("Valor da despesa (use . para centavos, ex: 25.50): R$").replace(',','.')))
        print()
        data = validar_data(
            input("Qual foi a data da despesa (DD/MM/AAAA): ").strip()
        )
        resp = confirmar_sn("Deseja adicionar a despesa?")
        
        if resp == "S":
            print("Adicionando despesa...")
            inserir_despesa(desc, valor, categ, data)
            print("Despesa adicionada com sucesso.")
        else:
            print("Despesa não adicionada.")

        

    except (ValueError, TypeError, RuntimeError) as e:
        print(e)

    input("Enter para continuar...")
    return 1

def tela_listar():
    print(f"{'=' * 50}\n{'LISTAGEM DE DESPESAS'.center(50)}\n{'=' * 50}")
    try:
        tabela = tabela_despesa(listar=True)
        print(tabela)

    except (ValueError, TypeError, RuntimeError) as e:
        print(e)

    input("Enter para continuar...")
    return 1

def tela_buscar():
    print(f"{'=' * 50}\n{'BUSCA DE DESPESA POR ID'.center(50)}\n{'=' * 50}")
    try:
        resultado = tabela_despesa(buscar=True)
        if isinstance(resultado, str):
            print(resultado)

        else:
            print(resultado[0])

    except (ValueError, TypeError, RuntimeError) as e:
        print(e)

    input("Enter para continuar...")
    return 1

def tela_atualizar():
    desc_nova = None
    valor_novo = None
    categ_nova = None
    data_nova = None
    
    print(f"{'=' * 50}\n{'ATUALIZAR DESPESA'.center(50)}\n{'=' * 50}")
    try:
        resultado = tabela_despesa(buscar=True)
        if isinstance(resultado, str):
            print(resultado)
            input("Enter para continuar...")
            return 1

        else:
            tabela, id_despesa = resultado
            print(tabela)

        resp = confirmar_sn('Essa é a despesa que deseja atualizar?')
        if resp == 'S':

            resp_desc = confirmar_sn('Deseja atualizar a descrição?')
            if resp_desc == 'S':
                desc_nova = validar_descricao(input('Nova Descrição: ')).strip()

            resp_valor = confirmar_sn('Deseja atualizar o valor?')
            if resp_valor == 'S':
                valor_novo = validar_valor(float(input('Novo Valor (use . para centavos, ex: 25.50): ').replace(',','.')))

            resp_categ = confirmar_sn('Deseja atualizar a categoria?')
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
                    print("Opção inválida. Tente novamente.")

            resp_data = confirmar_sn('Deseja atualizar a Data?')
            if resp_data == 'S':
                data_nova = validar_data(input('Nova Data (DD/MM/AAAA): ')).strip()
            
            resp_atualizar = confirmar_sn('Deseja atualizar a despesa?')
            if resp_atualizar == 'S':
                
                atualizar_despesa(id_despesa, desc_nova, valor_novo, categ_nova, data_nova)
                print('Despesa Atualizada com sucesso!')

            else:
                print('Despesa não atualizada.')

    except (ValueError, TypeError, RuntimeError) as e:
        print(e)

    input("Enter para continuar...")
    return 1