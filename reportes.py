from banco import listar_despesas


def calcular_total_despesas(nome_db: str = "banco.db") -> float:
    despesas = listar_despesas(nome_db)
    total = 0
    for despesa in despesas:
        total += float(despesa["valor"])

    return round(total, 2)


def resumo_por_categoria(nome_db: str = "banco.db") -> list[dict]:
    despesas = listar_despesas(nome_db)
    total_geral = calcular_total_despesas(nome_db)
    agrupamento = {}

    for despesa in despesas:
        categoria = despesa["categoria"]
        valor = float(despesa["valor"])

        if categoria not in agrupamento:
            agrupamento[categoria] = {
                "categoria": categoria,
                "total": 0.0,
                "quantidade": 0,
                "percentual": 0.0,
            }

        agrupamento[categoria]["total"] += valor
        agrupamento[categoria]["quantidade"] += 1

    resultado = []

    for dados in agrupamento.values():
        total_categoria = round(dados["total"], 2)

        if total_geral > 0:
            percentual = round((dados["total"] / total_geral) * 100, 2)

        else:
            percentual = 0.0

        item_resumo = {
            "categoria": dados["categoria"],
            "total": total_categoria,
            "quantidade": dados["quantidade"],
            "percentual": percentual,
        }

        resultado.append(item_resumo)

    resultado.sort(key=lambda item: item["total"], reverse=True)

    return resultado


def resumo_por_mes(nome_db: str = "banco.db") -> list[dict]:
    despesas = listar_despesas(nome_db)
    agrupamento = {}

    for despesa in despesas:
        data_iso = str(despesa["data"]).strip()
        mes_ano = data_iso[3:10]
        valor = float(despesa["valor"])

        if mes_ano not in agrupamento:
            agrupamento[mes_ano] = {"mes": mes_ano, "total": 0.0, "quantidade": 0}

        agrupamento[mes_ano]["total"] += valor
        agrupamento[mes_ano]["quantidade"] += 1

    resultado = []

    for dados in agrupamento.values():
        item_resumo = {
            "mes": dados["mes"],
            "total": round(dados["total"], 2),
            "quantidade": dados["quantidade"],
        }
        resultado.append(item_resumo)

    resultado.sort(
        key=lambda item: f"{item['mes'][3:7]}/{item['mes'][0:2]}", reverse=True
    )
    return resultado


def resumo_estatistico(nome_db: str = "banco.db"):
    despesas = listar_despesas(nome_db)

    if not despesas:
        return {
            "quantidade": 0,
            "total": 0.0,
            "media": 0.0,
            "maior": None,
            "menor": None,
        }

    total = 0.0
    maior_despesa = despesas[0]
    menor_despesa = despesas[0]

    for despesa in despesas:
        valor = float(despesa["valor"])
        total += valor

        if valor > float(maior_despesa["valor"]):
            maior_despesa = despesa

        if valor < float(menor_despesa["valor"]):
            menor_despesa = despesa

    quantidade = len(despesas)
    media = total / quantidade

    return {
        "quantidade": quantidade,
        "total": round(total, 2),
        "media": round(media, 2),
        "maior": maior_despesa,
        "menor": menor_despesa,
    }


print(resumo_estatistico())
