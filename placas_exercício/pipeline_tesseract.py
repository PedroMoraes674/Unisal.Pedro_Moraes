import cv2
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe")

from utils.preprocessing import preprocessar_placa

CONFIG = (
    "--oem 3 "
    "--psm 7 "
    "-c tessedit_char_whitelist="
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
)

PADRAO = re.compile(
    r'[A-Z]{3}[0-9][A-Z0-9][0-9]{2}'
)

def ler_placa_tesseract(imagem):

    proc = preprocessar_placa(imagem)

    texto = pytesseract.image_to_string(
        proc,
        config=CONFIG
    )

    texto = re.sub(
        r'[^A-Z0-9]',
        '',
        texto.upper()
    )

    match = PADRAO.search(texto)

    if match:
        return match.group()

    return texto