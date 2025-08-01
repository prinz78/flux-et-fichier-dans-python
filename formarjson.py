import json

# JSON(JavaScript Object Notation) est un fprmat de fichier sêcialement fait pour recuperer
# les API(Application Programing Interfac) d'un serveur pour echanger ou afficher des information comme la meteo par exemple.

# recuperation des donnes format JSON autant que chaine de caractere et les convertire en dictionaire avec la methode loads()
# le format booleen en JavaScript Object Notation s'ecrit en miniscule par ex true


datei = '{"nom": "Darrel", "prenom": "dimbag", "age": 22, "guitar": true}'

recuperation_donnees_json_caractere = json.loads(datei)

print("recuperqtion JSON chaine de caractere avec la methodde loads()", recuperation_donnees_json_caractere)
print(type(recuperation_donnees_json_caractere))

# Recuperation des données pure objet java script d'un fichier JSON les traiter dans un dictionaire

with open('dossier1/datei.json') as f :
    recuperation_donnees_json_fichier = json.load(f)
    print("recuperation des données d'un fichier JSON pour les concertire en dictionaire", recuperation_donnees_json_fichier)
    print(type(recuperation_donnees_json_fichier))

# pour ecrire des données d'un dictionaire et les convertire en format JSON dans une variable

datei1 = {"nom": "Darrel", "prenom": "dimbag", "age": 22, "guitar": True}

ecriture_donnees_dict_caractere = json.dumps(datei1)

print("Ecriture de données dictionaire et les convertissant en JSON : ", ecriture_donnees_dict_caractere)
print(type(ecriture_donnees_dict_caractere))

# pour ecrire des données d'un dictionaire et les convertire en format JSON dans un fichier(il faut specifier le mode ecriture 'w')

with open('dossier1/datei_ecriture.json', mode='w') as f :
    datei_ecri = {"nom": "Darrel", "prenom": "dimbag", "age": 22, "guitar": True}
    json.dump(datei_ecri, f)