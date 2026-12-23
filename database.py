import os
import psycopg2


def conectar():
    return psycopg2.connect(
        os.environ["DATABASE_URL"]
    )


def crear_tablas():
    conexion = conectar()

    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id SERIAL PRIMARY KEY,
                    usuario VARCHAR(50) UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

        conexion.commit()

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()
