from time import sleep

from cliente import *
from linha import *
from motores import *
from cor import identificar_cor
from camera import tirar_foto
from yolo_detector import detectar_objeto



while True:

    estado = ler_linha()


    # ==========================
    # Seguidor de linha normal
    # ==========================

    if estado == "centro":

        frente()


    elif estado == "esquerda":

        curva_esquerda()


    elif estado == "direita":

        curva_direita()


    elif estado == "extrema_esquerda":

        curva_esquerda()


    elif estado == "extrema_direita":

        curva_direita()



    # ==========================
    # Perdeu a linha
    # ==========================

    elif estado == "sem_linha":

        parar()

        print("Linha perdida")

        # tenta achar cor
        cor = identificar_cor()


        if cor != "desconhecida":

            print("Cor encontrada:", cor)


            # tira foto
            caminho = tirar_foto()


            # manda para YOLO
            resultado = detectar_objeto(caminho)


            if resultado:

                objeto = resultado["objeto"]
                confianca = resultado["confianca"]

            else:

                objeto = "desconhecido"
                confianca = 0



            # envia informacoes
            enviado = enviar_dados(
                cor,
                objeto,
                confianca,
                caminho
            )


            if enviado:

                enviar_imagem(caminho)

                print("Dados enviados")

                continue



        else:

            print("Nenhuma cor encontrada")


            # ======================
            # Recuperacao da linha
            # ======================

            ultimo = retornar_ultimo_sensor()


            if ultimo <= 2:

                print("Procurando esquerda")

                curva_esquerda()


            elif ultimo >= 4:

                print("Procurando direita")

                curva_direita()


            else:

                print("Procurando frente")

                frente()



    sleep(0.05)
