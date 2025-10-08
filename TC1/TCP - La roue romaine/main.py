from pwn import *
import codecs

# Adresse IP et port du serveur à se connecter
server_ip = "challenge01.root-me.org"
server_port = 52021
 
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
    message = codecs.decode(reponseNettoye[1], 'rot_13')
    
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