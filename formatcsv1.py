import csv

# CSV(Coma Sparated Values) est un format de fichier qui contient des données séparé par des virgules
# il est essentielement utilisé pour traiter des tableaux en exele par exemple ou d'autres applications
# pour utiliser le format CSV il faut l'importer de la bibliotheque python

# Pour lire un format csv on utilise toujours la methode redear

with open('dossier1/titanic.csv') as f :
    lecteur = csv.reader(f)
    # print(next(lecteur, None)) pour lire ligne par ligne et retourne None à la fin

    for i, l in enumerate(lecteur):
        print(f" {i} : {l[1]} - {l[6]} - {l[2]} ")

# Pour ecrire dans un fichier CSV on doit utiliser la methode writer() pour ecrire dans le flux et writerow() une premiere fois pour definire les colons
# de notre fichier et une deuxieme fois avec le nom de la liste en parametre dans la methode writerows


list_guitaristes = [["Dimbag","Darrel","Pantera"],["Muhamed","Suicmaz","Nechrohagist"],["Pablo","Alvarez","Nechrophagist"]]

with open('dossier1/guitariste.csv', mode='w', newline='') as f :
    gt = csv.writer(f)
    gt.writerow(["Prenom","Nom","Band"])
    gt.writerows(list_guitaristes)
