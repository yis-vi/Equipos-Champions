import numpy as np   
import matplotlib.pyplot as plt
equipos=np.loadtxt("equiposChampions.csv", delimiter =",",skiprows=1,usecols=0,dtype=str)
numeros=np.loadtxt("equiposChampions.csv", delimiter =",",skiprows=1,usecols=(2,3,4,5,6),dtype=int)
ganados= numeros[:,0]
empatados=numeros[:,1]
perdidos= numeros[:,2]
goles_favor= numeros[:,3]
goles_contra=numeros[:,4]
puntos_obtenidos= ganados*3 + empatados*1 + perdidos*0
diferencia_de_goles= goles_favor - goles_contra
tabla_de_posiciones =np.column_stack((equipos,puntos_obtenidos,diferencia_de_goles))#asi creo las columnas para la tabla
np.savetxt("tabla_posiciones.csv", tabla_de_posiciones, delimiter=",", fmt="%s", header="equipos,puntos_obtenidos,diferencia_de_goles", comments="")
#fmt="%s este es pa q guarde el dato como tipo string
#header es pa ponerle los titulos a las columnas
#puse comments="" pq me salia al inicio del titulo de la tabla un #

plt.bar(equipos,puntos_obtenidos, color="pink")
plt.title("Total de puntos obtenidos por equipo")
plt.xlabel("Equipos")
plt.ylabel("Puntos")

plt.xticks(rotation=90)# tuve q ponerle rotacion pq los nombres eran tan largos que chocaban

plt.savefig("grafica_puntos.png",
    dpi=300,
    bbox_inches="tight")