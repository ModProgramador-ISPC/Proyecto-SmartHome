

class Usuario:
    def __init__(self, dni, nombre, apellido, telefono, rol="usuario"):
        self.dni = dni
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.rol = rol

# Base de datos en memoria
usuarios = []
dispositivos = []

def main():
    # Crear admin por defecto
    admin = Usuario(99999999, "Admin", "Sistema", "000000000", "admin")
    usuarios.append(admin)
    
    while True:
        print("\n=== SISTEMA SMART HOME ===")
        print("1. Registro de usuario estándar")
        print("2. Inicio de sesión")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            registrar_usuario_estandar()
        elif opcion == "2":
            usuario = iniciar_sesion()
            if usuario:
                if usuario.rol == "admin":
                    menu_admin(usuario)
                else:
                    menu_usuario_estandar(usuario)
        elif opcion == "3":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción inválida")

def registrar_usuario_estandar():
    print("\n--- Registro de Usuario Estándar ---")
    try:
        dni = int(input("DNI: "))
        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        telefono = input("Teléfono: ")
        
        # Verificar si ya existe
        for usuario in usuarios:
            if usuario.dni == dni:
                print("Error: Usuario ya registrado")
                return
        
        # Crear usuario estándar
        nuevo_usuario = Usuario(dni, nombre, apellido, telefono, "usuario")
        usuarios.append(nuevo_usuario)
        print(f"Usuario {nombre} registrado exitosamente!")
        
    except ValueError:
        print("Error: DNI debe ser numérico")

def iniciar_sesion():
    print("\n--- Inicio de Sesión ---")
    try:
        dni = int(input("DNI: "))
        
        for usuario in usuarios:
            if usuario.dni == dni:
                print(f"¡Bienvenido {usuario.nombre}!")
                return usuario
        
        print("Error: Usuario no encontrado")
        return None
        
    except ValueError:
        print("Error: DNI debe ser numérico")
        return None

def menu_usuario_estandar(usuario):
    while True:
        print(f"\n--- Menú Usuario: {usuario.nombre} ---")
        print("1. Consultar datos personales")
        print("2. Consultar dispositivos")
        print("3. Cerrar sesión")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            consultar_datos_personales(usuario)
        elif opcion == "2":
            consultar_dispositivos(usuario)
        elif opcion == "3":
            break
        else:
            print("Opción inválida")

def menu_admin(usuario):
    while True:
        print(f"\n--- Panel Administrador ---")
        print("1. Gestionar dispositivos (CRUD)")
        print("2. Cambiar rol de usuario")
        print("3. Cerrar sesión")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            gestionar_dispositivos()
        elif opcion == "2":
            cambiar_rol_usuario()
        elif opcion == "3":
            break
        else:
            print("Opción inválida")

def consultar_datos_personales(usuario):
    print(f"\n--- Tus Datos Personales ---")
    print(f"DNI: {usuario.dni}")
    print(f"Nombre: {usuario.nombre} {usuario.apellido}")
    print(f"Teléfono: {usuario.telefono}")
    print(f"Rol: {usuario.rol}")

def consultar_dispositivos(usuario):
    print(f"\n--- Dispositivos de {usuario.nombre} ---")
    if dispositivos:
        for i, disp in enumerate(dispositivos, 1):
            print(f"{i}. {disp}")
    else:
        print("No hay dispositivos registrados")

def gestionar_dispositivos():
    while True:
        print("\n--- Gestión de Dispositivos (CRUD) ---")
        print("1. Crear dispositivo")
        print("2. Listar dispositivos")
        print("3. Actualizar dispositivo")
        print("4. Eliminar dispositivo")
        print("5. Volver")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            nombre = input("Nombre del dispositivo: ")
            dispositivos.append(nombre)
            print(f"Dispositivo '{nombre}' creado")
        elif opcion == "2":
            print(f"\n--- Todos los Dispositivos ---")
             if dispositivos:
                for i, disp in enumerate(dispositivos, 1):
                    print(f"{i}. {disp}")
            else:
                print("No hay dispositivos registrados")
        elif opcion == "3":
            if dispositivos:
                print("Dispositivos:")
                for i, disp in enumerate(dispositivos, 1):
                    print(f"{i}. {disp}")
                try:
                    idx = int(input("Número a actualizar: ")) - 1
                    if 0 <= idx < len(dispositivos):
                        nuevo_nombre = input("Nuevo nombre: ")
                        dispositivos[idx] = nuevo_nombre
                        print(f"Dispositivo actualizado a '{nuevo_nombre}'")
                    else:
                        print("Número inválido")
                except ValueError:
                    print("Debe ingresar un número")
            else:
                print("No hay dispositivos para actualizar")
        elif opcion == "4":
            if dispositivos:
                print("Dispositivos:")
                for i, disp in enumerate(dispositivos, 1):
                    print(f"{i}. {disp}")
                try:
                    idx = int(input("Número a eliminar: ")) - 1
                    if 0 <= idx < len(dispositivos):
                        eliminado = dispositivos.pop(idx)
                        print(f"Dispositivo '{eliminado}' eliminado")
                    else:
                        print("Número inválido")
                except ValueError:
                    print("Debe ingresar un número")
            else:
                print("No hay dispositivos para eliminar")
        elif opcion == "5":
            break
        else:
            print("Opción inválida")

def cambiar_rol_usuario():
    print("\n--- Cambiar Rol de Usuario ---")
    try:
        dni = int(input("DNI del usuario: "))
        nuevo_rol = input("Nuevo rol (admin/usuario): ").lower()
        
        if nuevo_rol not in ["admin", "usuario"]:
            print("Error: Rol debe ser 'admin' o 'usuario'")
            return
            
        for usuario in usuarios:
            if usuario.dni == dni:
                usuario.rol = nuevo_rol
                print(f"Rol de {usuario.nombre} cambiado a {nuevo_rol}")
                return
        
        print("Usuario no encontrado")
        
    except ValueError:
        print("Error: DNI debe ser numérico")

if __name__ == "__main__":
    main()