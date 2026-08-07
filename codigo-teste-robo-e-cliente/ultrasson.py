"""
ultrassonico.py
Módulo para leitura não-bloqueante do Sensor Ultrassônico HC-SR04.
"""

from gpiozero import DistanceSensor
from time import sleep

# Tenta importar os pinos configurados no arquivo config.py
try:
    from config import TRIG, ECHO, DISTANCIA_OBSTACULO
except ImportError:
    # Valores padrão de segurança caso ainda não tenha atualizado o config.py
    TRIG = 12
    ECHO = 7
    DISTANCIA_OBSTACULO = 0.15  # 15 cm (em metros)

# Inicialização do sensor ultrassônico
# max_distance em metros (2.0m cobre bem o raio de atuação do robô)
sensor_ultrassonico = DistanceSensor(echo=ECHO, trigger=TRIG, max_distance=2.0)


def ler_distancia_m() -> float:
    """Retorna a distância medida em metros."""
    return round(sensor_ultrassonico.distance, 2)


def ler_distancia_cm() -> float:
    """Retorna a distância medida em centímetros."""
    return round(sensor_ultrassonico.distance * 100, 1)


def obstaculo_proximo(limite_m: float = DISTANCIA_OBSTACULO) -> bool:
    """
    Verifica se existe algum objeto mais perto que a distância limite.
    
    :param limite_m: Limite em metros para considerar como obstáculo.
    :return: True se detectou obstáculo próximo, False caso contrário.
    """
    return sensor_ultrassonico.distance <= limite_m


# Bloco de teste individual do módulo
if __name__ == "__main__":
    print("--- Testando Sensor Ultrassônico (Pressione Ctrl+C para sair) ---")
    try:
        while True:
            dist_cm = ler_distancia_cm()
            bloqueado = obstaculo_proximo()
            status = "⚠️ OBSTÁCULO DETECTADO!" if bloqueado else "✅ Caminho Livre"
            print(f"Distância: {dist_cm} cm | Status: {status}")
            sleep(0.2)
    except KeyboardInterrupt:
        print("\nTeste encerrado.")