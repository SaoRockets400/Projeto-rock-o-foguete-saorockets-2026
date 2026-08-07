from linha import mostrar_sensores
from time import sleep

print("Iniciando leitura dos sensores...")
print("Lembrete: 0 = Preto, 1 = Branco (conforme configurado em linha.py)")
print("Pressione Ctrl+C para encerrar.\n")

while True:
    mostrar_sensores()
    sleep(0.5)
