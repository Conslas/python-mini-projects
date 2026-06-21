#Define the variables of triangle area
base = int(input("Entrez la longueur de la base: "))
hauteur = int(input("Entrez la longueur de la hauteur: "))
measure = input("Entrez l'unité de mesure adéquate: ")


#Convert the measures to the correct unity when it necessary
if measure == "dam" :
    base = base * 10
    hauteur = hauteur * 10
    measure = "m"
elif measure == "hm" :
    base = base * 100
    hauteur = hauteur * 100
    measure = "m"
elif measure == "km" :
    base = base * 1000
    hauteur = hauteur * 1000
    measure = "m"
elif measure == "dm" :
    base = base * 0.1
    hauteur = hauteur * 0.1
    measure = "m"
elif measure == "cm" :
    base = base * 0.01
    hauteur = hauteur * 0.01
    measure = "m"
elif measure == "mm" :
    base = base * 0.001
    hauteur = hauteur * 0.001
    measure = "m"
else:
    measure = "m"  

#Define the formula of triangle  area
triangle_area = ((base * hauteur))/2
print("La surface du triangle est de: " + str(triangle_area))

#Display the data of triangle with his area measure
print("Le triangle de base " + str(base) + measure + " et de hauteur " + str(hauteur) + measure + " possède une surface de: " + str(triangle_area) + "m²")



