lista = []
n = int(input("¿Cuántos números vas a poner? "))

for i in range(n):
    numero = int(input("Número " + str(i + 1) + ": "))
    lista.append(numero)

lista.sort()

print("Los números ordenados son:", lista)
