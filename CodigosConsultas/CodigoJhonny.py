import psycopg
import pandas as pd

conexion = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="gurucamisetas",
    user="gurucamisetas",
    password="Qx3EvstC",
)

query = """
SELECT
    pr.nombre_proveedor,
    p.categoria_producto,
    COUNT(p.codigo_producto)     AS cantidad_modelos,
    ROUND(AVG(p.precio_base), 0) AS precio_base_promedio
FROM proveedor pr
JOIN producto p ON pr.id_proveedor = p.id_proveedor
GROUP BY pr.nombre_proveedor, p.categoria_producto
ORDER BY pr.nombre_proveedor, cantidad_modelos DESC;
"""

with conexion.cursor() as cur:
    cur.execute(query)
    columnas = [c.name for c in cur.description]
    df = pd.DataFrame(cur.fetchall(), columns=columnas)
conexion.close()

print("\nModelos y precio base promedio por proveedor y categoría\n")
print(df.to_string(index=False))
print(f"\n({len(df)} filas)")