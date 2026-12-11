
# ==========================================
# PROGRAMA DE GESTION DE MASCOTAS
# PROGRAMACION TRADICIONAL
# ==========================================

# Funcion para registrar los datos de la mascota
def registrar_mascota():
    print("\n=== REGISTRO DE MASCOTA ===")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion registrada
def mostrar_mascota(nombre, especie, edad):
    print("\n=== INFORMACION DE LA MASCOTA ===")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
print("SISTEMA DE GESTION DE MASCOTAS")

# Registro de dos mascotas
nombre1, especie1, edad1 = registrar_mascota()
nombre2, especie2, edad2 = registrar_mascota()

# Mostrar la informacion de las mascotas
mostrar_mascota(nombre1, especie1, edad1)
mostrar_mascota(nombre2, especie2, edad2)

print("\nRegistro finalizado correctamente.")
