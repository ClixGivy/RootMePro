from pwn import *
import base64, codecs, zlib, time 
from datas import countvowels, encrypt

# Adresse IP et port du serveur à se connecter
server_ip = "quizz.challenges.pro.root-me.org"
server_port = 6001
 
# Créer un objet pour la communication avec le serveur
client = remote(server_ip, server_port)

try:
    response = client.recv().decode()
    print("Réponse du serveur :", response)

    #Il fallait que la longueur du nom soit un multiple de 26 :)
    maReponse = "aaaaaaaaaaaaaaaaaaaaaaaaaa"
    longueurNom = len(maReponse)
    client.sendline(maReponse)

    #QUESTION 2
    response = client.recv().decode()
    print("Réponse du serveur :", response)
    rep2 = longueurNom
    client.sendline(str(rep2))
    print("[DEBUG] Ma réponse :", rep2)

    #QUESTION 3
    response = client.recv().decode()
    print("Réponse du serveur :", response)
    rep3 = longueurNom*3
    client.sendline(str(rep3))
    print("[DEBUG] Ma réponse :", rep3)

    #QUESTION 4
    response = client.recv().decode()
    print("Réponse du serveur :", response)
    rep4 = response.split("'", 2)
    rep4final = countvowels(rep4[1])
    client.sendline(str(rep4final))
    print("[DEBUG] Ma réponse :", rep4final)

    #QUESTION 5
    response = client.recv().decode()
    print("Réponse du serveur :", response)
    print("[DEBUG] Rep2 : ", str(rep2))
    print("[DEBUG] Rep3 : ", str(rep3))
    print("[DEBUG] Rep4 : ", str(rep4final))

    rep5 = rep2*rep3*rep4final

    print("[DEBUG] Ma réponse :", str(rep5))
    client.sendline(str(rep5))
    response = client.recv().decode()
    print("Réponse du serveur :", response)

    #QUESTION 6
    # response = client.recv().decode()
    # print("Réponse du serveur :", response)
    rep6 = response.split("'", 2)
    print("[DEBUG] Rep6 :", rep6)
    print("[DEBUG] Rep5 :", rep5)
    rep6final = encrypt(rep6[1], rep5)
    print("[DEBUG] Rep6final :", rep6final)
    client.sendline(str(rep6final))
    print("[DEBUG] Ma réponse :", rep6final)

    response = client.recv().decode()
    print("Réponse du serveur :", response)


except Exception as e:
    print("Erreur lors de la connexion au serveur :", e)
 
finally:
    # Fermer la connexion avec le serveur
    client.close()
    print("Connexion fermée.")