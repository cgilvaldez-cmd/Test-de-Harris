# -*- coding: utf-8 -*-
"""
Created on Tue Sep  2 20:24:42 2025

@author: Carlos Gil
"""

import string

def preg(ss=''):

  ban = 1

  while ban == 1:

    res = input(ss+ ' : ')

    if res == '0' or res == '1':

      ban = 0

  return int(res)

preguntas= '''
DOMINANCIA DE LA MANO
1.- Tirar la pelota
2.- Sacar punta a un lapicero
3.- Clavar un clavo
4.- Cepillarse los dientes
5.- Girar el pomo de la puerta
6.- Sonarse
7.- Utilizar las tijeras
8.- Cortar con un cuchillo
9.- Peinarse
10.- Escribir
DOMINANCIA DEL PIE
11.- Dar una patada a un balón
12.- Escribir una letra con el pie
13.- Saltar a la pata coja unos 10 metros
14.- Mantener el equilibrio sobre un pie
15.- Subir un escalón
16.- Girar sobre un pie
17.- Sacar un balón de algún rincón o debajo de una silla
18.- Conducir un balón unos 10 mts.
19.- Elevar una pierna sobre una mesa o silla.
20.- Pierna que adelantas al desequilibrarte adelante
DOMINANCIA DEL OJO
21.- Sighting (cartón de 15 x 25 con un agujero en el centro de 0,5 cm diamétro)
22.- Telescopio ( tubo largo de cartón )
23.- Caleidoscopio - Cámara de fotos
DOMINANCIA DEL OÍDO
24.- Escuchar en la pared
25.- Coger el teléfono
26.- Escuchar en el suelo
'''

preguntas = preguntas.split('\n')

preguntas = preguntas[1:]

print(preguntas)

print('\n\nIntroduzca 0 - si lo hace con la mano izquierda o 1 - mano derecha\n\n')

print(preguntas[0])

suma = 0

for i in range(1,11):

  res = preg(preguntas[i])

  suma = suma + res

print(suma)

preguntas = preguntas[1:]

print('\n\nIntroduzca 0 - si lo hace con la mano izquierda o 1 - mano derecha\n\n')

print(preguntas[0])

suma = 0

for i in range(11,21):

  res = preg(preguntas[i])

  suma = suma + res

print(suma)

preguntas = preguntas[1:]

print('\n\nIntroduzca 0 - si lo hace con la mano izquierda o 1 - mano derecha\n\n')

print(preguntas[0])

suma = 0

for i in range(21,24):

  res = preg(preguntas[i])

  suma = suma + res

print(suma)

preguntas = preguntas[1:]

print('\n\nIntroduzca 0 - si lo hace con la mano izquierda o 1 - mano derecha\n\n')

print(preguntas[0])

suma = 0

for i in range(24,27):

  res = preg(preguntas[i])

  suma = suma + res

print(suma)

