import psycopg  # Driver para conectar Python con PostgreSQL (psycopg3)
from psycopg.rows import dict_row  # Permite que cada fila devuelta sea un diccionario (clave: valor)

# Abre la conexión a la base de datos indicando ubicación, credenciales y formato de filas
conexion = psycopg.connect(
    host="10.7.50.11",
    dbname="gurucamisetas",
    user="gurucamisetas",
    password="Qx3EvstC",
    row_factory=dict_row
)

# Gestiona la transacción automáticamente (hace commit si todo sale bien o rollback si hay error)
with conexion:
    # Crea un cursor y lo cierra automáticamente al salir de este bloque
    with conexion.cursor() as cursor:
        # Ejecuta la consulta SQL que obtiene clientes con 2 o más pedidos únicos ordenados por gasto
        cursor.execute("""
            SELECT
                per.rut,
                per.nombre AS cliente,
                per.perfil_instagram,
                COUNT(DISTINCT ped.numero_de_pedido) AS total_pedidos, -- Cuenta pedidos únicos sin duplicar por cuotas
                SUM(pag.monto) AS gasto_total -- Suma el monto total pagado por el cliente
            FROM personas per
            JOIN pedido ped ON per.rut = ped.rut -- Une personas con sus pedidos
            JOIN pago pag ON ped.numero_de_pedido = pag.numero_de_pedido -- Une pedidos con sus pagos
            GROUP BY per.rut, per.nombre, per.perfil_instagram -- Agrupa por cliente para calcular totales
            HAVING COUNT(DISTINCT ped.numero_de_pedido) >= 2 -- Filtra solo clientes con al menos 2 pedidos
            ORDER BY gasto_total DESC; -- Ordena de mayor a menor gasto total
        """)

        # Recupera todas las filas resultantes como una lista de diccionarios
        resultados = cursor.fetchall()

        # Recorre e imprime cada cliente encontrado
        for fila in resultados:
            print(fila)

# Cierra definitivamente la conexión con la base de datos
conexion.close()
