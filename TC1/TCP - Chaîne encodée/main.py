from pwn import *
import base64

# Adresse IP et port du serveur à se connecter
server_ip = "challenge01.root-me.org"
server_port = 52023
 
# Créer un objet pour la communication avec le serveur
client = remote(server_ip, server_port)

try:
    response = client.recv().decode()
    print(response)
    # print("Réponse du serveur :", response)

    reponseNettoye = response.split("'", 2)
    print(
        reponseNettoye
    )
    message = base64.b64decode(reponseNettoye[1]).decode("utf-8")
    
    print(
        "[DEBUG] Ma réponse :", message
    )
    client.sendline(message)

    response = client.recv()
    print("[DEBUG] Réponse du serveur :", response)

    
 
except Exception as e:
    print("Erreur lors de la connexion au serveur :", e)
 
finally:
    # Fermer la connexion avec le serveur
    client.close()
    print("Connexion fermée.")