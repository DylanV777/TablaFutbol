pj = 0
pg = 0
pe = 0
pp = 0
gf = 0
gc = 0
dg = 0

partidos = int(input("Ingrese la cantidad de partidos jugados del junior: "))


for i in range(1, partidos +1):
    golesf = int(input("¿Cuántos goles anotó el yuyu?"))
    golesc = int(input("Cuantos goles le anotaron? "))
    pj += 1
    gf += golesf
    gc += golesc
    dg = gf - gc
    if golesf > golesc:
        pg += 1
    elif golesc > golesf:
        pp += 1
    else:
        pe =+ 1
    print(f"El marcador fue {golesf} - {golesc}")
print()

print(f"Partidos jugados: {partidos}")
print(f"Partidos ganados {pg}")
print(f"Partidos empatados: {pe}")
print(f"Partidos perdidos: {pp}")
print(f"Goles a favor: {gf}") 
print(f"Goles en contra: {gc}")
print(f"Diferencia de goles: {dg}")


##Texto y cuantas palabras tiene



# texto = input("Digite su texto: ")

# contador = 0
# en_palabra = False

# for caracter in texto:
#     if caracter != " " and en_palabra == False:
#         contador += 1
#         en_palabra = True
#     elif caracter == " ":
#         en_palabra = False
# print("El numero de palabras es", contador)

#ffsfsfsfsfsfs


#mcsvmdfdf