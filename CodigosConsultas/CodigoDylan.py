import psycopg
from psycopg.rows import dict_row

conexion = psycopg.connect(
    host="10.7.50.11",
    dbname="gurucamisetas",
    user="gurucamisetas",
    password="Qx3EvstC",
    row_factory=dict_row
)

with conexion:
    with conexion.cursor() as cursor:
        cursor.execute("""
            SELECT
                per.rut,
                per.nombre AS cliente,
                per.perfil_instagram,
                COUNT(DISTINCT ped.numero_de_pedido) AS total_pedidos,
                SUM(pag.monto) AS gasto_total
            FROM personas per
            JOIN pedido ped ON per.rut = ped.rut
            JOIN pago pag ON ped.numero_de_pedido = pag.numero_de_pedido
            GROUP BY per.rut, per.nombre, per.perfil_instagram
            HAVING COUNT(DISTINCT ped.numero_de_pedido) >= 2
            ORDER BY gasto_total DESC;
        """)

        resultados = cursor.fetchall()

        for fila in resultados:
            print(fila)

conexion.close()
