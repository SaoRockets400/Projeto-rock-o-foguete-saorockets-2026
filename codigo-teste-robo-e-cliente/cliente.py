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
    while True:
        mensagem = cliente.recv(1024).decode()

        if mensagem == "1":
            print("Servidor autorizou iniciar.")

            return True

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

    cliente.send(json.dumps(dados).encode())

    resposta = cliente.recv(1024).decode()

    if resposta != "OK":
        return False

    return True

#Enviar imagem
def enviar_imagem(caminho):
    with open(caminho, "rb") as arquivo:
        while True:
            bloco = arquivo.read(512)

            if not bloco:
                break

            enviado = 0

            while enviado < len(bloco):
                try:
                    quantidade = cliente.send(bloco[enviado:])
                    enviado += quantidade

                except BlockingIOError:
                    sleep(0.01)

    print("Imagem enviada.")
