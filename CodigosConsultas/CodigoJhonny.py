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

    print(f"{'RUT':<12} {'Cliente':<20} {'Instagram':<20} {'Pedidos':>7} {'Gasto total':>12}")
    print("-" * 75)
    for rut, cliente, instagram, pedidos, gasto in filas:
        print(f"{str(rut):<12} {cliente:<20} {instagram or '-':<20} {pedidos:>7} {float(gasto):>12,.0f}")

    if filas:
        top = filas[0]
        total = sum(float(f[4]) for f in filas)
        print(f"\nResultados: {len(filas)} clientes tienen 2 o más pedidos. "
              f"El que más ha gastado es {top[1]} ({top[2] or 'sin Instagram'}) "
              f"con ${float(top[4]):,.0f} en {top[3]} pedidos. Entre todos suman ${total:,.0f}.")
    else:
        print("\nResultados: ningún cliente tiene 2 o más pedidos.")

except Exception as e:
    print(f"Error al ejecutar la consulta: {e}", file=sys.stderr)
finally:
    if con is not None:
        con.close()