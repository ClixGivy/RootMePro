# Write Up Challenge Chaine Encodée - TC1

1 - Recevoir la chaine à décoder :

‘‘‘
response = client.recv().decode()
print(response)
‘‘‘

2 - Traiter la réponse :

Nettoyer la réponse serveur : 
‘‘‘
reponseNettoye = response.split("'", 2)
‘‘‘

Traiter la réponse serveur : (décoder en base64) :

‘‘‘
print(
    reponseNettoye
)
message = base64.b64decode(reponseNettoye[1]).decode("utf-8")

print(
    "[DEBUG] Ma réponse :", message
)
‘‘‘

3 - Envoyer la réponse traitée au serveur et recevoir le flag :

‘‘‘
client.sendline(message)

response = client.recv()
print("[DEBUG] Réponse du serveur :", response)
‘‘‘