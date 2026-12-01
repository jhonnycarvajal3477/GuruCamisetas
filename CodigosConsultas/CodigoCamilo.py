import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import psycopg

# Conexión a la base de datos
conexion = psycopg.connect(
            host='10.7.50.11',
            dbname='gurucamisetas',
            user='gurucamisetas',
            password='Qx3EvstC'
        )
query_barras = """
    SELECT
        p.nombre AS camiseta, p.tipo_version,
        SUM(dp.cantidad) AS total_unidades_vendidas,
        SUM(dp.cantidad * dp.precio_unitario_venta) AS recaudacion_total
    FROM detalle_pedido dp
    JOIN variante_sku v ON dp.codigo_sku = v.codigo_sku
    JOIN producto p ON v.codigo_producto = p.codigo_producto
    GROUP BY p.nombre, p.tipo_version
    ORDER BY recaudacion_total DESC; 
"""
df_camisetas = pd.read_sql_query(query_barras, conexion)
conexion.close()

# Construcción del gráfico
plt.figure(figsize=(10, 5))
barras = plt.bar(df_camisetas['etiqueta'], df_camisetas['recaudacion_total'], color='#2b5c8f', width=0.5)
plt.title('Recaudación Total por Camiseta y Versión', fontweight='bold')
plt.xlabel('Camiseta / Versión')
plt.ylabel('Recaudación Total ($)')
plt.grid(axis='y', linestyle='--', alpha=0.5)

for barra in barras:
    y = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2, y + 5000, f'${y:,.0f}', ha='center',
    fontsize=9)

plt.ylim(0, df_camisetas['recaudacion_total'].max() * 1.15)
plt.tight_layout()
plt.show()
