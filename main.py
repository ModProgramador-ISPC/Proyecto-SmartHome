
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'POO-SmartHome'))

try:
    from dominio.usuario import Usuario
    from dao.usuario_dao import UsuarioDao
    print("✅ Módulos de BD cargados correctamente")
    dao = UsuarioDao()
    BD_REAL = True
except ImportError as e:
    print(f"⚠️  Usando memoria temporal: {e}")
    BD_REAL = False
    dao = None

class UsuarioTemporal:
    def __init__(self, dni, nombre, apellido, telefono, rol="usuario"):
        self.dni = dni
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.rol = rol

def main():
    # Crear admin por defecto si no existe
    if BD_REAL:
        try:
            admin = dao.get(99999999)
            if not admin:
                admin_default = Usuario(99999999, "Admin", "Sistema", "000000000", "admin123", "admin")
                dao.create(admin_default)
                print("✅ Admin por defecto creado")
        except:
            print("⚠️  No se pudo crear admin por defecto")
    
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
                if getattr(usuario, 'rol', 'usuario') == "admin":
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
        password = input("Contraseña: ")
        
        if BD_REAL:
            # Verificar si ya existe en BD
            usuario_existente = dao.get(dni)
            if usuario_existente:
                print("Error: Usuario ya registrado")
                return
            
            # Crear en BD real
            nuevo_usuario = Usuario(dni, nombre, apellido, telefono, password, "usuario")
            dao.create(nuevo_usuario)
            print(f"✅ Usuario {nombre} registrado en BD!")
        else:
            # Modo temporal
            nuevo_usuario = UsuarioTemporal(dni, nombre, apellido, telefono, "usuario")
            print(f"Usuario {nombre} registrado (modo temporal)")
        
    except ValueError:
        print("Error: DNI debe ser numérico")
    except Exception as e:
        print(f"Error en registro: {e}")

def iniciar_sesion():
    print("\n--- Inicio de Sesión ---")
    try:
        dni = int(input("DNI: "))
        password = input("Contraseña: ")
        
        if BD_REAL:
            # Buscar en BD real
            usuario = dao.get(dni)
            if usuario:
                # Verificar contraseña (simplificado)
                if hasattr(usuario, 'password') and usuario.password == password:
                    print(f"✅ ¡Bienvenido {usuario.nombre}!")
                    return usuario
                else:
                    print("Error: Contraseña incorrecta")
                    return None
            else:
                print("Error: Usuario no encontrado")
                return None
        else:
            # Modo temporal (sin verificación de password)
            print("Modo temporal - login simplificado")
            return UsuarioTemporal(dni, "Usuario", "Temporal", "000000", "usuario")
        
    except ValueError:
        print("Error: DNI debe ser numérico")
        return None
    except Exception as e:
        print(f"Error en login: {e}")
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
    print(f"Rol: {getattr(usuario, 'rol', 'usuario')}")

def consultar_dispositivos(usuario):
    print(f"\n--- Dispositivos de {usuario.nombre} ---")
    print("Consulta de dispositivos - Integrar con módulo de Marcos")

def gestionar_dispositivos():
    print("\n--- Gestión de Dispositivos (CRUD) ---")
    print("Gestión de dispositivos - Integrar con módulo de Marcos")

def cambiar_rol_usuario():
    print("\n--- Cambiar Rol de Usuario ---")
    if not BD_REAL:
        print("⚠️  Esta función requiere base de datos real")
        return
        
    try:
        dni = int(input("DNI del usuario a modificar: "))
        nuevo_rol = input("Nuevo rol (admin/usuario): ").lower()
        
        if nuevo_rol not in ["admin", "usuario"]:
            print("Error: Rol debe ser 'admin' o 'usuario'")
            return
            
        usuario = dao.get(dni)
        if usuario:
            usuario.rol = nuevo_rol
            dao.update(usuario)
            print(f"✅ Rol de {usuario.nombre} cambiado a {nuevo_rol}")
        else:
            print("Usuario no encontrado")
        
    except ValueError:
        print("Error: DNI debe ser numérico")
    except Exception as e:
        print(f"Error cambiando rol: {e}")

if __name__ == "__main__":
    main()