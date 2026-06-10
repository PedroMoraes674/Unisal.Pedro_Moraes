import cv2

def detectar_placa(img):

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )

    filtro = cv2.bilateralFilter(
        gray,
        11,
        17,
        17
    )

    bordas = cv2.Canny(
        filtro,
        30,
        200
    )

    contornos, _ = cv2.findContours(
        bordas,
        cv2.RETR_TREE,
        cv2.CHAIN_APPROX_SIMPLE
    )

    contornos = sorted(
        contornos,
        key=cv2.contourArea,
        reverse=True
    )[:20]

    for c in contornos:

        peri = cv2.arcLength(
            c,
            True
        )

        aprox = cv2.approxPolyDP(
            c,
            0.02 * peri,
            True
        )

        if len(aprox) == 4:

            x, y, w, h = cv2.boundingRect(
                aprox
            )

            ratio = w / h

            if 2 < ratio < 6:

                return img[
                    y:y+h,
                    x:x+w
                ]

    return None