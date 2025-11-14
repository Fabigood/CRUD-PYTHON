# Conexion y operaciones CRUD BDD AdventureWorks
# Author JGAS / Adaptado
# CRUD Completo Estudiantes
# 2024/05/12

# 1. Importar Biblioteca de conexión
import pyodbc

# 2. Declarar variables de Conexión
name_server ='FABIO'
database ='UDEMYTEST1'
username ='pythonconsultor'
password = 'UDLA'
controlador_odbc='ODBC Driver 17 for SQL Server'

# 3. Crear Cadena de Conexion.
# 3.1 Conexion Login SQL
connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};UID={username};PWD={password}'

# 3.2 Con Autenticacion Windows (opcional)
# connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};Trusted_Connection=yes;'


# === FUNCIONES CRUD ===

def insertar_estudiante(cursor, conexion):
    """CREATE"""
    try:
        SENTENCIA_SQL = """
        INSERT INTO Estudiantes
        (IDEstudiante,NombreEstudiante,ApellidoEstudiante,Email,Telefono)
        VALUES (?,?,?,?,?)
        """

        print("\n\t\tINSERTAR NUEVO ESTUDIANTE:\n")
        l_IDEstudiante = int(input("Ingrese ID del Estudiante: \t"))
        l_NombreEstudiante = input("Ingrese Nombre Estudiante: \t")
        l_ApellidoEstudiante = input("Ingrese Apellido Estudiante:\t")
        l_Email = input("Ingrese Email Estudiante: \t")
        l_Telefono = input("Ingrese Telefono Estudiante:\t")

        cursor.execute(
            SENTENCIA_SQL,
            (l_IDEstudiante, l_NombreEstudiante, l_ApellidoEstudiante, l_Email, l_Telefono)
        )
        conexion.commit()
        print("\nOk ... Insercion Exitosa.\n")
    except Exception as e:
        print("\n\tOcurrió un error al insertar con SQL Server:\n", e)


def consultar_estudiantes(cursor):
    """READ"""
    try:
        print("\n\t\tCONSULTAR ESTUDIANTES:\n")
        SENTENCIA_SQL = """
        SELECT IDEstudiante, NombreEstudiante, ApellidoEstudiante, Email, Telefono
        FROM Estudiantes
        """

        cursor.execute(SENTENCIA_SQL)
        registros = cursor.fetchall()

        if not registros:
            print("No existen registros en la tabla Estudiantes.\n")
            return

        print("ID\tNombre\t\tApellido\t\tEmail\t\t\tTelefono")
        print("-"*80)
        for fila in registros:
            print(f"{fila.IDEstudiante}\t{fila.NombreEstudiante}\t\t{fila.ApellidoEstudiante}\t\t{fila.Email}\t\t{fila.Telefono}")
        print()
    except Exception as e:
        print("\n\tOcurrió un error al consultar con SQL Server:\n", e)


def actualizar_estudiante(cursor, conexion):
    """UPDATE"""
    try:
        print("\n\t\tACTUALIZAR ESTUDIANTE:\n")
        id_est = int(input("Ingrese ID del Estudiante a actualizar:\t"))

        nuevo_nombre = input("Ingrese Nuevo Nombre:\t")
        nuevo_apellido = input("Ingrese Nuevo Apellido:\t")
        nuevo_email = input("Ingrese Nuevo Email:\t")
        nuevo_telefono = input("Ingrese Nuevo Telefono:\t")

        SENTENCIA_SQL = """
        UPDATE Estudiantes
        SET NombreEstudiante = ?,
            ApellidoEstudiante = ?,
            Email = ?,
            Telefono = ?
        WHERE IDEstudiante = ?
        """

        cursor.execute(
            SENTENCIA_SQL,
            (nuevo_nombre, nuevo_apellido, nuevo_email, nuevo_telefono, id_est)
        )
        conexion.commit()

        if cursor.rowcount == 0:
            print("\nNo se encontró un estudiante con ese ID.\n")
        else:
            print("\nOk ... Actualización Exitosa.\n")
    except Exception as e:
        print("\n\tOcurrió un error al actualizar con SQL Server:\n", e)


def eliminar_estudiante(cursor, conexion):
    """DELETE"""
    try:
        print("\n\t\tELIMINAR ESTUDIANTE:\n")
        id_est = int(input("Ingrese ID del Estudiante a eliminar:\t"))

        SENTENCIA_SQL = "DELETE FROM Estudiantes WHERE IDEstudiante = ?"

        cursor.execute(SENTENCIA_SQL, (id_est,))
        conexion.commit()

        if cursor.rowcount == 0:
            print("\nNo se encontró un estudiante con ese ID.\n")
        else:
            print("\nOk ... Eliminación Exitosa.\n")
    except Exception as e:
        print("\n\tOcurrió un error al eliminar con SQL Server:\n", e)


# === PROGRAMA PRINCIPAL CON MENÚ CRUD ===

try:
    # 4. Establece la conexión
    conexion = pyodbc.connect(connection_string)
    micursor = conexion.cursor()
    print("Conexion Exitosa con SQL Server.\n")

    opcion = ""
    while opcion != "5":
        print("\n\t** SISTEMA CRUD UDEMYTEST **")
        print("\t*****************************")
        print("\tOpciones CRUD:\n")
        print("\t1. Crear registro")
        print("\t2. Consultar registros")
        print("\t3. Actualizar registro")
        print("\t4. Eliminar registro")
        print("\t5. Salir\n")

        opcion = input("Seleccione una opción 1-5: ")

        if opcion == "1":
            insertar_estudiante(micursor, conexion)
        elif opcion == "2":
            consultar_estudiantes(micursor)
        elif opcion == "3":
            actualizar_estudiante(micursor, conexion)
        elif opcion == "4":
            eliminar_estudiante(micursor, conexion)
        elif opcion == "5":
            print("\nSaliendo del sistema...\n")
        else:
            print("\nOpción inválida, intente nuevamente.\n")

except Exception as e:
    print("\n\tOcurrió un error general con SQL Server:\n\n", e)

finally:
    try:
        conexion.close()
        print("Conexion Cerrada.\n")
    except:
        pass
