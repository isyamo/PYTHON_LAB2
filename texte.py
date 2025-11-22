# Analyse de texte utilisateur

print("--- Mot saisie par utilisateur ---" )

mot= input("Veuiller entrer un mot : ")
id(mot)
print(id(mot))

print("---  Longueur du mot  ---" )

longueur= len(mot)
print(longueur)
id(longueur)
print(id(longueur))

print("--- Mettre le mot en majuscule ---" )

majuscule= mot.upper()
print(majuscule)
id(majuscule)
print(id(majuscule)) 

print("--- Metrre le mot en miniscule  ---" )

minuscule= mot.lower()
print(minuscule)
id(minuscule)
print(id(minuscule))

print("---  L'inverse du mot  ---" )

inverse=mot[::-1]
print(inverse)
id(inverse)
print(id(inverse))






