from pwn import *
import base64, codecs, zlib, time 

# Adresse IP et port du serveur à se connecter
server_ip = "challenge01.root-me.org"
server_port = 52022
 
# Créer un objet pour la communication avec le serveur
client = remote(server_ip, server_port)

try:
    response = client.recv().decode()
    print(response)
    # print("Réponse du serveur :", response)

    reponseNettoye = response.split("'", 2)
    print(
        reponseNettoye[1]
    )
    message = base64.b64decode(reponseNettoye[1])

    print(
        "[DEBUG] Ma réponse :", zlib.decompress(message), message
    )

    client.sendline(zlib.decompress(message))
    response = client.recv()
    print("[DEBUG] Réponse du serveur :", response)

    for i in range(4):
        nouvelleReponse = response.split(b"'", 2)
        nouvelleReponseDecompress = base64.b64decode(nouvelleReponse[1])

        print(nouvelleReponse[1])
        client.sendline(zlib.decompress(nouvelleReponseDecompress))
        response = client.recv()
        print("[DEBUG] Réponse du serveur :", response)


except Exception as e:
    print("Erreur lors de la connexion au serveur :", e)
 
finally:
    # Fermer la connexion avec le serveur
    client.close()
    print("Connexion fermée.")