from gpiozero import Device, Motor
from gpiozero.pins.lgpio import LGPIOFactory

from config import *

Device.pin_factory = LGPIOFactory()

#Declarar motores
motor_direito = Motor(
    forward=IN1,
    backward=IN2,
    enable=ENA
)

motor_esquerdo = Motor(
    forward=IN3,
    backward=IN4,
    enable=ENB
)

#Direcoes
def frente():
    motor_esquerdo.forward(velocidade_frente)
    motor_direito.forward(velocidade_frente)


def parar():
    motor_esquerdo.stop()
    motor_direito.stop()
    
    # Adicione estas funções no seu arquivo de motores

def giro_esquerdo():
    # Para a roda esquerda e acelera a direita (curva muito mais fechada)
    motor_esquerdo.stop() 
    motor_direito.forward(velocidade_frente)

def giro_direito():
    # Para a roda direita e acelera a esquerda
    motor_esquerdo.forward(velocidade_frente)
    motor_direito.stop()
    
# Correção fina para os sensores intermediários (s2 e s4)
# O multiplicador (ex: 0.7 ou 0.8) mantém a roda girando, mas ligeiramente mais devagar.
# Você precisará ajustar esse valor flutuante de acordo com a tensão da sua bateria.

def correcao_fina_esquerda():
    motor_esquerdo.forward(velocidade_frente * 0.7) 
    motor_direito.forward(velocidade_frente)

def correcao_fina_direita():
    motor_esquerdo.forward(velocidade_frente)
    motor_direito.forward(velocidade_frente * 0.7)
