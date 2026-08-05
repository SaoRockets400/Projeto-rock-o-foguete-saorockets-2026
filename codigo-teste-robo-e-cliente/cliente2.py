import socket
import json
import os
from time import sleep
from config import *

#conecta ao servidor
def conectar():
    global cliente

    while True:
        try:
            print("Tentando conectar ao servidor...")

            cliente = socket.socket(
                socket.AF_BLUETOOTH,
                socket.SOCK_STREAM,
                socket.BTPROTO_RFCOMM
            )

            cliente.connect((MAC_servidor, porta))

            print("Servidor conectado!")
            return

        except Exception as e:
            print(f"Servidor indisponível ({e})")
            print("Tentando novamente em 3 segundos...")

            sleep(3)

#espera o servidor retornar 1
def esperar_inicio():

    while True:

        try:

            resposta = cliente.recv(1024).decode()

            return resposta

        except Exception:

            print("Servidor indisponível.")

            conectar()

#envia dados em json para o servidorz
def enviar_dados(dados):

    while True:

        try:

            cliente.send(dados.encode())

            return

        except Exception:

            print("Servidor indisponível.")

            conectar()

#envia imagens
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
