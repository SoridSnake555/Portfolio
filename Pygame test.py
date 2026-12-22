#Lista de tohas consideradas mal gusto y buen gusto
mal_gusto = ["Wriggle", "Medicine", "Maribel", "Renko", "Mizuchi", "Okina", "Nazrin", "Misumaru"]
buen_gusto = ["Yuuka", "Ran", "Mima", "Shinki", "Yumeko", "Patchouli", "Sekibanki", "Komachi"]

#Ingrese personaje
nombre_personaje = input("Ingrese personaje: ")

#Resultado
if nombre_personaje in mal_gusto:
    print("Mal gusto")
elif nombre_personaje in buen_gusto:
    print("Buen gusto")
else:
    print("Desconocido")

