import psycopg
import sys

query = """
SELECT
    empresa_transporte,
    COUNT(*) AS total_envios,
    MIN(fecha_entrega_real::date - fecha_despacho::date) AS min_dias,
    MAX(fecha_entrega_real::date - fecha_despacho::date) AS max_dias,
    ROUND(AVG(fecha_entrega_real::date - fecha_despacho::date), 1) AS promedio_dias_entrega
FROM envio
WHERE empresa_transporte IN ('Blue Express', 'Starken')
    AND fecha_entrega_real IS NOT NULL
    AND fecha_despacho IS NOT NULL
GROUP BY empresa_transporte
ORDER BY promedio_dias_entrega ASC;
"""

con = None
try:
    con = psycopg.connect(host='10.7.50.11', dbname='gurucamisetas', user='gurucamisetas', password='Qx3EvstC')
    with con.cursor() as cur:
        cur.execute(query)
        filas = cur.fetchall()
    print(f"{'Empresa':<15} {'Envios':>6} {'Min':>4} {'Max':>4} {'Prom. dias':>10}")
    print("-" * 52)
    for empresa, total, min_d, max_d, prom in filas:
        print(f"{empresa:<15} {total:>6} {min_d:>4} {max_d:>4} {float(prom):>10.1f}")

    if len(filas) >= 2:
        rapida = filas[0][0]
        lenta = filas[1][0]
        dif = float(filas[1][4]) - float(filas[0][4])
        print(f"\nResultados: {rapida} es más rápida en promedio por {dif:.1f} días frente a {lenta}.")  

except Exception as e:
    print(f"Error al ejecutar la consulta: {e}", file=sys.stderr)
finally:
    if con is not None:
        con.close()            