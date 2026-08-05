import cv2
import os
from datetime import datetime

from config import *

#Funcao para tirar uma foto com a webcam
def tirar_foto():
    os.makedirs(pasta_imagens, exist_ok=True)
    camera = cv2.VideoCapture(0)
    ret, frame = camera.read()

    if not ret:
        print("Erro ao capturar imagem.")
        camera.release()
        return None

    nome = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")
    caminho = os.path.join(pasta_imagens, nome)
    cv2.imwrite(caminho, frame)
    camera.release()

    return caminho
