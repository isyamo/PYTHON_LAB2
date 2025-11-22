# Conversion de températures

print("---- Mode de convertion ----")
print("1. Mode Celsius" )
print("2. Mode Fahrenheit_inverse" )
print("3. Quitter")

choix= input(" Entrer votre choix 1 , 2 ou 3 :")

if choix=="1":
    valeur_texte1=input("donner une valeur en Celsius : ")
    Celsius =float(valeur_texte1)
# Première conversion du Celsius 
    Fahrenheit = (Celsius  * 9/5) + 32
    Kelvin = Celsius + 273.15
    print(f"{Celsius }°C = {Fahrenheit}°F = {Kelvin}K")
elif choix=="2":
    valeur_texte2=input("donner une valeur en Fahrenheit : ")
    Fahrenheit_inverse =float(valeur_texte2)
# Seconde conversion du Fahrenheit 
    Celsius_inverse = (Fahrenheit_inverse - 32) *5/9
    Kelvin_inverse = Celsius_inverse + 273.15
    print(f"{Fahrenheit_inverse }°F = {Celsius_inverse}°C = {Kelvin_inverse}K")
elif choix=="3":
    print("Voux avez quitter le programme.")
else:
    print("Choix invalide.Veuiller réssayer.")




