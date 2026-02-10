usuarios = [
    {"usuario": "admin", "clave": "1234", "tipo": "admin"},
    {"usuario": "juan", "clave": "abcd", "tipo": "normal"}
]

def validar_login():
    print("\n--- iniciar sesion ---")
    user = input("Usuario: ")
    clave = input("Contraseña: ")

    for u in usuarios:
        if u["usuario"] == user and u["clave"] == clave:
            print("\nInicio de sesión exitoso.")
            return u
    print("\nUsuario o contraseña incorrectos.")
    return None


def crear_usuario():
    print("\n--- Crear usuario ---")
    user = input("Nuevo usuario: ")
    clave = input("Contraseña: ")
    tipo = input("Tipo (admin o normal): ")

    for u in usuarios:
        if u["usuario"] == user:
            print("El usuario ya existe!")
            return

    usuarios.append({"usuario": user, "clave": clave, "tipo": tipo})
    print("Usuario creado correctamente!!")


def editar_usuario():
    print("\n--- Editar usuario ---")
    user = input("Usuario a editar: ")

    for u in usuarios:
        if u["usuario"] == user:
            nueva_clave = input("Nueva contraseña: ")
            nuevo_tipo = input("Nuevo tipo (admin o normal): ")

            if nueva_clave == "" or nuevo_tipo == "":
                print("Campos inválidos.")
                return

            u["clave"] = nueva_clave
            u["tipo"] = nuevo_tipo
            print("Usuario actualizado!")
            return

    print("Usuario no encontrado!")


def eliminar_usuario():
    print("\n--- Eliminar usuario ---")
    user = input("Usuario a eliminar: ")

    for u in usuarios:
        if u["usuario"] == user:
            usuarios.remove(u)
            print("Usuario eliminado!!")
            return

    print("Usuario no encontrado!")


def listar_usuarios():
    print("\n--- Lista de usuarios ---")
    for u in usuarios:
        print(f"Usuario: {u['usuario']} | Tipo: {u['tipo']}")


def buscar_usuario():
    print("\n--- Buscar usuarios ---")
    busqueda = input("Ingrese nombre del usuario que desee buscar: ")

    encontrados = False
    for u in usuarios:
        if busqueda in u["usuario"]:
            print(f"Usuario: {u['usuario']} | Tipo: {u['tipo']}")
            encontrados = True

    if not encontrados:
        print("Usuario inexistente!")


def reportes():
    print("\n--- Reportes de usuarios ---")
    total = len(usuarios)
    admins = sum(1 for u in usuarios if u["tipo"] == "admin")
    normales = total - admins

    print(f"Total de usuarios: {total}")
    print(f"Administradores: {admins}")
    print(f"Usuarios normales: {normales}")


def menu_admin():
    while True:
        print("""
--- Menú del administrador ---
1. Crear usuario
2. Editar usuario
3. Eliminar usuario
4. Lista de usuarios
5. Buscar usuario
6. Reporte de usuarios
7. Cerrar sesión
""")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                crear_usuario()
            case "2":
                editar_usuario()
            case "3":
                eliminar_usuario()
            case "4":
                listar_usuarios()
            case "5":
                buscar_usuario()
            case "6":
                reportes()
            case "7":
                break
            case _:
                print("Opción inválida.")

def menu_normal():
    while True:
        print("""
--- Menu del usuario ---
1. Lista de usuarios
2. Buscar usuario
3. Reporte de usuarios
4. Cerrar sesión
""")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                listar_usuarios()
            case "2":
                buscar_usuario()
            case "3":
                reportes()
            case "4":
                break
            case _:
                print("Opción inválida!")

while True:
    usuario_logueado = validar_login()

    if usuario_logueado:
        if usuario_logueado["tipo"] == "admin":
            menu_admin()
        else:
            menu_normal()

    salir = input("\n¿Desea salir del sistema?: ")
    if salir == "si":
        print("Saliendo del sistema...")
        break
