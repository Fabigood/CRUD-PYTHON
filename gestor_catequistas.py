import json
import pyodbc

class GestorCatequistas:

    # ===================== CONEXIÓN =====================
    def __init__(self):

        with open('config.json', 'r') as archivo_config:
            datos_conexion = json.load(archivo_config)

        config_sql = datos_conexion['sql_server']
        name_server = config_sql['server']
        database = config_sql['database']
        username = config_sql['user']
        password = config_sql['password']

        controlador_odbc = 'ODBC Driver 17 for SQL Server'

        connection_string = (
            f'DRIVER={{{controlador_odbc}}};'
            f'SERVER={name_server};'
            f'DATABASE={database};'
            f'UID={username};'
            f'PWD={password}'
        )

        self.conexion = pyodbc.connect(connection_string)
        self.cursor = self.conexion.cursor()

        print(f"\nConexión Exitosa a {database}.")
        print("*******************************")
        print("**  GESTIÓN DE CATEQUISTAS  **")
        print("*******************************")

    # ===================== CREAR =====================
    def crear_catequista(self):
        print("\n--- 1. Crear Catequista ---\n")

        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        correo = input("Correo: ")
        telefono = input("Teléfono: ")
        estado = input("Estado (1=Activo, 0=Inactivo): ")
        usuario_id = input("ID Usuario (ENTER si no tiene): ")
        parroquia_id = input("ID Parroquia: ")

        # Validar usuario_id
        if usuario_id.strip() == "":
            usuario_id = None
        else:
            try:
                usuario_id = int(usuario_id)
            except ValueError:
                print("ID Usuario inválido. Se dejará vacío.")
                usuario_id = None

        sql = """
        INSERT INTO Catequista
        (nombre, Apellido, correo, telefono, estado, Usuario_idUsuario, Parroquia_idParroquia)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        self.cursor.execute(sql,
            (nombre, apellido, correo, telefono,
             int(estado), usuario_id, int(parroquia_id))
        )
        self.conexion.commit()

        print("✔ Catequista creado correctamente.")

    # ===================== CONSULTAR =====================
    def consultar_catequistas(self):
        print("\n--- 2. Consultando Catequistas ---\n")

        print(f"{'ID':<5} {'NOMBRE':<15} {'APELLIDO':<15} {'EMAIL':<30} {'TELEFONO':<15} {'ROL':<20}")
        print("-" * 105)

        sql = """
        SELECT 
            C.idCatequista,
            C.nombre,
            C.Apellido,
            C.correo,
            C.telefono,
            R.Nombre AS Rol
        FROM Catequista C
        LEFT JOIN Usuario U ON C.Usuario_idUsuario = U.idUsuario
        LEFT JOIN Rol R ON U.Rol_idRol = R.idRol
        """

        self.cursor.execute(sql)
        filas = self.cursor.fetchall()

        if not filas:
            print("No hay catequistas registrados.")
            return

        for fila in filas:
            idv = fila.idCatequista
            nombre = fila.nombre or ""
            apellido = fila.Apellido or ""
            correo = fila.correo or ""
            telefono = fila.telefono or ""
            rol = fila.Rol or "N/A"

            print(
                f"{idv:<5} "
                f"{nombre:<15} "
                f"{apellido:<15} "
                f"{correo:<30} "
                f"{telefono:<15} "
                f"{rol:<20}"
            )

    # ===================== ACTUALIZAR =====================
    def actualizar_catequista(self):
        print("\n--- 3. Actualizar Catequista ---\n")

        id_cat = int(input("ID del catequista: "))

        nuevo_nombre = input("Nuevo nombre: ")
        nuevo_apellido = input("Nuevo apellido: ")
        nuevo_correo = input("Nuevo correo: ")
        nuevo_telefono = input("Nuevo teléfono: ")
        nuevo_estado = input("Nuevo estado (1=Activo, 0=Inactivo): ")

        sql = """
        UPDATE Catequista
        SET nombre=?, Apellido=?, correo=?, telefono=?, estado=?
        WHERE idCatequista=?
        """

        self.cursor.execute(sql,
            (nuevo_nombre, nuevo_apellido, nuevo_correo,
             nuevo_telefono, int(nuevo_estado), id_cat)
        )
        self.conexion.commit()

        print("✔ Catequista actualizado correctamente.")

    # ===================== ELIMINAR =====================
    def eliminar_catequista(self):
        print("\n--- 4. Eliminar Catequista ---\n")

        id_cat = int(input("ID del catequista a eliminar: "))

        sql = "DELETE FROM Catequista WHERE idCatequista=?"
        self.cursor.execute(sql, (id_cat,))
        self.conexion.commit()

        print("✔ Catequista eliminado correctamente.")

    # ===================== MENÚ =====================
    def ejecutar_menu(self):
        while True:
            print("\n*******************************")
            print("**  GESTIÓN DE CATEQUISTAS  **")
            print("*******************************")
            print("1. Crear catequista")
            print("2. Consultar catequistas")
            print("3. Actualizar catequista")
            print("4. Eliminar catequista")
            print("5. Salir\n")

            opcion = input("Seleccione una opción 1-5: ")

            if opcion == "1":
                self.crear_catequista()
            elif opcion == "2":
                self.consultar_catequistas()
            elif opcion == "3":
                self.actualizar_catequista()
            elif opcion == "4":
                self.eliminar_catequista()
            elif opcion == "5":
                print("Saliendo del sistema...")
                break
            else:
                print(" Opción inválida, intente nuevamente.")
