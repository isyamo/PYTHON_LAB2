# Mini-calculatrice

nombre1_texte = input("Donner le 1er nombre:")
nombre2_texte = input("Donner le 2ème nombre:")

nombre1= float(nombre1_texte)
nombre2= float(nombre2_texte)

print(" ---- Menu d'opération ---- ")
print("1.addition  (+)")
print("2.soustraction (-)")
print("3.mutliplication (*)")
print("4.division (/)")

operation = input("Entrer une opération ( + , - , * , /) : ")

if operation == "+":
    solution = nombre1 + nombre2
    print(f"{nombre1} + {nombre2} = {solution}")
elif operation == "-":
    solution = nombre1 - nombre2
    print(f"{nombre1} - {nombre2} = {solution}")
elif operation == "*":
     solution = nombre1 * nombre2
     print(f"{nombre1} * {nombre2} = {solution}")
elif operation == "/":
    if nombre2 == 0 :
        print ("la division est impossible ")
    else:
        solution = nombre1 / nombre2
        print(f"{nombre1} / {nombre2} = {solution}")
else:
    print("Opération invalide . Veuiller choisir  +,-,*,/ ")

