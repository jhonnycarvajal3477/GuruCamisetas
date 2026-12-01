import psycopg

SQL_QUERY = """
SELECT
    e.tipo AS tipo_equipo,
    v.talla,
    COUNT(DISTINCT p.codigo_producto) AS modelos_distintos,
    SUM(v.stock_fisico) AS total_unidades_fisicas
FROM equipo e
JOIN producto p ON e.id_equipo = p.id_equipo
JOIN variante_sku v ON p.codigo_producto = v.codigo_producto
GROUP BY e.tipo, v.talla
ORDER BY e.tipo, v.talla;
"""


def main():
    try:
        with psycopg.connect(
            host="10.7.50.11",
            dbname="gurucamisetas",
            user="gurucamisetas",
            password="Qx3EvstC",
            connect_timeout=5,
        ) as conn:
            with conn.cursor() as cur:
                cur.execute(SQL_QUERY)
                columnas = [desc[0] for desc in cur.description]
                filas = cur.fetchall()

                print(" | ".join(columnas))
                print("-" * 60)
                for fila in filas:
                    print(fila)

    except psycopg.Error as e:
        print(f"Error al conectar o consultar PostgreSQL: {e}")


if __name__ == "__main__":
    main()
