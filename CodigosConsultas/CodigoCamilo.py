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
        p.nombre AS camiseta,
        p.tipo_version,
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

df_camisetas['etiqueta'] = df_camisetas['camiseta'] + ' (' + df_camisetas['tipo_version'] + ')'
df_plot = df_camisetas.iloc[::-1]

plt.figure(figsize=(12, 6))
barras = plt.barh(df_plot['etiqueta'], df_plot['recaudacion_total'], color='#2b5c8f', height=0.6)

plt.title('Recaudación total por Camiseta y Versión', fontweight='bold')
plt.xlabel('Recaudación Total ($)')
plt.ylabel('Camiseta / Versión')
plt.yticks(fontsize=9)
plt.grid(axis='x', linestyle='--', alpha=0.5)

offset = df_plot['recaudacion_total'].max() * 0.015
for barra in barras:
    x = barra.get_width()
    plt.text(x + offset, barra.get_y() + barra.get_height() / 2, f'${x:,.0f}', va='center', ha='left', fontsize=8.5
    )

plt.xlim(0, df_plot['recaudacion_total'].max() * 1.15)
plt.tight_layout()
plt.show()
