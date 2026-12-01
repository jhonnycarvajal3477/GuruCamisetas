import psycopg
import sys

query = """
SELECT
    per.rut, per.nombre AS cliente, per.perfil_instagram,
    COUNT(ped.numero_de_pedido) AS total_pedidos,
    SUM(pag.monto) AS gasto_total
FROM personas per
JOIN pedido ped ON per.rut = ped.rut
JOIN pago pag ON ped.numero_de_pedido = pag.numero_de_pedido
GROUP BY per.rut, per.nombre, per.perfil_instagram
HAVING COUNT(ped.numero_de_pedido) >= 2
ORDER BY gasto_total DESC;
"""

con = None
try:
    con = psycopg.connect(host='10.7.50.11', dbname='gurucamisetas', user='gurucamisetas', password='Qx3EvstC')
    with con.cursor() as cur:
        cur.execute(query)
        filas = cur.fetchall()

    print("Clientes con 2 o más pedidos:")
    print()

    for fila in filas:
        print("RUT:", fila[0])
        print("Cliente:", fila[1])
        print("Instagram:", fila[2])
        print("Pedidos:", fila[3])
        print("Gasto total: $", fila[4])
        print("---------------------")

    print("Total de clientes encontrados:", len(filas))

except Exception as e:
    print("Error al ejecutar la consulta:", e)
finally:
    if con is not None:
        con.close()