import cv2
import os


def mostrar(texto):
    print(texto)


def mostrar_imagem(caminho):

    if os.path.exists(caminho):

        imagem = cv2.imread(caminho)

        cv2.imshow(
            "Imagem recebida",
            imagem
        )

        cv2.waitKey(1000)
        cv2.destroyAllWindows()

    else:

        print("Imagem nao encontrada:", caminho)
