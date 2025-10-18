from dominio.usuario import Usuario
from dominio.dispositivo import Dispositivo
from dao.usuario_dao import UsuarioDao
from dao.dispositivo_dao import DispositivoDao
from dao.habitacion_dao import HabitacionDao
from dao.tipo_dao import TipoDao

usuario_dao = UsuarioDao()
dispositivo_dao = DispositivoDao()
habitacion_dao = HabitacionDao()
tipo_dao = TipoDao()

def main():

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
                if str(usuario.rol) == "1":  # admin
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

        if usuario_dao.get(dni):
            print("Error: Usuario ya registrado")
            return

        nuevo_usuario = Usuario(dni, nombre, apellido, telefono, password, 2)
        usuario_dao.create(nuevo_usuario)
        print(f"Usuario {nombre} registrado exitosamente!")

    except ValueError:
        print("Error: DNI debe ser numérico")

def iniciar_sesion():
    print("\n--- Inicio de Sesión ---")
    try:
        dni = int(input("DNI: "))
        password = input("Contraseña: ")
        usuario = usuario_dao.get(dni)
        if usuario and usuario.password == password:
            print(f"¡Bienvenido {usuario.nombre}!")
            return usuario
        print("Error: Usuario no encontrado o contraseña incorrecta")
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
            consultar_dispositivos()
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
    print(f"Rol: {'admin' if str(usuario.rol) == '1' else 'usuario'}")

def consultar_dispositivos():
    print(f"\n--- Dispositivos Registrados ---")
    dispositivos = dispositivo_dao.get_all()
    if dispositivos:
        for i, disp in enumerate(dispositivos, 1):
            print(f"{i}. {disp.nombre} - {disp.marca} - {disp.modelo} - {'Encendido' if disp.estado else 'Apagado'}")
    else:
        print("No hay dispositivos registrados")

def consultar_habitaciones():
    print(f"\n--- Elija el numero de la habitacion ---")
    habitaciones = habitacion_dao.get_all()
    lista_habitaciones = []
    if habitaciones:
        for i, hab in enumerate(habitaciones, 1):
            print(f"{i}. {hab.nombre}")
            lista_habitaciones.append({'id': hab.id, 'nombre': hab.nombre})
        
        return lista_habitaciones
    else:
        print("No hay dispositivos registrados")

def consultar_tipos_dispositivos():
    print(f"\n--- Elija el numero de tipo de dispositivo ---")
    tipo_disp = tipo_dao.get_all()
    lista_tipos_disp = []
    if tipo_disp:
        for i, tipo in enumerate(tipo_disp, 1):
            print(f"{i}. {tipo.nombre}")
            lista_tipos_disp.append({'id': tipo.id, 'nombre': tipo.nombre})

        return lista_tipos_disp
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
            try:
                #id = int(input("ID del dispositivo: "))
                nombre = input("Nombre: ")
                marca = input("Marca: ")
                modelo = input("Modelo: ")
                estado = input("¿Encendido? (s/n): ").lower() == "s"
                lista_tipos_disp = consultar_tipos_dispositivos()
                id_tipo = int(input("Numero del tipo de dispositivo: ")) -1
                lista_habitaciones = consultar_habitaciones()
                id_habitacion = int(input("Numero de la habitación: ")) -1

                dispositivo = Dispositivo(
                    nombre=nombre,
                    marca=marca,
                    modelo=modelo,
                    estado=estado,
                    id_tipo=lista_tipos_disp[id_tipo]['id'],
                    id_habitacion=lista_habitaciones[id_habitacion]['id']
                )
                dispositivo_dao.create(dispositivo)
                print(f"Dispositivo '{nombre}' creado")
            except Exception as e:
                print(f"Error al crear dispositivo: {e}")

        elif opcion == "2":
            consultar_dispositivos()

        elif opcion == "3":
            dispositivos = dispositivo_dao.get_all()
            if dispositivos:
                for i, disp in enumerate(dispositivos, 1):
                    print(f"{i}. {disp.nombre}")
                try:
                    idx = int(input("Número a actualizar: ")) - 1
                    if 0 <= idx < len(dispositivos):
                        disp = dispositivos[idx]
                        nuevo_nombre = input("Nuevo nombre: ")
                        nueva_marca = input("Nueva marca: ")
                        nuevo_modelo = input("Nuevo modelo: ")
                        lista_tipos_disp = consultar_tipos_dispositivos()
                        nuevo_tipo = int(input("Numero de tipo de disp: ")) -1
                        disp.nombre = nuevo_nombre
                        disp.marca = nueva_marca
                        disp.modelo = nuevo_modelo
                        disp.tipo = lista_tipos_disp[nuevo_tipo]['id']
                        dispositivo_dao.update(disp)
                        print("Dispositivo actualizado")
                    else:
                        print("Número inválido")
                except ValueError:
                    print("Debe ingresar un número")
            else:
                print("No hay dispositivos para actualizar")

        elif opcion == "4":
            dispositivos = dispositivo_dao.get_all()
            if dispositivos:
                for i, disp in enumerate(dispositivos, 1):
                    print(f"{i}. {disp.nombre}")
                try:
                    idx = int(input("Número a eliminar: ")) - 1
                    if 0 <= idx < len(dispositivos):
                        dispositivo_dao.delete(dispositivos[idx].id)
                        print(f"Dispositivo '{dispositivos[idx].nombre}' eliminado")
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

        rol_id = 1 if nuevo_rol == "admin" else 2 if nuevo_rol == "usuario" else None
        if rol_id is None:
            print("Error: Rol debe ser 'admin' o 'usuario'")
            return

        usuario = usuario_dao.get(dni)
        if usuario:
            usuario.rol = rol_id
            usuario_dao.update(usuario)
            print(f"Rol de {usuario.nombre} cambiado a {nuevo_rol}")
        else:
            print("Usuario no encontrado")
    except ValueError:
        print("Error: DNI debe ser numérico")

if __name__ == "__main__":
    main()