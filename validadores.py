from datetime import datetime
from math import isinf, isnan


def validar_descricao(desc: str) -> str:
    if not isinstance(desc, str):
        raise TypeError('A descrição deve ser um texto')
    desc = desc.strip()
    if not desc:
        raise ValueError('A descrição não pode estar vazia.')

    if len(desc) > 150:
        raise ValueError(f'A descrição excedeu o limite de 150 caracteres( enviado - {len(desc)} ).')
    
    return desc


def validar_valor(valor: float) -> float:
    if not isinstance(valor, (int,float)) or isinstance(valor, bool):
        raise TypeError('O valor deve ser inteiro ou real.')
    
    valor = float(valor)

    if isnan(valor) or isinf(valor):
        raise ValueError('O valor deve ser um número finito.')
    
    if valor <= 0:
        raise ValueError('O valor deve ser maior que 0.')

    return round(valor, 2)


def validar_categoria(categ: str) -> str:
    if not isinstance(categ, str):
        raise TypeError('A categoria deve ser um texto.')
    
    categ = categ.strip()

    if not categ:
        raise ValueError('A categoria não pode estar vazia.')

    if len(categ) > 50:
        raise ValueError(f'A categoria excedeu o limite de 50 caracteres( enviado - {len(categ)} ).')

    return categ.capitalize()


def validar_data(data: str, formato_entrada: str = '%d/%m/%Y') -> str:
    if not isinstance(data, str):
        raise TypeError('A data deve ser um texto.')
    
    data = data.strip()
    if not data:
        raise ValueError('A data não pode estar vazia.')

    try:
        data_obj = datetime.strptime(data, formato_entrada)

    except ValueError as e:
        raise ValueError('Data invalida. Use o formato DD/MM/AAAA (ex: 01/01/2000)') from e

    return data_obj.strftime('%Y-%m-%d')

def validar_id(id: str) -> int:
    if isinstance(id, bool):
        raise TypeError('O id deve ser um valor inteiro.')
    
    try: 
        id = int(id)

    except ValueError as e:
        raise ValueError('Id invalido.') from e

    if id <= 0:
        raise ValueError('O id não pode ser menor que 1.')

    return id