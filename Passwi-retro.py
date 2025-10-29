import json
import os

# Ruta del archivo donde se guardarán las contraseñas
data_folder = "data"
os.makedirs(data_folder, exist_ok=True)
file_path = os.path.join(data_folder, "passwords.json")

# Contraseña maestra para acceder al programa
CONTRASENA_MAESTRA = "1234"

# Si el archivo no existe, lo crea con un diccionario vacío
if not os.path.exists(file_path):
    with open(file_path, 'w') as f:
        json.dump({}, f, indent=4)

# Cargar las contraseñas desde el archivo
def cargar_datos():
    with open(file_path, 'r') as f:
        return json.load(f)

# Guardar las contraseñas en el archivo
def guardar_datos(data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)

# Agregar una nueva contraseña
def agregar_contraseña():
    sitio = input("\nNombre del sitio: ").strip().lower()
    contraseña = input("Contraseña: ").strip()

    if not sitio or not contraseña:
        print("\n[!] No se permiten campos vacíos.")
        return

    datos = cargar_datos()
    datos[sitio] = contraseña
    guardar_datos(datos)
    print(f"\n[✓] Contraseña guardada para '{sitio}'.")

# Buscar una contraseña por nombre del sitio
def buscar_contraseña():
    sitio = input("\nNombre del sitio a buscar: ").strip().lower()
    datos = cargar_datos()

    if sitio in datos:
        print(f"\n[✓] Contraseña para '{sitio}': {datos[sitio]}")
    else:
        print(f"\n[!] No se encontró una contraseña para '{sitio}'.")

# Menú principal
def menu():
    while True:
        print("""
====== PASSWI ======
1. Agregar contraseña
2. Buscar contraseña
3. Salir
""")
        opcion = input("Elegí una opción (1-3): ").strip()

        if opcion == '1':
            agregar_contraseña()
        elif opcion == '2':
            buscar_contraseña()
        elif opcion == '3':
            print("\nHasta luego 👋")
            break
        else:
            print("\n[!] Opción no válida. Probá de nuevo.")

# Verificar contraseña maestra antes de iniciar
def iniciar_programa():
    print("\nBienvenido a PASSWI")
    intento = input("Ingresá la contraseña(1234): ").strip()
    if intento != CONTRASENA_MAESTRA:
        print("\n[!] Contraseña incorrecta. Acceso denegado.")
        return
    menu()

# Iniciar el programa
if __name__ == '__main__':
    iniciar_programa()
