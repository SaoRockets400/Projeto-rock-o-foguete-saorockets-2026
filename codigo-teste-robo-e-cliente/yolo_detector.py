from ultralytics import YOLO

from config import *

modelo = YOLO(modelo_yolo)

#Indendifica o que esta na foto, e o nomeia
def detectar_objeto(caminho_imagem):
	#imponhe o caminho da imagem
    resultados = modelo(caminho_imagem)
    resultado = resultados[0]
	
	#Identifica o que e
    if len(resultado.boxes) == 0:
        return None

    box = resultado.boxes[0]
	
	#Resultado
    classe = int(box.cls)
    confianca = float(box.conf)

	#Retiorna a classe e nivel de confibialidade do que foi idendificado
    return {
        "objeto": modelo.names[classe],
        "confianca": round(confianca * 100, 2)
    }
