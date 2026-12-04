# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciudades= ('Barcelona', 'Sevilla', 'Granada', 'Bilbao', 'Donosti')
print(ciudades[2])
print(ciudades[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
numero = (1,2,3,4,3,5,3,6,6,7,3,8,9,0,1)
cantidad3 = numero.count(3)
print(cantidad3)

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def ordenar(tupla):
    return sorted(tupla)

print(ordenar((1,3,4,2)))
