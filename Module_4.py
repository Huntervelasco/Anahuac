import numpy as np



#funciones para sacar area:
def area_cuadrado(l):
    return l ** 2

def area_triangulo(b, a):
    return (b * a) / 2

def area_rectangulo(a,b):
    return a * b

def area_circulo(r):
    return np.pi * r**2

def area_esfera(r):
    return 4 * np.pi * r**2

def area_cilindro(r,a):
    return 2 * (np.pi * r * a) + 2 * (np.pi*r**2)

#def area_piramide(): #Para el area de piramide no encontré una formula coherente con los parametros
    #print("No salió")

def prisma_rectangular(ancho, longitud, altura):
    #area superficial total
    return 2 * (ancho*longitud + ancho*altura + longitud*altura)



#funciones para sacar volumen:

def cubo_volumen(lado):
    return lado**3

def cilindro_volumen(radio, altura):
    return np.pi * radio**2 * altura

#def piramide_volumen(ancho, longitud, altura):
    #return

    #COMENTARIO: Para sacar el volumen de la piramide es 1/3 * area de la base *altura
    #Realmente no necesitamps los parametros ancho longitud y altura

def piramide_volumen(area_base, altura):
    return 1/3 * area_base * altura

def prisma_r_volumen(ancho, longitud, altura):
    return ancho * longitud * altura

def esfera_volumen(radio):
    return 4/3 * np.pi * radio**3

def cono_volumen(radio, altura):
    return 1/3 * np.pi * radio**2 * altura






areas = {
    "cuadrado": area_cuadrado(5),
    "triangulo": area_triangulo(3,4),
    "rectangulo": area_rectangulo(3,4),
    "circulo": area_circulo(3),
    "esfera": area_esfera(3),
    "cilindro": area_cilindro(3,8),
    "prisma rectangular": prisma_rectangular(3,8,3),
}


volumenes = {
    "Cubo": cubo_volumen(5),
    "Cilindro": cilindro_volumen(4,3),
    "Piramide": piramide_volumen(3,4),
    "Prisma rectangular": prisma_rectangular(3,8, 6),
    "Esfera": esfera_volumen(3),
    "Cono": cono_volumen(3,8)
}




for figura, area in areas.items():
    print(figura, ":", area)


print("\nVolumenes:")

for figura, volumen in volumenes.items():
    print(figura, ":", volumen)
    
