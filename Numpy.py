import numpy as np

voti = np.random.randint(10,100,size= (6,5))
print("Dati originali \n", voti)

print ("\n Shape:", voti.shape)
print("Tipo di dato:", voti.dtype)

print("\n Prima riga:", voti[0])
print("\n Prima colonna", voti[:,0])
print("\n Sotto-matrice:\n", voti[:2,:3])

view = voti[:2,:2]
copy = voti[:2,:2].copy

view[0,0] = 999
print("\n Dopo modifica della view: \n", voti)
print("\n La Copy resta in variata \n", copy)

reshaped = voti.reshape(3, 10)
print("\n Array reshaped in 3x10: \n", reshaped)

print("\n Iterazione su ogni elemento con nditer:" )
for x in np.nditer(voti):
    print(int(x), end= " ")
print()

extra = np.random.randint(10,100, size= (6,2))
unito = np.hstack((voti,extra))
print("\n Array unito con nuove colonne: \n", unito)

split = np.split(unito, 2)
print("\n Array diviso in due blocchi \n", split[0], "\n", split[1])

mask = voti > 50
print("\n Valori maggiori di 50:\n", voti[mask])

ordinati = np.sort(voti, axis=1)
print("\n Dati ordinati per riga \n:", ordinati)

radici = np.sqrt(voti)
print("\n Radici quadrate di ogni elemento: \n", radici)



