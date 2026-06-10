import os
import cv2
import cv2

def detectar_placa(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.bilateralFilter(gray, 11, 17, 17)
    edges = cv2.Canny(blur, 30, 200)

    contornos, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contornos = sorted(contornos, key=cv2.contourArea, reverse=True)[:30]

    for c in contornos:
        area = cv2.contourArea(c)
        if area < 1000:
            continue

        peri = cv2.arcLength(c, True)
        aprox = cv2.approxPolyDP(c, 0.02 * peri, True)

        if 4 <= len(aprox) <= 8:
            x, y, w, h = cv2.boundingRect(aprox)
            if h == 0:
                continue

            ratio = w / float(h)

            if 1.8 <= ratio <= 7.5:
                return img[y:y+h, x:x+w]

    return None

from pipeline_easyocr import ler_placa_easyocr

PASTA = "dataset"
EXTENSOES = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

os.makedirs("placas_extraidas", exist_ok=True)
os.makedirs("resultados_easyocr", exist_ok=True)

saida_path = "resultados_easyocr/resultado.txt"

with open(saida_path, "w", encoding="utf-8") as saida:
    for nome in sorted(os.listdir(PASTA)):
        if not nome.lower().endswith(EXTENSOES):
            continue

        caminho = os.path.join(PASTA, nome)
        img = cv2.imread(caminho)

        if img is None:
            saida.write(f"{nome} -> ERRO: imagem não carregada\n")
            continue

        placa = detectar_placa(img)

        if placa is None:
            # fallback: tenta OCR na imagem inteira
            texto = ler_placa_easyocr(img)
            saida.write(f"{nome} -> {texto} (fallback imagem inteira)\n")
            continue

        cv2.imwrite(os.path.join("placas_extraidas", nome), placa)

        texto = ler_placa_easyocr(placa)

        if not texto:
            texto = "NAO_LIDO"

        saida.write(f"{nome} -> {texto}\n")
        print(nome, "->", texto)

print("Finalizado.")