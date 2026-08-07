import socket
import json
import os
from time import sleep

from config import *

#Conecta com o servidor
def conectar():
    global cliente

    cliente = socket.socket(
        socket.AF_BLUETOOTH,
        socket.SOCK_STREAM,
        socket.BTPROTO_RFCOMM
    )

    print("Conectando ao servidor...")

    cliente.connect((MAC_servidor, porta))

    print("Conectado!")

#Espera o servidor mandar 1
def esperar_inicio():
    def esperar_inicio():

    while True:

        try:

            resposta = cliente.recv(1024).decode()

            return resposta

        except Exception:

            print("Servidor indisponível.")

            conectar()

#Retorna ao servidor em json informacoes
def enviar_dados(cor, objeto, confianca, caminho):

    tamanho = os.path.getsize(caminho)

    dados = {
        "cor": cor,
        "objeto": objeto,
        "confianca": confianca,
        "nome_imagem": os.path.basename(caminho),
        "tamanho": tamanho
    }

    while True:

        try:

            cliente.send(dados.encode())

            return

        except Exception:

            print("Servidor indisponível.")

            conectar()

#Enviar imagem
def enviar_imagem(caminho):

    while True:

        try:

            with open(caminho, "rb") as f:

                while True:

                    bloco = f.read(4096)

                    if not bloco:
                        break

                    cliente.send(bloco)

            return

        except Exception:

            print("Servidor indisponível.")

            conectar()
