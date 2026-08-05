import socket
import json
import os

from interface import mostrar, mostrar_imagem
from config import *

#Inicia o servidor
def iniciar_servidor():
    global servidor

    os.makedirs(pasta_imagens, exist_ok=True)

    servidor = socket.socket(
        socket.AF_BLUETOOTH,
        socket.SOCK_STREAM,
        socket.BTPROTO_RFCOMM
    )

    servidor.bind((MAC_servidor, porta))
    servidor.listen(1)
    mostrar("Servidor iniciado.")

#Encontrar o cliente
def esperar_cliente():
    global cliente

    mostrar("Esperando cliente...")
    cliente, endereco = servidor.accept()
    mostrar(f"Cliente conectado: {endereco}")

#Envia "1" ao cliente
def enviar_sinal():
    cliente.send("1".encode())
    mostrar("Sinal enviado.")

#Recebe os dados do cliente
def receber_dados():
    dados = cliente.recv(1024).decode()
    dados = json.loads(dados)

    mostrar(f"Cor: {dados['cor']}")
    mostrar(f"Objeto: {dados['objeto']}")
    mostrar(f"Confianca: {dados['confianca']}")

    #Autoriza o cliente a enviar a imagem
    cliente.send("OK".encode())

    return dados


#Receber foto do cliente
def receber_imagem(nome, tamanho):
    caminho = os.path.join(
        pasta_imagens,
        nome
    )

    with open(caminho, "wb") as arquivo:
        recebidos = 0

        while recebidos < tamanho:
            bloco = cliente.recv(1024)
            arquivo.write(bloco)
            recebidos += len(bloco)

    mostrar(f"Imagem '{caminho}' recebida.")

    return caminho
