#age_str =input("Quel age as-tu ?")
# print("Tu as saisi :", age_str, "->" , type(age_str))

#age= int(age_str)
#print("Après conversion : ", age, "->", type(age) ) 

try :
    age = int(input("Quel age as-tu ? "))
    print(f"Dans 5 ans tu aura {age+5} ans")
except ValueError:
    print("Saisie invalide, merci d'enter un entier") 