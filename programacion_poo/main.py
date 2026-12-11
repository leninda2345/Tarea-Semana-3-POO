
# ==========================================
# PROGRAMA PRINCIPAL
# PROGRAMACION ORIENTADA A OBJETOS
# ==========================================

# Importar la clase Mascota
from mascota import Mascota

print("SISTEMA DE GESTION DE MASCOTAS - POO")

# Crear dos objetos de la clase Mascota
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)

# Mostrar informacion de la primera mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostrar informacion de la segunda mascota
mascota2.mostrar_informacion()
mascota2.hacer_sonido()

print("\nPrograma finalizado correctamente.")
