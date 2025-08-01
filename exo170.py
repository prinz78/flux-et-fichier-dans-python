

# exercice d'encryptage

tab_caractere = " "

with open('dossier1/fich-base.txt', encoding='utf8') as f:
    tab_caractere = f.read()
    tab_caractere = tab_caractere[::-1]
    print(tab_caractere)



with open('dossier1/fich-encrypt.txt', mode ='w', encoding='utf8') as f :
    f.write(tab_caractere)
    tab_caractere =tab_caractere[::-1]

with open('dossier1/fich-dec.txt', mode ='w', encoding='utf8') as f :
    f.write(tab_caractere)




