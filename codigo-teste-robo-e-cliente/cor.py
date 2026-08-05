from gpiozero import OutputDevice, DigitalInputDevice
from time import perf_counter, sleep

from config import *

#Declarar sensores de cor
cs0 = OutputDevice(CS0)
cs1 = OutputDevice(CS1)
cs2 = OutputDevice(CS2)
cs3 = OutputDevice(CS3)

cout = DigitalInputDevice(COUT)

#Frequencia em 100% do sensor
cs0.on()
cs1.on()

#Mede a frequencia da cor
def medir_rgb(s2_estado, s3_estado, tempo = tempo_cor):
    if s2_estado:
        cs2.on()
        
    else:
        cs2.off()

    if s3_estado:
        cs3.on()
        
    else:
        cs3.off()

    sleep(0.02)

    pulsos = 0
    inicio = perf_counter()

    while perf_counter() - inicio < tempo:

        if cout.wait_for_active(timeout = tempo):
            pulsos += 1
            cout.wait_for_inactive(timeout = tempo)

    return pulsos

#Le a frequencia
def ler_rgb():
    vermelho = medir_rgb(False, False)
    verde = medir_rgb(True, True)
    azul = medir_rgb(False, True)

    return vermelho, verde, azul

def dentro(valor, minimo, maximo):
    return (minimo - margem_cor) <= valor <= (maximo + margem_cor)

#Retorna a cor comforme a frequencia
def identificar_cor():
    r, g, b = ler_rgb()

    if DEBUG:
        print(f"R={r} G={g} B={b}")

    # Vermelho
    if (
        dentro(r, *COR_VERMELHO["R"]) and
        dentro(g, *COR_VERMELHO["G"]) and
        dentro(b, *COR_VERMELHO["B"])
    ):
        return "vermelho"

    # Verde
    elif (
        dentro(r, *COR_VERDE["R"]) and
        dentro(g, *COR_VERDE["G"]) and
        dentro(b, *COR_VERDE["B"])
    ):
        return "verde"

    # Azul
    elif (
        dentro(r, *COR_AZUL["R"]) and
        dentro(g, *COR_AZUL["G"]) and
        dentro(b, *COR_AZUL["B"])
    ):
        return "azul"

    else:
        return "desconhecida"
