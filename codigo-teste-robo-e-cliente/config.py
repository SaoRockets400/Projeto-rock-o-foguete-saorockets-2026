#Pinos do motor(L298N)
ENA = 18
IN1 = 17
IN2 = 27

ENB = 24
IN3 = 22
IN4 = 23

#Velocidade dos motores
velocidade_frente = 0.60
velocidade_curva = 0.45
velocidade_procura = 0.35
velocidade_extrema = 1

#Pinos do sensor inflavermelho
IS1 = 4
IS2 = 16
IS3 = 20
IS4 = 21
IS5 = 25 

#Pinos do sensor de cor
CS0 = 5
CS1 = 6
CS2 = 13
CS3 = 19
COUT = 26

#Cores idendificaveis
margem_cor = 50

CORES_SENSOR = [
    "vermelho",
    "verde",
    "azul"
]

#Cores com RGB
COR_VERMELHO = {
    "R": (2000, 2060),
    "G": (900, 930),
    "B": (950, 1200)
}

COR_VERDE = {
    "R": (1400, 1450),
    "G": (1600, 1650),
    "B": (1200, 1250)
}

COR_AZUL = {
    "R": (750, 800),
    "G": (1000, 1050),
    "B": (1670, 1720)
}

#Tempos das coisas 
tempo_cor = 0.10
tempo_giro = 0.40
tempo_confirmacao = 0.20

#Diretorios
pasta_imagens = "/home/saorockets/project_rock/imagens"
modelo_yolo = "/home/saorockets/project_rock/modelo/yolov8n.pt"

#IP servidor
MAC_servidor = "B8:27:EB:A9:AD:CA"
porta = 1
cliente = None

#Indendificador de bug
DEBUG = True
