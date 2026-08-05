from servidor import *
from interface import mostrar, mostrar_imagem
from time import sleep

iniciar_servidor()

esperar_cliente()

enviar_sinal()

mostrar("Robo liberado")

while True:

    dados = receber_dados()

    caminho = receber_imagem(
        dados["nome_imagem"],
        dados["tamanho"]
    )

    mostrar_imagem(caminho)

    mostrar("Tudo recebido!")

    sleep(0.5)
