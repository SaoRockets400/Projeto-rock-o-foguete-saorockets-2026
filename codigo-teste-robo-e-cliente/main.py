from time import sleep

from cliente2 import *
from linha import *
from motores import *
from cor import identificar_cor
from camera import tirar_foto
from yolo_detector import detectar_objeto


# Conecta no servidor
conectar()

# Espera autorizacao
esperar_inicio()

print("Robo iniciado!")


while True:

    print("Iniciando modo de navegação rápida...")
    
    # ==========================
    # Laço interno: Apenas navegação e recuperação (Rápido)
    # ==========================
    while True:
        estado = ler_linha()

        if estado == "marcacao":
            parar()
            print("Marcação detectada! Parando para análise.")
            break # Sai do laço interno de navegação

        # ==========================
        # Seguidor de linha normal
        # ==========================
        if estado == "centro":
            frente()

        elif estado == "esquerda":
            correcao_fina_esquerda() # Correção sutil

        elif estado == "direita":
            correcao_fina_direita() # Correção sutil

        elif estado == "extrema_esquerda":
            giro_esquerdo() # Correção agressiva (função que criamos anteriormente)

        elif estado == "extrema_direita":
            giro_direito() # Correção agressiva

        elif estado == "sem_linha":
            ultimo = retornar_ultimo_sensor()
            if ultimo <= 2:
                giro_esquerdo()
            elif ultimo >= 4:
                giro_direito()
            else:
                frente()
                
        sleep(0.01) # Pequeno delay apenas para não sobrecarregar a CPU do Raspberry Pi


    # ==========================
    # Fora do laço interno: Processamento pesado (Lento)
    # ==========================
    print("Iniciando rotina de visão computacional...")
    
    cor = identificar_cor()

    if cor != "desconhecida":
        print("Cor encontrada:", cor)
        caminho = tirar_foto()
        resultado = detectar_objeto(caminho)

        if resultado:
            objeto = resultado["objeto"]
            confianca = resultado["confianca"]
        else:
            objeto = "desconhecido"
            confianca = 0

        enviado = enviar_dados(cor, objeto, confianca, caminho)
        
        if enviado:
            enviar_imagem(caminho)
            print("Dados enviados com sucesso.")
    else:
        print("Nenhuma cor encontrada na marcação.")

    # ==========================
    # Ponto Crítico: Sair da marcação
    # ==========================
    # Após processar tudo, o robô ainda está em cima da fita preta. 
    # Precisamos forçar ele a andar um pouco para frente antes de voltar ao laço de navegação.
    
    print("Saindo da marcação e retomando rota...")
    frente()
    sleep(5) # Tempo suficiente para os sensores passarem da fita preta cruzada (ajuste conforme a velocidade do seu motor)
    
    # O código chega ao fim do while principal e recomeça o laço interno de navegação
