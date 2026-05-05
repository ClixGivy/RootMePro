from math import sqrt
from pwn import *
import base64, codecs, zlib, time 

# Adresse IP et port du serveur à se connecter
server_ip = "challenge01.root-me.org"
server_port = 52018
 
# Créer un objet pour la communication avec le serveur
client = remote(server_ip, server_port)

try:
    response = client.recv().decode()
    print("Réponse du serveur :", response)

    # equation = response.split("please:", 2)
    # x_un_equation = equation[1].split(".x²", 2)
    # x_deux_equation = equation[1].split(".x¹", 2)
    # racine_x_un = 0

    # if list(x_un_equation[0])[1] == "-":
    #     racine_x_un = -sqrt(int(x_un_equation[0]))
    # else:
    #     racine_x_un = sqrt(int(x_un_equation[0]))

    # print(
    #     equation[1]
    # )
    # print(
    #     x_un_equation[0]
    # )

    # print(
    #     "racine : ", racine_x_un
    # )
    

    # print(
    #     x_deux_equation[0][:1]
    #     x_deux_equation[0], ", racine : ", sqrt(int(x_deux_equation[0]))
    # )

    # message = base64.b64decode(reponseNettoye[1])

    # print(
    #     "[DEBUG] Ma réponse :", zlib.decompress(message), message
    # )


except Exception as e:
    print("Erreur lors de la connexion au serveur :", e)
 
finally:
    # Fermer la connexion avec le serveur
    client.close()
    print("Connexion fermée.")