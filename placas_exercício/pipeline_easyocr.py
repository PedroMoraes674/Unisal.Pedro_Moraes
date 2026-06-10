import easyocr
import re

from utils.preprocessing import preprocessar_placa

reader = easyocr.Reader(
    ['en'],
    gpu=False
)

PADRAO = re.compile(
    r'^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$'
)


def limpar_texto(texto):

    texto = texto.upper()

    texto = texto.replace("BRASIL", "")
    texto = texto.replace("MERCOSUL", "")
    texto = texto.replace("BR", "")

    texto = re.sub(
        r'[^A-Z0-9]',
        '',
        texto
    )

    return texto


def corrigir_mercosul(texto):

    if len(texto) < 7:
        return texto

    texto = list(texto[:7])

    numeros = {
        "O": "0",
        "I": "1",
        "S": "5",
        "B": "8"
    }

    letras = {
        "0": "O",
        "1": "I",
        "5": "S",
        "8": "B"
    }

    pos_letras = [0, 1, 2, 4]
    pos_numeros = [3, 5, 6]

    for p in pos_letras:
        if texto[p] in letras:
            texto[p] = letras[texto[p]]

    for p in pos_numeros:
        if texto[p] in numeros:
            texto[p] = numeros[texto[p]]

    return ''.join(texto)


def ler_placa_easyocr(img):

    proc = preprocessar_placa(img)

    resultado = reader.readtext(
        proc,
        detail=0
    )

    texto = ''.join(resultado)

    texto = limpar_texto(texto)

    texto = corrigir_mercosul(texto)

    if PADRAO.match(texto):
        return texto

    return texto