
# Pour utiliser les flux de données en python (.txt, .json, .csv) on utilise les mothodes open(), read(), close()

# Ouvrir un fichier .txt se trouvant dans le dossier du repertoire du projet

f = open('dossier1/test.txt')

datei1 = f.read()

print(f"ceci est mon dossier : {datei1}")

f.close()

# Pour l'encodage on utilise le parametre encoding dans la methode open on specifie utf8 pour l'alphabet latin

f = open('dossier1/test.txt', encoding='utf8')

datei1 = f.read()

print(f"ceci est mon dossier : {datei1}")

f.close()

# Utilisation des cursseurs de fichier tell() pour savoir ou se trouve la position du curseur, seek() pour deplacer le cursseur ou on souhaite dans le fichier

f = open('dossier1/test.txt',encoding='utf8')

datei1 = f.read(8)

print(f"Lecture totalitée du fichier : {datei1}")

print(f.tell())

f.seek(2)

print(f.tell())

f.close()

### Avec les flux de données on a la possibilité de lire plusiers ligne avec plusiers type de methodes

f = open("dossier1/test2.txt", encoding='utf8')

# readline : lis ligne apres ligne
ligne_par_ligne = f.readline()

print("ligne dans fichier avec readline : ", ligne_par_ligne)
# readline avec boucle for

for l in f.readlines():
    print("ligne dans fichier readline boucle for : ", l)

# realines() : cree une liste avec caractere d'echapement \n

f.seek(0)

list_de_ligne_avec_caractere_echapement = f.readlines()

print("ligne dans fichier avec readlines crée une liste avec caractére d'echapement : ", list_de_ligne_avec_caractere_echapement)

# read().splitlines() : retourne une liste sans caractere d'echapement
f.seek(0)

list_de_ligne_sans_caractere_echapement = f.read().splitlines()

print("ligne extrait texte dans une liste dans caractere d'echapement ", list_de_ligne_sans_caractere_echapement)

f.close()

# with est un pipe permetant de securiser automatiquement l'ouverture et la fermeture d'un fichier sans incident
# on alloue la variable qu'ont desire au sein du pipes

with open('dossier1/test2.txt', encoding='utf8') as f :
    datei1 = f.read()
    print("fichier ouvert avec with : ", datei1 )


# il plusieur mode d'utilisation de fichier

# mode = 'w' write, permet d'ecrire dans un fichier tout en le creant a chaque fois

with open('dossier1/test3',mode='w', encoding='utf8') as f :
# utiliser write avec caractere d'echapement
    f.write("je suis entrein d'ecrire un ligne avec la methode write avec caractére d'echapement \n")
    f.write("je suis entrein d'ecrire une autre ligne avec la methode write avec caractére d'echapement \n")
    f.writelines(["je suis entrein d'ecrire une ligne sans caractére d'echapement avec la methode writelines",
                  "je suis entrein d'ecrire une ligne sans caractére d'echapement avec la methode writelines 2",
                  "je suis entrein d'ecrire une ligne sans caractére d'echapement avec la methode writelines 3"])


# mode = 'a' append, permet d'ecrire dans un fichier deja existant sans effacer les données precedente ou de le crée et réecrire a chaque fois en rajoutant les données
with open('dossier1/test3', mode='a', encoding='utf8') as f :
    f.write("\n je suis la nouvelle ligne ecrite avec append")




# mode = 'x' exetend, permet de crée le fichier s'il il n'existe pas deja et d'ecrire dans ce dernier
with open('dossier1/test4', mode='x', encoding='utf8') as f :
    f.write("\n je suis une ligne ajouté pour tester le mode extend ")

# mode = '+' read + write, permet de lire et d'ecrire en meme temp dans le fichier
with open('dossier/test4', mode='+', encoding='utf8') as f :
    f.write("je suis une ligne ecrite avec le mode lect ure ecriture ")