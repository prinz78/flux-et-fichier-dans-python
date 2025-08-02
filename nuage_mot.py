#Exercice  nuage de mot

# ouvrir le fichier texte en creant des variables dans le scoop Globale

list_mot_fichier_txt = []
dict_mots_range_json= {}
list_mot_interdit = ["est","de","qui","dans","un","du","à","pour","le"]
iteration_mot = 0

with open('dossier1/exemplle_nuage_mot.txt', encoding='utf8') as f :
    car = f.read()
#   Recuperation des mots dans la liste
    list_mot_fichier_txt = car.split()
    print(list_mot_fichier_txt)

#   Calculer la frequence des mots
    for i, m in enumerate(list_mot_fichier_txt):
        dict_mots_range_json[i] = m
        print(dict_mots_range_json)
        if m not in list_mot_interdit:
            #print(f"iteration : {iteration_mot}, mot : {m}  ")
            iteration_mot = 0
            for j, t in enumerate(list_mot_fichier_txt) :

                if m == list_mot_fichier_txt[j]:
                    iteration_mot += 1
#            dict_mots_range_json[iteration_mot] = m


    print("Resultat : ", dict_mots_range_json)



#        dict_mots_range_json[i]=m
#       print(dict_mots_range_json)