import psycopg
import sys

query = """
SELECT
    pr.nombre_proveedor,
    p.categoria_producto,
    COUNT(p.codigo_producto) AS cantidad_modelos,
    ROUND(AVG(p.precio_base), 0) AS precio_base_promedio
FROM proveedor pr
JOIN producto p ON pr.id_proveedor = p.id_proveedor
GROUP BY pr.nombre_proveedor, p.categoria_producto
ORDER BY pr.nombre_proveedor, cantidad_modelos DESC;
"""

con = None
try:
    con = psycopg.connect(host='10.7.50.11', dbname='gurucamisetas', user='gurucamisetas', password='Qx3EvstC')
    with con.cursor() as cur:
        cur.execute(query)
        filas = cur.fetchall()

    print(f"{'Proveedor':<25} {'Categoria':<15} {'Modelos':>7} {'Precio prom.':>12}")
    print("-" * 62)
    for proveedor, categoria, modelos, precio in filas:
        print(f"{proveedor:<25} {categoria:<15} {modelos:>7} {float(precio):>12,.0f}")

    if filas:
        mas_modelos = max(filas, key=lambda f: f[2])
        mas_cara = max(filas, key=lambda f: float(f[3]))
        print(f"\nResultados: {mas_modelos[0]} tiene más modelos en {mas_modelos[1]} ({mas_modelos[2]}),"
              f" y la categoría con mayor precio base promedio es {mas_cara[1]} de {mas_cara[0]}"
              f" (${float(mas_cara[3]):,.0f}).")

except Exception as e:
    print(f"Error al ejecutar la consulta: {e}", file=sys.stderr)
finally:
    if con is not None:
        con.close()
