from gpiozero import DigitalInputDevice

from config import *

#Declarar sensores inflavermelho
sensor1 = DigitalInputDevice(IS1)
sensor2 = DigitalInputDevice(IS2)
sensor3 = DigitalInputDevice(IS3)
sensor4 = DigitalInputDevice(IS4)
sensor5  = DigitalInputDevice(IS5)

#Guarda ultima memoria (imponhe na mamoria o ultimo sensor que foi registrado, apos sair da linha)
ultimo_sensor = 3

#Leitura dos sensores
def ler_sensores():
    return [
        sensor1.value,
        sensor2.value,
        sensor3.value,
        sensor4.value,
        sensor5.value
    ]

#Indendificador de linha ( 0 = preto, 1 = branco)
def ler_linha():
    # declaracao dos sensores na funcao
    global ultimo_sensor
    
    sensores = ler_sensores()
    s5, s4, s3, s2, s1 = sensores # Ordem invertida
    
    # Se os sensores das pontas e o do meio virem preto ao mesmo tempo
    # (Pode ser ajustado para exigir que os 5 leiam 0, dependendo da grossura da fita)
    if s1 == 0 and s2 == 0 and s3 == 0 and s4 == 0 and s5 == 0:
        return "marcacao"
    
    # sensor que idendificou preto
    elif s1 == 0:
        ultimo_sensor = 1
        return "extrema_esquerda"
        
    elif s2 == 0:
        ultimo_sensor = 2
        return "esquerda"
    
    elif s3 == 0:
        ultimo_sensor = 3
        return "centro"
        
    elif s4 == 0:
        ultimo_sensor = 4
        return "direita"
        
    elif s5 == 0:
        ultimo_sensor = 5
        return "extrema_direita"
        
    else:
        return "sem_linha"

#Caso perca a linha
def perdeu_linha():
	return ler_linha() == "sem_linha"

#Mostra valores recebidos dos sensores
def mostrar_sensores():
    print(ler_sensores())

#Retorna ultimo sensor ativo em relacao ao que idendificou
def retornar_ultimo_sensor():
	return ultimo_sensor
