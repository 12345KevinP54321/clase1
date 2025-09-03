import mysql.connector

# ==============================
# 🔹 Conectar a MySQL local (XAMPP)
# ==============================
local_conn = mysql.connector.connect(
    host="localhost",
    user="root",          # usuario por defecto en XAMPP
    password="",          # si tu XAMPP tiene contraseña, cámbiala
    database="cine"       # 👈 pon aquí el nombre REAL de tu base local
)

local_cursor = local_conn.cursor(dictionary=True)
local_cursor.execute("SHOW TABLES;")

print("✅ Conectado a MySQL en XAMPP")
print("Tablas en la base de datos local:")
for tabla in local_cursor:
    print(tabla)

# ==============================
# 🔹 Conectar a MySQL en Railway
# ==============================
railway_conn = mysql.connector.connect(
    host="shinkansen.proxy.rlwy.net",
    user="root",
    password="uXbgNcMjWEzFFOyejKibwXwvEzYNyzEw",
    database="railway",
    port=51831
)

railway_cursor = railway_conn.cursor(dictionary=True)
railway_cursor.execute("SHOW TABLES;")

print("\n✅ Conectado a MySQL en Railway")
print("Tablas en la base de datos Railway:")
for tabla in railway_cursor:
    print(tabla)

# ==============================
# 🔹 Migrar datos de Género
# ==============================
local_cursor.execute("SELECT * FROM Genero")
generos = local_cursor.fetchall()

for genero in generos:
    railway_cursor.execute(
        """
        INSERT INTO Genero (id_genero, nombre)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE nombre = VALUES(nombre)
        """,
        (genero["id_genero"], genero["nombre"])
    )

print("\n✅ Géneros migrados")

# ==============================
# 🔹 Migrar datos de Películas
# ==============================
local_cursor.execute("SELECT * FROM Peliculas")
peliculas = local_cursor.fetchall()

for peli in peliculas:
    railway_cursor.execute(
        """
        INSERT INTO Peliculas (id_pelicula, titulo, año, duracion, id_genero)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE 
            titulo = VALUES(titulo),
            año = VALUES(año),
            duracion = VALUES(duracion),
            id_genero = VALUES(id_genero)
        """,
        (peli["id_pelicula"], peli["titulo"], peli["año"], peli["duracion"], peli["id_genero"])
    )

print("✅ Películas migradas")

# ==============================
# 🔹 Confirmar cambios en Railway
# ==============================
railway_conn.commit()

# ==============================
# 🔹 Cerrar conexiones
# ==============================
local_cursor.close()
local_conn.close()
railway_cursor.close()
railway_conn.close()

print("\n🎉 Migración completada con éxito de XAMPP ➝ Railway")
