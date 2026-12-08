# Índice de evidencias

Hay una carpeta por versión del sistema (las de la bitácora; la final es `v2.6/`). Cada evidencia tiene un ID con la forma `<ejecución>-<prueba>-E<n>` y está en `evidencias/<versión>/<ejecución>/<prueba>/`. Las capturas son JPEG; las solicitudes y los datos son JSON sin contraseñas ni tokens; los logs son las líneas de los contenedores que llevan los identificadores de correlación de la prueba. El registro de cada ejecución está en `evidencias/<versión>/<ejecución>/REGISTRO.md`. Los ensayos de depuración (ENSAYO1 a ENSAYO3, en `evidencias/ensayos/`) son anteriores al protocolo y no se consolidan.

En los registros de las ejecuciones, el script guardaba el identificador del commit; lo reemplazamos por el número de versión que le corresponde y ajustamos las rutas a la carpeta de su versión, sin cambiar ningún resultado.

## RUN01 (escritorio 1366 x 768; versión v2.3; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN01-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.3/RUN01/P01/RUN01-P01-E1-captura.jpg` |
| RUN01-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.3/RUN01/P01/RUN01-P01-E2-captura.jpg` |
| RUN01-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P01/RUN01-P01-E3-red.json` |
| RUN01-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P01/RUN01-P01-E4-logs.txt` |
| RUN01-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.3/RUN01/P02/RUN01-P02-E1-captura.jpg` |
| RUN01-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P02/RUN01-P02-E2-red.json` |
| RUN01-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P02/RUN01-P02-E3-logs.txt` |
| RUN01-P03-E1 | Inventario antes del cambio | `evidencias/v2.3/RUN01/P03/RUN01-P03-E1-captura.jpg` |
| RUN01-P03-E2 | Inventario después de recargar | `evidencias/v2.3/RUN01/P03/RUN01-P03-E2-captura.jpg` |
| RUN01-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.3/RUN01/P03/RUN01-P03-E3-datos.json` |
| RUN01-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P03/RUN01-P03-E4-red.json` |
| RUN01-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P03/RUN01-P03-E5-logs.txt` |
| RUN01-P04-E1 | Producto agregado | `evidencias/v2.3/RUN01/P04/RUN01-P04-E1-captura.jpg` |
| RUN01-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.3/RUN01/P04/RUN01-P04-E2-datos.json` |
| RUN01-P04-E3 | Producto eliminado | `evidencias/v2.3/RUN01/P04/RUN01-P04-E3-captura.jpg` |
| RUN01-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.3/RUN01/P04/RUN01-P04-E4-datos.json` |
| RUN01-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P04/RUN01-P04-E5-red.json` |
| RUN01-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P04/RUN01-P04-E6-logs.txt` |
| RUN01-P05-E1 | Inventario visto por el dueño | `evidencias/v2.3/RUN01/P05/RUN01-P05-E1-captura.jpg` |
| RUN01-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P05/RUN01-P05-E2-red.json` |
| RUN01-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P05/RUN01-P05-E3-logs.txt` |
| RUN01-P06-E1 | Aviso de stock inválido | `evidencias/v2.3/RUN01/P06/RUN01-P06-E1-captura.jpg` |
| RUN01-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P06/RUN01-P06-E2-red.json` |
| RUN01-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P06/RUN01-P06-E3-logs.txt` |
| RUN01-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.3/RUN01/P07/RUN01-P07-E1-captura.jpg` |
| RUN01-P07-E2 | Inventario recuperado | `evidencias/v2.3/RUN01/P07/RUN01-P07-E2-captura.jpg` |
| RUN01-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P07/RUN01-P07-E3-red.json` |
| RUN01-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P07/RUN01-P07-E4-logs.txt` |
| RUN01-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.3/RUN01/P08/RUN01-P08-E1-datos.json` |
| RUN01-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.3/RUN01/P08/RUN01-P08-E2-captura.jpg` |
| RUN01-P08-E3 | Carta sin el producto 6 | `evidencias/v2.3/RUN01/P08/RUN01-P08-E3-captura.jpg` |
| RUN01-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.3/RUN01/P08/RUN01-P08-E4-datos.json` |
| RUN01-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P08/RUN01-P08-E5-red.json` |
| RUN01-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P08/RUN01-P08-E6-logs.txt` |
| RUN01-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.3/RUN01/P09/RUN01-P09-E1-captura.jpg` |
| RUN01-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.3/RUN01/P09/RUN01-P09-E2-captura.jpg` |
| RUN01-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.3/RUN01/P09/RUN01-P09-E3-datos.json` |
| RUN01-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.3/RUN01/P09/RUN01-P09-E4-datos.json` |
| RUN01-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P09/RUN01-P09-E5-red.json` |
| RUN01-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P09/RUN01-P09-E6-logs.txt` |
| RUN01-P10-E1 | Rechazo por falta de stock | `evidencias/v2.3/RUN01/P10/RUN01-P10-E1-captura.jpg` |
| RUN01-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.3/RUN01/P10/RUN01-P10-E2-datos.json` |
| RUN01-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P10/RUN01-P10-E3-red.json` |
| RUN01-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P10/RUN01-P10-E4-logs.txt` |
| RUN01-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.3/RUN01/P33/RUN01-P33-E1-datos.json` |
| RUN01-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.3/RUN01/P33/RUN01-P33-E2-captura.jpg` |
| RUN01-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P33/RUN01-P33-E3-red.json` |
| RUN01-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P33/RUN01-P33-E4-logs.txt` |
| RUN01-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.3/RUN01/P11/RUN01-P11-E1-captura.jpg` |
| RUN01-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.3/RUN01/P11/RUN01-P11-E2-datos.json` |
| RUN01-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.3/RUN01/P11/RUN01-P11-E3-captura.jpg` |
| RUN01-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.3/RUN01/P11/RUN01-P11-E4-datos.json` |
| RUN01-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P11/RUN01-P11-E5-red.json` |
| RUN01-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P11/RUN01-P11-E6-logs.txt` |
| RUN01-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.3/RUN01/P12/RUN01-P12-E1-datos.json` |
| RUN01-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.3/RUN01/P12/RUN01-P12-E2-datos.json` |
| RUN01-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P12/RUN01-P12-E3-logs.txt` |
| RUN01-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.3/RUN01/P13/RUN01-P13-E1-datos.json` |
| RUN01-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.3/RUN01/P13/RUN01-P13-E2-captura.jpg` |
| RUN01-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P13/RUN01-P13-E3-red.json` |
| RUN01-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P13/RUN01-P13-E4-logs.txt` |
| RUN01-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.3/RUN01/P14/RUN01-P14-E1-datos.json` |
| RUN01-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.3/RUN01/P14/RUN01-P14-E2-captura.jpg` |
| RUN01-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P14/RUN01-P14-E3-red.json` |
| RUN01-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P14/RUN01-P14-E4-logs.txt` |
| RUN01-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.3/RUN01/P15/RUN01-P15-E1-captura.jpg` |
| RUN01-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.3/RUN01/P15/RUN01-P15-E2-captura.jpg` |
| RUN01-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P15/RUN01-P15-E3-red.json` |
| RUN01-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P15/RUN01-P15-E4-logs.txt` |
| RUN01-P16-E1 | Respuesta de la consulta demasiado profunda | `evidencias/v2.3/RUN01/P16/RUN01-P16-E1-datos.json` |
| RUN01-P16-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P16/RUN01-P16-E2-red.json` |
| RUN01-P16-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P16/RUN01-P16-E3-logs.txt` |
| RUN01-P17-E1 | Pedido anulado | `evidencias/v2.3/RUN01/P17/RUN01-P17-E1-captura.jpg` |
| RUN01-P17-E2 | Pedido y stock después de anular | `evidencias/v2.3/RUN01/P17/RUN01-P17-E2-datos.json` |
| RUN01-P17-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P17/RUN01-P17-E3-red.json` |
| RUN01-P17-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P17/RUN01-P17-E4-logs.txt` |
| RUN01-P18-E1 | Rechazo del motivo corto | `evidencias/v2.3/RUN01/P18/RUN01-P18-E1-captura.jpg` |
| RUN01-P18-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P18/RUN01-P18-E2-red.json` |
| RUN01-P18-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P18/RUN01-P18-E3-logs.txt` |
| RUN01-P19-E1 | Correo verificado | `evidencias/v2.3/RUN01/P19/RUN01-P19-E1-captura.jpg` |
| RUN01-P19-E2 | Usuario y cliente creados | `evidencias/v2.3/RUN01/P19/RUN01-P19-E2-datos.json` |
| RUN01-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.3/RUN01/P19/RUN01-P19-E3-captura.jpg` |
| RUN01-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P19/RUN01-P19-E4-red.json` |
| RUN01-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P19/RUN01-P19-E5-logs.txt` |
| RUN01-P20-E1 | RUT inválido rechazado | `evidencias/v2.3/RUN01/P20/RUN01-P20-E1-captura.jpg` |
| RUN01-P20-E2 | Código inválido rechazado | `evidencias/v2.3/RUN01/P20/RUN01-P20-E2-captura.jpg` |
| RUN01-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.3/RUN01/P20/RUN01-P20-E3-captura.jpg` |
| RUN01-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P20/RUN01-P20-E4-red.json` |
| RUN01-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P20/RUN01-P20-E5-logs.txt` |
| RUN01-P21-E1 | Datos guardados | `evidencias/v2.3/RUN01/P21/RUN01-P21-E1-captura.jpg` |
| RUN01-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.3/RUN01/P21/RUN01-P21-E2-captura.jpg` |
| RUN01-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.3/RUN01/P21/RUN01-P21-E3-datos.json` |
| RUN01-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P21/RUN01-P21-E4-red.json` |
| RUN01-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P21/RUN01-P21-E5-logs.txt` |
| RUN01-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.3/RUN01/P22/RUN01-P22-E1-captura.jpg` |
| RUN01-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.3/RUN01/P22/RUN01-P22-E2-captura.jpg` |
| RUN01-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P22/RUN01-P22-E3-red.json` |
| RUN01-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P22/RUN01-P22-E4-logs.txt` |
| RUN01-P23-E1 | Confirmación del contacto | `evidencias/v2.3/RUN01/P23/RUN01-P23-E1-captura.jpg` |
| RUN01-P23-E2 | Mensaje en fn_clients.contact_messages | `evidencias/v2.3/RUN01/P23/RUN01-P23-E2-datos.json` |
| RUN01-P23-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P23/RUN01-P23-E3-red.json` |
| RUN01-P23-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P23/RUN01-P23-E4-logs.txt` |
| RUN01-P24-E1 | Cliente editado y dado de baja | `evidencias/v2.3/RUN01/P24/RUN01-P24-E1-captura.jpg` |
| RUN01-P24-E2 | Pedro en clients y users | `evidencias/v2.3/RUN01/P24/RUN01-P24-E2-datos.json` |
| RUN01-P24-E3 | Inicio de sesión de la cuenta dada de baja | `evidencias/v2.3/RUN01/P24/RUN01-P24-E3-captura.jpg` |
| RUN01-P24-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P24/RUN01-P24-E4-red.json` |
| RUN01-P24-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P24/RUN01-P24-E5-logs.txt` |
| RUN01-P25-E1 | Usuario creado y con perfil cambiado | `evidencias/v2.3/RUN01/P25/RUN01-P25-E1-captura.jpg` |
| RUN01-P25-E2 | Usuario en fn_auth.users | `evidencias/v2.3/RUN01/P25/RUN01-P25-E2-datos.json` |
| RUN01-P25-E3 | La cuenta nueva entra con el perfil despacho | `evidencias/v2.3/RUN01/P25/RUN01-P25-E3-captura.jpg` |
| RUN01-P25-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P25/RUN01-P25-E4-red.json` |
| RUN01-P25-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P25/RUN01-P25-E5-logs.txt` |
| RUN01-P26-E1 | Administración vista por un cliente | `evidencias/v2.3/RUN01/P26/RUN01-P26-E1-captura.jpg` |
| RUN01-P26-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P26/RUN01-P26-E2-red.json` |
| RUN01-P26-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P26/RUN01-P26-E3-logs.txt` |
| RUN01-P27-E1 | Pedido recibido en vivo en el panel de despacho | `evidencias/v2.3/RUN01/P27/RUN01-P27-E1-captura.jpg` |
| RUN01-P27-E2 | Pedido en MongoDB después de avanzar | `evidencias/v2.3/RUN01/P27/RUN01-P27-E2-datos.json` |
| RUN01-P27-E3 | Pedido en preparación | `evidencias/v2.3/RUN01/P27/RUN01-P27-E3-captura.jpg` |
| RUN01-P27-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P27/RUN01-P27-E4-red.json` |
| RUN01-P27-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P27/RUN01-P27-E5-logs.txt` |
| RUN01-P28-E1 | Panel reconectado y recibiendo eventos | `evidencias/v2.3/RUN01/P28/RUN01-P28-E1-captura.jpg` |
| RUN01-P28-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P28/RUN01-P28-E2-red.json` |
| RUN01-P28-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P28/RUN01-P28-E3-logs.txt` |
| RUN01-P29-E1 | Boleta emitida | `evidencias/v2.3/RUN01/P29/RUN01-P29-E1-captura.jpg` |
| RUN01-P29-E2 | Boletas del pedido en fn_orders.receipts | `evidencias/v2.3/RUN01/P29/RUN01-P29-E2-datos.json` |
| RUN01-P29-E3 | Ana ve la boleta en Mis pedidos | `evidencias/v2.3/RUN01/P29/RUN01-P29-E3-captura.jpg` |
| RUN01-P29-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P29/RUN01-P29-E4-red.json` |
| RUN01-P29-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P29/RUN01-P29-E5-logs.txt` |
| RUN01-P30-E1 | Pedidos vendidos del mes en fn_orders.orders | `evidencias/v2.3/RUN01/P30/RUN01-P30-E1-datos.json` |
| RUN01-P30-E2 | Reporte del dueño | `evidencias/v2.3/RUN01/P30/RUN01-P30-E2-captura.jpg` |
| RUN01-P30-E3 | Reporte visto por el cajero | `evidencias/v2.3/RUN01/P30/RUN01-P30-E3-captura.jpg` |
| RUN01-P30-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P30/RUN01-P30-E4-red.json` |
| RUN01-P30-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P30/RUN01-P30-E5-logs.txt` |
| RUN01-P32-E1 | Límite de intentos de inicio de sesión | `evidencias/v2.3/RUN01/P32/RUN01-P32-E1-captura.jpg` |
| RUN01-P32-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN01/P32/RUN01-P32-E2-red.json` |
| RUN01-P32-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN01/P32/RUN01-P32-E3-logs.txt` |

## RUN02 (escritorio 1366 x 768; versión v2.3; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN02-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.3/RUN02/P01/RUN02-P01-E1-captura.jpg` |
| RUN02-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.3/RUN02/P01/RUN02-P01-E2-captura.jpg` |
| RUN02-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P01/RUN02-P01-E3-red.json` |
| RUN02-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P01/RUN02-P01-E4-logs.txt` |
| RUN02-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.3/RUN02/P02/RUN02-P02-E1-captura.jpg` |
| RUN02-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P02/RUN02-P02-E2-red.json` |
| RUN02-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P02/RUN02-P02-E3-logs.txt` |
| RUN02-P03-E1 | Inventario antes del cambio | `evidencias/v2.3/RUN02/P03/RUN02-P03-E1-captura.jpg` |
| RUN02-P03-E2 | Inventario después de recargar | `evidencias/v2.3/RUN02/P03/RUN02-P03-E2-captura.jpg` |
| RUN02-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.3/RUN02/P03/RUN02-P03-E3-datos.json` |
| RUN02-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P03/RUN02-P03-E4-red.json` |
| RUN02-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P03/RUN02-P03-E5-logs.txt` |
| RUN02-P04-E1 | Producto agregado | `evidencias/v2.3/RUN02/P04/RUN02-P04-E1-captura.jpg` |
| RUN02-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.3/RUN02/P04/RUN02-P04-E2-datos.json` |
| RUN02-P04-E3 | Producto eliminado | `evidencias/v2.3/RUN02/P04/RUN02-P04-E3-captura.jpg` |
| RUN02-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.3/RUN02/P04/RUN02-P04-E4-datos.json` |
| RUN02-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P04/RUN02-P04-E5-red.json` |
| RUN02-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P04/RUN02-P04-E6-logs.txt` |
| RUN02-P05-E1 | Inventario visto por el dueño | `evidencias/v2.3/RUN02/P05/RUN02-P05-E1-captura.jpg` |
| RUN02-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P05/RUN02-P05-E2-red.json` |
| RUN02-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P05/RUN02-P05-E3-logs.txt` |
| RUN02-P06-E1 | Aviso de stock inválido | `evidencias/v2.3/RUN02/P06/RUN02-P06-E1-captura.jpg` |
| RUN02-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P06/RUN02-P06-E2-red.json` |
| RUN02-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P06/RUN02-P06-E3-logs.txt` |
| RUN02-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.3/RUN02/P07/RUN02-P07-E1-captura.jpg` |
| RUN02-P07-E2 | Inventario recuperado | `evidencias/v2.3/RUN02/P07/RUN02-P07-E2-captura.jpg` |
| RUN02-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P07/RUN02-P07-E3-red.json` |
| RUN02-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P07/RUN02-P07-E4-logs.txt` |
| RUN02-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.3/RUN02/P08/RUN02-P08-E1-datos.json` |
| RUN02-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.3/RUN02/P08/RUN02-P08-E2-captura.jpg` |
| RUN02-P08-E3 | Carta sin el producto 6 | `evidencias/v2.3/RUN02/P08/RUN02-P08-E3-captura.jpg` |
| RUN02-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.3/RUN02/P08/RUN02-P08-E4-datos.json` |
| RUN02-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P08/RUN02-P08-E5-red.json` |
| RUN02-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P08/RUN02-P08-E6-logs.txt` |
| RUN02-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.3/RUN02/P09/RUN02-P09-E1-captura.jpg` |
| RUN02-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.3/RUN02/P09/RUN02-P09-E2-captura.jpg` |
| RUN02-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.3/RUN02/P09/RUN02-P09-E3-datos.json` |
| RUN02-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.3/RUN02/P09/RUN02-P09-E4-datos.json` |
| RUN02-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P09/RUN02-P09-E5-red.json` |
| RUN02-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P09/RUN02-P09-E6-logs.txt` |
| RUN02-P10-E1 | Rechazo por falta de stock | `evidencias/v2.3/RUN02/P10/RUN02-P10-E1-captura.jpg` |
| RUN02-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.3/RUN02/P10/RUN02-P10-E2-datos.json` |
| RUN02-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P10/RUN02-P10-E3-red.json` |
| RUN02-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P10/RUN02-P10-E4-logs.txt` |
| RUN02-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.3/RUN02/P33/RUN02-P33-E1-datos.json` |
| RUN02-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.3/RUN02/P33/RUN02-P33-E2-captura.jpg` |
| RUN02-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P33/RUN02-P33-E3-red.json` |
| RUN02-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P33/RUN02-P33-E4-logs.txt` |
| RUN02-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.3/RUN02/P11/RUN02-P11-E1-captura.jpg` |
| RUN02-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.3/RUN02/P11/RUN02-P11-E2-datos.json` |
| RUN02-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.3/RUN02/P11/RUN02-P11-E3-captura.jpg` |
| RUN02-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.3/RUN02/P11/RUN02-P11-E4-datos.json` |
| RUN02-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P11/RUN02-P11-E5-red.json` |
| RUN02-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P11/RUN02-P11-E6-logs.txt` |
| RUN02-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.3/RUN02/P12/RUN02-P12-E1-datos.json` |
| RUN02-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.3/RUN02/P12/RUN02-P12-E2-datos.json` |
| RUN02-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P12/RUN02-P12-E3-logs.txt` |
| RUN02-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.3/RUN02/P13/RUN02-P13-E1-datos.json` |
| RUN02-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.3/RUN02/P13/RUN02-P13-E2-captura.jpg` |
| RUN02-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P13/RUN02-P13-E3-red.json` |
| RUN02-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P13/RUN02-P13-E4-logs.txt` |
| RUN02-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.3/RUN02/P14/RUN02-P14-E1-datos.json` |
| RUN02-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.3/RUN02/P14/RUN02-P14-E2-captura.jpg` |
| RUN02-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P14/RUN02-P14-E3-red.json` |
| RUN02-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P14/RUN02-P14-E4-logs.txt` |
| RUN02-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.3/RUN02/P15/RUN02-P15-E1-captura.jpg` |
| RUN02-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.3/RUN02/P15/RUN02-P15-E2-captura.jpg` |
| RUN02-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P15/RUN02-P15-E3-red.json` |
| RUN02-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P15/RUN02-P15-E4-logs.txt` |
| RUN02-P19-E1 | Correo verificado | `evidencias/v2.3/RUN02/P19/RUN02-P19-E1-captura.jpg` |
| RUN02-P19-E2 | Usuario y cliente creados | `evidencias/v2.3/RUN02/P19/RUN02-P19-E2-datos.json` |
| RUN02-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.3/RUN02/P19/RUN02-P19-E3-captura.jpg` |
| RUN02-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P19/RUN02-P19-E4-red.json` |
| RUN02-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P19/RUN02-P19-E5-logs.txt` |
| RUN02-P20-E1 | RUT inválido rechazado | `evidencias/v2.3/RUN02/P20/RUN02-P20-E1-captura.jpg` |
| RUN02-P20-E2 | Código inválido rechazado | `evidencias/v2.3/RUN02/P20/RUN02-P20-E2-captura.jpg` |
| RUN02-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.3/RUN02/P20/RUN02-P20-E3-captura.jpg` |
| RUN02-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P20/RUN02-P20-E4-red.json` |
| RUN02-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P20/RUN02-P20-E5-logs.txt` |
| RUN02-P21-E1 | Datos guardados | `evidencias/v2.3/RUN02/P21/RUN02-P21-E1-captura.jpg` |
| RUN02-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.3/RUN02/P21/RUN02-P21-E2-captura.jpg` |
| RUN02-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.3/RUN02/P21/RUN02-P21-E3-datos.json` |
| RUN02-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P21/RUN02-P21-E4-red.json` |
| RUN02-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P21/RUN02-P21-E5-logs.txt` |
| RUN02-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.3/RUN02/P22/RUN02-P22-E1-captura.jpg` |
| RUN02-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.3/RUN02/P22/RUN02-P22-E2-captura.jpg` |
| RUN02-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN02/P22/RUN02-P22-E3-red.json` |
| RUN02-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN02/P22/RUN02-P22-E4-logs.txt` |

## RUN03 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.3 con cambios sin registrar; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN03-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.3/RUN03/P01/RUN03-P01-E1-captura.jpg` |
| RUN03-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.3/RUN03/P01/RUN03-P01-E2-captura.jpg` |
| RUN03-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P01/RUN03-P01-E3-red.json` |
| RUN03-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P01/RUN03-P01-E4-logs.txt` |
| RUN03-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.3/RUN03/P02/RUN03-P02-E1-captura.jpg` |
| RUN03-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P02/RUN03-P02-E2-red.json` |
| RUN03-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P02/RUN03-P02-E3-logs.txt` |
| RUN03-P03-E1 | Inventario antes del cambio | `evidencias/v2.3/RUN03/P03/RUN03-P03-E1-captura.jpg` |
| RUN03-P03-E2 | Inventario después de recargar | `evidencias/v2.3/RUN03/P03/RUN03-P03-E2-captura.jpg` |
| RUN03-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.3/RUN03/P03/RUN03-P03-E3-datos.json` |
| RUN03-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P03/RUN03-P03-E4-red.json` |
| RUN03-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P03/RUN03-P03-E5-logs.txt` |
| RUN03-P04-E1 | Producto agregado | `evidencias/v2.3/RUN03/P04/RUN03-P04-E1-captura.jpg` |
| RUN03-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.3/RUN03/P04/RUN03-P04-E2-datos.json` |
| RUN03-P04-E3 | Producto eliminado | `evidencias/v2.3/RUN03/P04/RUN03-P04-E3-captura.jpg` |
| RUN03-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.3/RUN03/P04/RUN03-P04-E4-datos.json` |
| RUN03-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P04/RUN03-P04-E5-red.json` |
| RUN03-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P04/RUN03-P04-E6-logs.txt` |
| RUN03-P05-E1 | Inventario visto por el dueño | `evidencias/v2.3/RUN03/P05/RUN03-P05-E1-captura.jpg` |
| RUN03-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P05/RUN03-P05-E2-red.json` |
| RUN03-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P05/RUN03-P05-E3-logs.txt` |
| RUN03-P06-E1 | Aviso de stock inválido | `evidencias/v2.3/RUN03/P06/RUN03-P06-E1-captura.jpg` |
| RUN03-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P06/RUN03-P06-E2-red.json` |
| RUN03-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P06/RUN03-P06-E3-logs.txt` |
| RUN03-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.3/RUN03/P07/RUN03-P07-E1-captura.jpg` |
| RUN03-P07-E2 | Inventario recuperado | `evidencias/v2.3/RUN03/P07/RUN03-P07-E2-captura.jpg` |
| RUN03-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P07/RUN03-P07-E3-red.json` |
| RUN03-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P07/RUN03-P07-E4-logs.txt` |
| RUN03-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.3/RUN03/P08/RUN03-P08-E1-datos.json` |
| RUN03-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.3/RUN03/P08/RUN03-P08-E2-captura.jpg` |
| RUN03-P08-E3 | Carta sin el producto 6 | `evidencias/v2.3/RUN03/P08/RUN03-P08-E3-captura.jpg` |
| RUN03-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.3/RUN03/P08/RUN03-P08-E4-datos.json` |
| RUN03-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P08/RUN03-P08-E5-red.json` |
| RUN03-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P08/RUN03-P08-E6-logs.txt` |
| RUN03-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.3/RUN03/P09/RUN03-P09-E1-captura.jpg` |
| RUN03-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.3/RUN03/P09/RUN03-P09-E2-captura.jpg` |
| RUN03-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.3/RUN03/P09/RUN03-P09-E3-datos.json` |
| RUN03-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.3/RUN03/P09/RUN03-P09-E4-datos.json` |
| RUN03-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P09/RUN03-P09-E5-red.json` |
| RUN03-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P09/RUN03-P09-E6-logs.txt` |
| RUN03-P10-E1 | Rechazo por falta de stock | `evidencias/v2.3/RUN03/P10/RUN03-P10-E1-captura.jpg` |
| RUN03-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.3/RUN03/P10/RUN03-P10-E2-datos.json` |
| RUN03-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P10/RUN03-P10-E3-red.json` |
| RUN03-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P10/RUN03-P10-E4-logs.txt` |
| RUN03-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.3/RUN03/P33/RUN03-P33-E1-datos.json` |
| RUN03-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.3/RUN03/P33/RUN03-P33-E2-captura.jpg` |
| RUN03-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P33/RUN03-P33-E3-red.json` |
| RUN03-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P33/RUN03-P33-E4-logs.txt` |
| RUN03-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.3/RUN03/P11/RUN03-P11-E1-captura.jpg` |
| RUN03-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.3/RUN03/P11/RUN03-P11-E2-datos.json` |
| RUN03-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.3/RUN03/P11/RUN03-P11-E3-captura.jpg` |
| RUN03-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.3/RUN03/P11/RUN03-P11-E4-datos.json` |
| RUN03-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P11/RUN03-P11-E5-red.json` |
| RUN03-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P11/RUN03-P11-E6-logs.txt` |
| RUN03-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.3/RUN03/P12/RUN03-P12-E1-datos.json` |
| RUN03-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.3/RUN03/P12/RUN03-P12-E2-datos.json` |
| RUN03-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P12/RUN03-P12-E3-logs.txt` |
| RUN03-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.3/RUN03/P13/RUN03-P13-E1-datos.json` |
| RUN03-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.3/RUN03/P13/RUN03-P13-E2-captura.jpg` |
| RUN03-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P13/RUN03-P13-E3-red.json` |
| RUN03-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P13/RUN03-P13-E4-logs.txt` |
| RUN03-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.3/RUN03/P14/RUN03-P14-E1-datos.json` |
| RUN03-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.3/RUN03/P14/RUN03-P14-E2-captura.jpg` |
| RUN03-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P14/RUN03-P14-E3-red.json` |
| RUN03-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P14/RUN03-P14-E4-logs.txt` |
| RUN03-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.3/RUN03/P15/RUN03-P15-E1-captura.jpg` |
| RUN03-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.3/RUN03/P15/RUN03-P15-E2-captura.jpg` |
| RUN03-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P15/RUN03-P15-E3-red.json` |
| RUN03-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P15/RUN03-P15-E4-logs.txt` |
| RUN03-P19-E1 | Correo verificado | `evidencias/v2.3/RUN03/P19/RUN03-P19-E1-captura.jpg` |
| RUN03-P19-E2 | Usuario y cliente creados | `evidencias/v2.3/RUN03/P19/RUN03-P19-E2-datos.json` |
| RUN03-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.3/RUN03/P19/RUN03-P19-E3-captura.jpg` |
| RUN03-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P19/RUN03-P19-E4-red.json` |
| RUN03-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P19/RUN03-P19-E5-logs.txt` |
| RUN03-P20-E1 | RUT inválido rechazado | `evidencias/v2.3/RUN03/P20/RUN03-P20-E1-captura.jpg` |
| RUN03-P20-E2 | Código inválido rechazado | `evidencias/v2.3/RUN03/P20/RUN03-P20-E2-captura.jpg` |
| RUN03-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.3/RUN03/P20/RUN03-P20-E3-captura.jpg` |
| RUN03-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P20/RUN03-P20-E4-red.json` |
| RUN03-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P20/RUN03-P20-E5-logs.txt` |
| RUN03-P21-E1 | Datos guardados | `evidencias/v2.3/RUN03/P21/RUN03-P21-E1-captura.jpg` |
| RUN03-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.3/RUN03/P21/RUN03-P21-E2-captura.jpg` |
| RUN03-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.3/RUN03/P21/RUN03-P21-E3-datos.json` |
| RUN03-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P21/RUN03-P21-E4-red.json` |
| RUN03-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P21/RUN03-P21-E5-logs.txt` |
| RUN03-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.3/RUN03/P22/RUN03-P22-E1-captura.jpg` |
| RUN03-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.3/RUN03/P22/RUN03-P22-E2-captura.jpg` |
| RUN03-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN03/P22/RUN03-P22-E3-red.json` |
| RUN03-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN03/P22/RUN03-P22-E4-logs.txt` |

## RUN04 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.3 con cambios sin registrar; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN04-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.3/RUN04/P01/RUN04-P01-E1-captura.jpg` |
| RUN04-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.3/RUN04/P01/RUN04-P01-E2-captura.jpg` |
| RUN04-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P01/RUN04-P01-E3-red.json` |
| RUN04-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P01/RUN04-P01-E4-logs.txt` |
| RUN04-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.3/RUN04/P02/RUN04-P02-E1-captura.jpg` |
| RUN04-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P02/RUN04-P02-E2-red.json` |
| RUN04-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P02/RUN04-P02-E3-logs.txt` |
| RUN04-P03-E1 | Inventario antes del cambio | `evidencias/v2.3/RUN04/P03/RUN04-P03-E1-captura.jpg` |
| RUN04-P03-E2 | Inventario después de recargar | `evidencias/v2.3/RUN04/P03/RUN04-P03-E2-captura.jpg` |
| RUN04-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.3/RUN04/P03/RUN04-P03-E3-datos.json` |
| RUN04-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P03/RUN04-P03-E4-red.json` |
| RUN04-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P03/RUN04-P03-E5-logs.txt` |
| RUN04-P04-E1 | Producto agregado | `evidencias/v2.3/RUN04/P04/RUN04-P04-E1-captura.jpg` |
| RUN04-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.3/RUN04/P04/RUN04-P04-E2-datos.json` |
| RUN04-P04-E3 | Producto eliminado | `evidencias/v2.3/RUN04/P04/RUN04-P04-E3-captura.jpg` |
| RUN04-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.3/RUN04/P04/RUN04-P04-E4-datos.json` |
| RUN04-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P04/RUN04-P04-E5-red.json` |
| RUN04-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P04/RUN04-P04-E6-logs.txt` |
| RUN04-P05-E1 | Inventario visto por el dueño | `evidencias/v2.3/RUN04/P05/RUN04-P05-E1-captura.jpg` |
| RUN04-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P05/RUN04-P05-E2-red.json` |
| RUN04-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P05/RUN04-P05-E3-logs.txt` |
| RUN04-P06-E1 | Aviso de stock inválido | `evidencias/v2.3/RUN04/P06/RUN04-P06-E1-captura.jpg` |
| RUN04-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P06/RUN04-P06-E2-red.json` |
| RUN04-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P06/RUN04-P06-E3-logs.txt` |
| RUN04-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.3/RUN04/P07/RUN04-P07-E1-captura.jpg` |
| RUN04-P07-E2 | Inventario recuperado | `evidencias/v2.3/RUN04/P07/RUN04-P07-E2-captura.jpg` |
| RUN04-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P07/RUN04-P07-E3-red.json` |
| RUN04-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P07/RUN04-P07-E4-logs.txt` |
| RUN04-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.3/RUN04/P08/RUN04-P08-E1-datos.json` |
| RUN04-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.3/RUN04/P08/RUN04-P08-E2-captura.jpg` |
| RUN04-P08-E3 | Carta sin el producto 6 | `evidencias/v2.3/RUN04/P08/RUN04-P08-E3-captura.jpg` |
| RUN04-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.3/RUN04/P08/RUN04-P08-E4-datos.json` |
| RUN04-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P08/RUN04-P08-E5-red.json` |
| RUN04-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P08/RUN04-P08-E6-logs.txt` |
| RUN04-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.3/RUN04/P09/RUN04-P09-E1-captura.jpg` |
| RUN04-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.3/RUN04/P09/RUN04-P09-E2-captura.jpg` |
| RUN04-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.3/RUN04/P09/RUN04-P09-E3-datos.json` |
| RUN04-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.3/RUN04/P09/RUN04-P09-E4-datos.json` |
| RUN04-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P09/RUN04-P09-E5-red.json` |
| RUN04-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P09/RUN04-P09-E6-logs.txt` |
| RUN04-P10-E1 | Rechazo por falta de stock | `evidencias/v2.3/RUN04/P10/RUN04-P10-E1-captura.jpg` |
| RUN04-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.3/RUN04/P10/RUN04-P10-E2-datos.json` |
| RUN04-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P10/RUN04-P10-E3-red.json` |
| RUN04-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P10/RUN04-P10-E4-logs.txt` |
| RUN04-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.3/RUN04/P33/RUN04-P33-E1-datos.json` |
| RUN04-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.3/RUN04/P33/RUN04-P33-E2-captura.jpg` |
| RUN04-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P33/RUN04-P33-E3-red.json` |
| RUN04-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P33/RUN04-P33-E4-logs.txt` |
| RUN04-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.3/RUN04/P11/RUN04-P11-E1-captura.jpg` |
| RUN04-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.3/RUN04/P11/RUN04-P11-E2-datos.json` |
| RUN04-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.3/RUN04/P11/RUN04-P11-E3-captura.jpg` |
| RUN04-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.3/RUN04/P11/RUN04-P11-E4-datos.json` |
| RUN04-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P11/RUN04-P11-E5-red.json` |
| RUN04-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P11/RUN04-P11-E6-logs.txt` |
| RUN04-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.3/RUN04/P12/RUN04-P12-E1-datos.json` |
| RUN04-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.3/RUN04/P12/RUN04-P12-E2-datos.json` |
| RUN04-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P12/RUN04-P12-E3-logs.txt` |
| RUN04-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.3/RUN04/P13/RUN04-P13-E1-datos.json` |
| RUN04-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.3/RUN04/P13/RUN04-P13-E2-captura.jpg` |
| RUN04-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P13/RUN04-P13-E3-red.json` |
| RUN04-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P13/RUN04-P13-E4-logs.txt` |
| RUN04-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.3/RUN04/P14/RUN04-P14-E1-datos.json` |
| RUN04-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.3/RUN04/P14/RUN04-P14-E2-captura.jpg` |
| RUN04-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P14/RUN04-P14-E3-red.json` |
| RUN04-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P14/RUN04-P14-E4-logs.txt` |
| RUN04-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.3/RUN04/P15/RUN04-P15-E1-captura.jpg` |
| RUN04-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.3/RUN04/P15/RUN04-P15-E2-captura.jpg` |
| RUN04-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P15/RUN04-P15-E3-red.json` |
| RUN04-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P15/RUN04-P15-E4-logs.txt` |
| RUN04-P19-E1 | Correo verificado | `evidencias/v2.3/RUN04/P19/RUN04-P19-E1-captura.jpg` |
| RUN04-P19-E2 | Usuario y cliente creados | `evidencias/v2.3/RUN04/P19/RUN04-P19-E2-datos.json` |
| RUN04-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.3/RUN04/P19/RUN04-P19-E3-captura.jpg` |
| RUN04-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P19/RUN04-P19-E4-red.json` |
| RUN04-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P19/RUN04-P19-E5-logs.txt` |
| RUN04-P20-E1 | RUT inválido rechazado | `evidencias/v2.3/RUN04/P20/RUN04-P20-E1-captura.jpg` |
| RUN04-P20-E2 | Código inválido rechazado | `evidencias/v2.3/RUN04/P20/RUN04-P20-E2-captura.jpg` |
| RUN04-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.3/RUN04/P20/RUN04-P20-E3-captura.jpg` |
| RUN04-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P20/RUN04-P20-E4-red.json` |
| RUN04-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P20/RUN04-P20-E5-logs.txt` |
| RUN04-P21-E1 | Datos guardados | `evidencias/v2.3/RUN04/P21/RUN04-P21-E1-captura.jpg` |
| RUN04-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.3/RUN04/P21/RUN04-P21-E2-captura.jpg` |
| RUN04-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.3/RUN04/P21/RUN04-P21-E3-datos.json` |
| RUN04-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P21/RUN04-P21-E4-red.json` |
| RUN04-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P21/RUN04-P21-E5-logs.txt` |
| RUN04-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.3/RUN04/P22/RUN04-P22-E1-captura.jpg` |
| RUN04-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.3/RUN04/P22/RUN04-P22-E2-captura.jpg` |
| RUN04-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/RUN04/P22/RUN04-P22-E3-red.json` |
| RUN04-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/RUN04/P22/RUN04-P22-E4-logs.txt` |

## RUN05 (escritorio 1366 x 768; versión v2.4; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN05-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.4/RUN05/P01/RUN05-P01-E1-captura.jpg` |
| RUN05-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.4/RUN05/P01/RUN05-P01-E2-captura.jpg` |
| RUN05-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P01/RUN05-P01-E3-red.json` |
| RUN05-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P01/RUN05-P01-E4-logs.txt` |
| RUN05-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.4/RUN05/P02/RUN05-P02-E1-captura.jpg` |
| RUN05-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P02/RUN05-P02-E2-red.json` |
| RUN05-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P02/RUN05-P02-E3-logs.txt` |
| RUN05-P03-E1 | Inventario antes del cambio | `evidencias/v2.4/RUN05/P03/RUN05-P03-E1-captura.jpg` |
| RUN05-P03-E2 | Inventario después de recargar | `evidencias/v2.4/RUN05/P03/RUN05-P03-E2-captura.jpg` |
| RUN05-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.4/RUN05/P03/RUN05-P03-E3-datos.json` |
| RUN05-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P03/RUN05-P03-E4-red.json` |
| RUN05-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P03/RUN05-P03-E5-logs.txt` |
| RUN05-P04-E1 | Producto agregado | `evidencias/v2.4/RUN05/P04/RUN05-P04-E1-captura.jpg` |
| RUN05-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.4/RUN05/P04/RUN05-P04-E2-datos.json` |
| RUN05-P04-E3 | Producto eliminado | `evidencias/v2.4/RUN05/P04/RUN05-P04-E3-captura.jpg` |
| RUN05-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.4/RUN05/P04/RUN05-P04-E4-datos.json` |
| RUN05-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P04/RUN05-P04-E5-red.json` |
| RUN05-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P04/RUN05-P04-E6-logs.txt` |
| RUN05-P05-E1 | Inventario visto por el dueño | `evidencias/v2.4/RUN05/P05/RUN05-P05-E1-captura.jpg` |
| RUN05-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P05/RUN05-P05-E2-red.json` |
| RUN05-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P05/RUN05-P05-E3-logs.txt` |
| RUN05-P06-E1 | Aviso de stock inválido | `evidencias/v2.4/RUN05/P06/RUN05-P06-E1-captura.jpg` |
| RUN05-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P06/RUN05-P06-E2-red.json` |
| RUN05-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P06/RUN05-P06-E3-logs.txt` |
| RUN05-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.4/RUN05/P07/RUN05-P07-E1-captura.jpg` |
| RUN05-P07-E2 | Inventario recuperado | `evidencias/v2.4/RUN05/P07/RUN05-P07-E2-captura.jpg` |
| RUN05-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P07/RUN05-P07-E3-red.json` |
| RUN05-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P07/RUN05-P07-E4-logs.txt` |
| RUN05-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.4/RUN05/P08/RUN05-P08-E1-datos.json` |
| RUN05-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.4/RUN05/P08/RUN05-P08-E2-captura.jpg` |
| RUN05-P08-E3 | Carta sin el producto 6 | `evidencias/v2.4/RUN05/P08/RUN05-P08-E3-captura.jpg` |
| RUN05-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.4/RUN05/P08/RUN05-P08-E4-datos.json` |
| RUN05-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P08/RUN05-P08-E5-red.json` |
| RUN05-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P08/RUN05-P08-E6-logs.txt` |
| RUN05-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.4/RUN05/P09/RUN05-P09-E1-captura.jpg` |
| RUN05-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.4/RUN05/P09/RUN05-P09-E2-captura.jpg` |
| RUN05-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.4/RUN05/P09/RUN05-P09-E3-datos.json` |
| RUN05-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.4/RUN05/P09/RUN05-P09-E4-datos.json` |
| RUN05-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P09/RUN05-P09-E5-red.json` |
| RUN05-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P09/RUN05-P09-E6-logs.txt` |
| RUN05-P10-E1 | Rechazo por falta de stock | `evidencias/v2.4/RUN05/P10/RUN05-P10-E1-captura.jpg` |
| RUN05-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.4/RUN05/P10/RUN05-P10-E2-datos.json` |
| RUN05-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P10/RUN05-P10-E3-red.json` |
| RUN05-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P10/RUN05-P10-E4-logs.txt` |
| RUN05-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.4/RUN05/P33/RUN05-P33-E1-datos.json` |
| RUN05-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.4/RUN05/P33/RUN05-P33-E2-captura.jpg` |
| RUN05-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P33/RUN05-P33-E3-red.json` |
| RUN05-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P33/RUN05-P33-E4-logs.txt` |
| RUN05-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.4/RUN05/P11/RUN05-P11-E1-captura.jpg` |
| RUN05-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.4/RUN05/P11/RUN05-P11-E2-datos.json` |
| RUN05-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.4/RUN05/P11/RUN05-P11-E3-captura.jpg` |
| RUN05-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.4/RUN05/P11/RUN05-P11-E4-datos.json` |
| RUN05-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P11/RUN05-P11-E5-red.json` |
| RUN05-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P11/RUN05-P11-E6-logs.txt` |
| RUN05-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.4/RUN05/P12/RUN05-P12-E1-datos.json` |
| RUN05-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.4/RUN05/P12/RUN05-P12-E2-datos.json` |
| RUN05-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P12/RUN05-P12-E3-logs.txt` |
| RUN05-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.4/RUN05/P13/RUN05-P13-E1-datos.json` |
| RUN05-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.4/RUN05/P13/RUN05-P13-E2-captura.jpg` |
| RUN05-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P13/RUN05-P13-E3-red.json` |
| RUN05-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P13/RUN05-P13-E4-logs.txt` |
| RUN05-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.4/RUN05/P14/RUN05-P14-E1-datos.json` |
| RUN05-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.4/RUN05/P14/RUN05-P14-E2-captura.jpg` |
| RUN05-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P14/RUN05-P14-E3-red.json` |
| RUN05-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P14/RUN05-P14-E4-logs.txt` |
| RUN05-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.4/RUN05/P15/RUN05-P15-E1-captura.jpg` |
| RUN05-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.4/RUN05/P15/RUN05-P15-E2-captura.jpg` |
| RUN05-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P15/RUN05-P15-E3-red.json` |
| RUN05-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P15/RUN05-P15-E4-logs.txt` |
| RUN05-P16-E1 | Respuesta de la consulta demasiado profunda | `evidencias/v2.4/RUN05/P16/RUN05-P16-E1-datos.json` |
| RUN05-P16-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P16/RUN05-P16-E2-red.json` |
| RUN05-P16-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P16/RUN05-P16-E3-logs.txt` |
| RUN05-P17-E1 | Pedido anulado | `evidencias/v2.4/RUN05/P17/RUN05-P17-E1-captura.jpg` |
| RUN05-P17-E2 | Pedido y stock después de anular | `evidencias/v2.4/RUN05/P17/RUN05-P17-E2-datos.json` |
| RUN05-P17-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P17/RUN05-P17-E3-red.json` |
| RUN05-P17-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P17/RUN05-P17-E4-logs.txt` |
| RUN05-P18-E1 | Rechazo del motivo corto | `evidencias/v2.4/RUN05/P18/RUN05-P18-E1-captura.jpg` |
| RUN05-P18-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P18/RUN05-P18-E2-red.json` |
| RUN05-P18-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P18/RUN05-P18-E3-logs.txt` |
| RUN05-P19-E1 | Correo verificado | `evidencias/v2.4/RUN05/P19/RUN05-P19-E1-captura.jpg` |
| RUN05-P19-E2 | Usuario y cliente creados | `evidencias/v2.4/RUN05/P19/RUN05-P19-E2-datos.json` |
| RUN05-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.4/RUN05/P19/RUN05-P19-E3-captura.jpg` |
| RUN05-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P19/RUN05-P19-E4-red.json` |
| RUN05-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P19/RUN05-P19-E5-logs.txt` |
| RUN05-P20-E1 | RUT inválido rechazado | `evidencias/v2.4/RUN05/P20/RUN05-P20-E1-captura.jpg` |
| RUN05-P20-E2 | Código inválido rechazado | `evidencias/v2.4/RUN05/P20/RUN05-P20-E2-captura.jpg` |
| RUN05-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.4/RUN05/P20/RUN05-P20-E3-captura.jpg` |
| RUN05-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P20/RUN05-P20-E4-red.json` |
| RUN05-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P20/RUN05-P20-E5-logs.txt` |
| RUN05-P21-E1 | Datos guardados | `evidencias/v2.4/RUN05/P21/RUN05-P21-E1-captura.jpg` |
| RUN05-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.4/RUN05/P21/RUN05-P21-E2-captura.jpg` |
| RUN05-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.4/RUN05/P21/RUN05-P21-E3-datos.json` |
| RUN05-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P21/RUN05-P21-E4-red.json` |
| RUN05-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P21/RUN05-P21-E5-logs.txt` |
| RUN05-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.4/RUN05/P22/RUN05-P22-E1-captura.jpg` |
| RUN05-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.4/RUN05/P22/RUN05-P22-E2-captura.jpg` |
| RUN05-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P22/RUN05-P22-E3-red.json` |
| RUN05-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P22/RUN05-P22-E4-logs.txt` |
| RUN05-P23-E1 | Confirmación del contacto | `evidencias/v2.4/RUN05/P23/RUN05-P23-E1-captura.jpg` |
| RUN05-P23-E2 | Mensaje en fn_clients.contact_messages | `evidencias/v2.4/RUN05/P23/RUN05-P23-E2-datos.json` |
| RUN05-P23-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P23/RUN05-P23-E3-red.json` |
| RUN05-P23-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P23/RUN05-P23-E4-logs.txt` |
| RUN05-P24-E1 | Cliente editado y dado de baja | `evidencias/v2.4/RUN05/P24/RUN05-P24-E1-captura.jpg` |
| RUN05-P24-E2 | Pedro en clients y users | `evidencias/v2.4/RUN05/P24/RUN05-P24-E2-datos.json` |
| RUN05-P24-E3 | Inicio de sesión de la cuenta dada de baja | `evidencias/v2.4/RUN05/P24/RUN05-P24-E3-captura.jpg` |
| RUN05-P24-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P24/RUN05-P24-E4-red.json` |
| RUN05-P24-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P24/RUN05-P24-E5-logs.txt` |
| RUN05-P25-E1 | Usuario creado y con perfil cambiado | `evidencias/v2.4/RUN05/P25/RUN05-P25-E1-captura.jpg` |
| RUN05-P25-E2 | Usuario en fn_auth.users | `evidencias/v2.4/RUN05/P25/RUN05-P25-E2-datos.json` |
| RUN05-P25-E3 | La cuenta nueva entra con el perfil despacho | `evidencias/v2.4/RUN05/P25/RUN05-P25-E3-captura.jpg` |
| RUN05-P25-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P25/RUN05-P25-E4-red.json` |
| RUN05-P25-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P25/RUN05-P25-E5-logs.txt` |
| RUN05-P26-E1 | Administración vista por un cliente | `evidencias/v2.4/RUN05/P26/RUN05-P26-E1-captura.jpg` |
| RUN05-P26-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P26/RUN05-P26-E2-red.json` |
| RUN05-P26-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P26/RUN05-P26-E3-logs.txt` |
| RUN05-P27-E1 | Pedido recibido en vivo en el panel de despacho | `evidencias/v2.4/RUN05/P27/RUN05-P27-E1-captura.jpg` |
| RUN05-P27-E2 | Pedido en MongoDB después de avanzar | `evidencias/v2.4/RUN05/P27/RUN05-P27-E2-datos.json` |
| RUN05-P27-E3 | Pedido en preparación | `evidencias/v2.4/RUN05/P27/RUN05-P27-E3-captura.jpg` |
| RUN05-P27-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P27/RUN05-P27-E4-red.json` |
| RUN05-P27-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P27/RUN05-P27-E5-logs.txt` |
| RUN05-P28-E1 | Estado de la pantalla al terminar la prueba | `evidencias/v2.4/RUN05/P28/RUN05-P28-E1-captura.jpg` |
| RUN05-P28-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P28/RUN05-P28-E2-red.json` |
| RUN05-P28-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P28/RUN05-P28-E3-logs.txt` |
| RUN05-P29-E1 | Boleta emitida | `evidencias/v2.4/RUN05/P29/RUN05-P29-E1-captura.jpg` |
| RUN05-P29-E2 | Boletas del pedido en fn_orders.receipts | `evidencias/v2.4/RUN05/P29/RUN05-P29-E2-datos.json` |
| RUN05-P29-E3 | Ana ve la boleta en Mis pedidos | `evidencias/v2.4/RUN05/P29/RUN05-P29-E3-captura.jpg` |
| RUN05-P29-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P29/RUN05-P29-E4-red.json` |
| RUN05-P29-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P29/RUN05-P29-E5-logs.txt` |
| RUN05-P30-E1 | Pedidos vendidos del mes en fn_orders.orders | `evidencias/v2.4/RUN05/P30/RUN05-P30-E1-datos.json` |
| RUN05-P30-E2 | Reporte del dueño | `evidencias/v2.4/RUN05/P30/RUN05-P30-E2-captura.jpg` |
| RUN05-P30-E3 | Reporte visto por el cajero | `evidencias/v2.4/RUN05/P30/RUN05-P30-E3-captura.jpg` |
| RUN05-P30-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P30/RUN05-P30-E4-red.json` |
| RUN05-P30-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P30/RUN05-P30-E5-logs.txt` |
| RUN05-P32-E1 | Límite de intentos de inicio de sesión | `evidencias/v2.4/RUN05/P32/RUN05-P32-E1-captura.jpg` |
| RUN05-P32-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN05/P32/RUN05-P32-E2-red.json` |
| RUN05-P32-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN05/P32/RUN05-P32-E3-logs.txt` |

## RUN06 (escritorio 1366 x 768; versión v2.4; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN06-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.4/RUN06/P01/RUN06-P01-E1-captura.jpg` |
| RUN06-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.4/RUN06/P01/RUN06-P01-E2-captura.jpg` |
| RUN06-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P01/RUN06-P01-E3-red.json` |
| RUN06-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P01/RUN06-P01-E4-logs.txt` |
| RUN06-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.4/RUN06/P02/RUN06-P02-E1-captura.jpg` |
| RUN06-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P02/RUN06-P02-E2-red.json` |
| RUN06-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P02/RUN06-P02-E3-logs.txt` |
| RUN06-P03-E1 | Inventario antes del cambio | `evidencias/v2.4/RUN06/P03/RUN06-P03-E1-captura.jpg` |
| RUN06-P03-E2 | Inventario después de recargar | `evidencias/v2.4/RUN06/P03/RUN06-P03-E2-captura.jpg` |
| RUN06-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.4/RUN06/P03/RUN06-P03-E3-datos.json` |
| RUN06-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P03/RUN06-P03-E4-red.json` |
| RUN06-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P03/RUN06-P03-E5-logs.txt` |
| RUN06-P04-E1 | Producto agregado | `evidencias/v2.4/RUN06/P04/RUN06-P04-E1-captura.jpg` |
| RUN06-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.4/RUN06/P04/RUN06-P04-E2-datos.json` |
| RUN06-P04-E3 | Producto eliminado | `evidencias/v2.4/RUN06/P04/RUN06-P04-E3-captura.jpg` |
| RUN06-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.4/RUN06/P04/RUN06-P04-E4-datos.json` |
| RUN06-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P04/RUN06-P04-E5-red.json` |
| RUN06-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P04/RUN06-P04-E6-logs.txt` |
| RUN06-P05-E1 | Inventario visto por el dueño | `evidencias/v2.4/RUN06/P05/RUN06-P05-E1-captura.jpg` |
| RUN06-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P05/RUN06-P05-E2-red.json` |
| RUN06-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P05/RUN06-P05-E3-logs.txt` |
| RUN06-P06-E1 | Aviso de stock inválido | `evidencias/v2.4/RUN06/P06/RUN06-P06-E1-captura.jpg` |
| RUN06-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P06/RUN06-P06-E2-red.json` |
| RUN06-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P06/RUN06-P06-E3-logs.txt` |
| RUN06-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.4/RUN06/P07/RUN06-P07-E1-captura.jpg` |
| RUN06-P07-E2 | Inventario recuperado | `evidencias/v2.4/RUN06/P07/RUN06-P07-E2-captura.jpg` |
| RUN06-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P07/RUN06-P07-E3-red.json` |
| RUN06-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P07/RUN06-P07-E4-logs.txt` |
| RUN06-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.4/RUN06/P08/RUN06-P08-E1-datos.json` |
| RUN06-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.4/RUN06/P08/RUN06-P08-E2-captura.jpg` |
| RUN06-P08-E3 | Carta sin el producto 6 | `evidencias/v2.4/RUN06/P08/RUN06-P08-E3-captura.jpg` |
| RUN06-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.4/RUN06/P08/RUN06-P08-E4-datos.json` |
| RUN06-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P08/RUN06-P08-E5-red.json` |
| RUN06-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P08/RUN06-P08-E6-logs.txt` |
| RUN06-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.4/RUN06/P09/RUN06-P09-E1-captura.jpg` |
| RUN06-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.4/RUN06/P09/RUN06-P09-E2-captura.jpg` |
| RUN06-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.4/RUN06/P09/RUN06-P09-E3-datos.json` |
| RUN06-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.4/RUN06/P09/RUN06-P09-E4-datos.json` |
| RUN06-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P09/RUN06-P09-E5-red.json` |
| RUN06-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P09/RUN06-P09-E6-logs.txt` |
| RUN06-P10-E1 | Rechazo por falta de stock | `evidencias/v2.4/RUN06/P10/RUN06-P10-E1-captura.jpg` |
| RUN06-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.4/RUN06/P10/RUN06-P10-E2-datos.json` |
| RUN06-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P10/RUN06-P10-E3-red.json` |
| RUN06-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P10/RUN06-P10-E4-logs.txt` |
| RUN06-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.4/RUN06/P33/RUN06-P33-E1-datos.json` |
| RUN06-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.4/RUN06/P33/RUN06-P33-E2-captura.jpg` |
| RUN06-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P33/RUN06-P33-E3-red.json` |
| RUN06-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P33/RUN06-P33-E4-logs.txt` |
| RUN06-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.4/RUN06/P11/RUN06-P11-E1-captura.jpg` |
| RUN06-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.4/RUN06/P11/RUN06-P11-E2-datos.json` |
| RUN06-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.4/RUN06/P11/RUN06-P11-E3-captura.jpg` |
| RUN06-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.4/RUN06/P11/RUN06-P11-E4-datos.json` |
| RUN06-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P11/RUN06-P11-E5-red.json` |
| RUN06-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P11/RUN06-P11-E6-logs.txt` |
| RUN06-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.4/RUN06/P12/RUN06-P12-E1-datos.json` |
| RUN06-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.4/RUN06/P12/RUN06-P12-E2-datos.json` |
| RUN06-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P12/RUN06-P12-E3-logs.txt` |
| RUN06-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.4/RUN06/P13/RUN06-P13-E1-datos.json` |
| RUN06-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.4/RUN06/P13/RUN06-P13-E2-captura.jpg` |
| RUN06-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P13/RUN06-P13-E3-red.json` |
| RUN06-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P13/RUN06-P13-E4-logs.txt` |
| RUN06-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.4/RUN06/P14/RUN06-P14-E1-datos.json` |
| RUN06-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.4/RUN06/P14/RUN06-P14-E2-captura.jpg` |
| RUN06-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P14/RUN06-P14-E3-red.json` |
| RUN06-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P14/RUN06-P14-E4-logs.txt` |
| RUN06-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.4/RUN06/P15/RUN06-P15-E1-captura.jpg` |
| RUN06-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.4/RUN06/P15/RUN06-P15-E2-captura.jpg` |
| RUN06-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P15/RUN06-P15-E3-red.json` |
| RUN06-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P15/RUN06-P15-E4-logs.txt` |
| RUN06-P19-E1 | Correo verificado | `evidencias/v2.4/RUN06/P19/RUN06-P19-E1-captura.jpg` |
| RUN06-P19-E2 | Usuario y cliente creados | `evidencias/v2.4/RUN06/P19/RUN06-P19-E2-datos.json` |
| RUN06-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.4/RUN06/P19/RUN06-P19-E3-captura.jpg` |
| RUN06-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P19/RUN06-P19-E4-red.json` |
| RUN06-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P19/RUN06-P19-E5-logs.txt` |
| RUN06-P20-E1 | RUT inválido rechazado | `evidencias/v2.4/RUN06/P20/RUN06-P20-E1-captura.jpg` |
| RUN06-P20-E2 | Código inválido rechazado | `evidencias/v2.4/RUN06/P20/RUN06-P20-E2-captura.jpg` |
| RUN06-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.4/RUN06/P20/RUN06-P20-E3-captura.jpg` |
| RUN06-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P20/RUN06-P20-E4-red.json` |
| RUN06-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P20/RUN06-P20-E5-logs.txt` |
| RUN06-P21-E1 | Datos guardados | `evidencias/v2.4/RUN06/P21/RUN06-P21-E1-captura.jpg` |
| RUN06-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.4/RUN06/P21/RUN06-P21-E2-captura.jpg` |
| RUN06-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.4/RUN06/P21/RUN06-P21-E3-datos.json` |
| RUN06-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P21/RUN06-P21-E4-red.json` |
| RUN06-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P21/RUN06-P21-E5-logs.txt` |
| RUN06-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.4/RUN06/P22/RUN06-P22-E1-captura.jpg` |
| RUN06-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.4/RUN06/P22/RUN06-P22-E2-captura.jpg` |
| RUN06-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN06/P22/RUN06-P22-E3-red.json` |
| RUN06-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN06/P22/RUN06-P22-E4-logs.txt` |

## RUN07 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.4; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN07-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.4/RUN07/P01/RUN07-P01-E1-captura.jpg` |
| RUN07-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.4/RUN07/P01/RUN07-P01-E2-captura.jpg` |
| RUN07-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P01/RUN07-P01-E3-red.json` |
| RUN07-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P01/RUN07-P01-E4-logs.txt` |
| RUN07-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.4/RUN07/P02/RUN07-P02-E1-captura.jpg` |
| RUN07-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P02/RUN07-P02-E2-red.json` |
| RUN07-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P02/RUN07-P02-E3-logs.txt` |
| RUN07-P03-E1 | Inventario antes del cambio | `evidencias/v2.4/RUN07/P03/RUN07-P03-E1-captura.jpg` |
| RUN07-P03-E2 | Inventario después de recargar | `evidencias/v2.4/RUN07/P03/RUN07-P03-E2-captura.jpg` |
| RUN07-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.4/RUN07/P03/RUN07-P03-E3-datos.json` |
| RUN07-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P03/RUN07-P03-E4-red.json` |
| RUN07-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P03/RUN07-P03-E5-logs.txt` |
| RUN07-P04-E1 | Producto agregado | `evidencias/v2.4/RUN07/P04/RUN07-P04-E1-captura.jpg` |
| RUN07-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.4/RUN07/P04/RUN07-P04-E2-datos.json` |
| RUN07-P04-E3 | Producto eliminado | `evidencias/v2.4/RUN07/P04/RUN07-P04-E3-captura.jpg` |
| RUN07-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.4/RUN07/P04/RUN07-P04-E4-datos.json` |
| RUN07-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P04/RUN07-P04-E5-red.json` |
| RUN07-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P04/RUN07-P04-E6-logs.txt` |
| RUN07-P05-E1 | Inventario visto por el dueño | `evidencias/v2.4/RUN07/P05/RUN07-P05-E1-captura.jpg` |
| RUN07-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P05/RUN07-P05-E2-red.json` |
| RUN07-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P05/RUN07-P05-E3-logs.txt` |
| RUN07-P06-E1 | Aviso de stock inválido | `evidencias/v2.4/RUN07/P06/RUN07-P06-E1-captura.jpg` |
| RUN07-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P06/RUN07-P06-E2-red.json` |
| RUN07-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P06/RUN07-P06-E3-logs.txt` |
| RUN07-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.4/RUN07/P07/RUN07-P07-E1-captura.jpg` |
| RUN07-P07-E2 | Inventario recuperado | `evidencias/v2.4/RUN07/P07/RUN07-P07-E2-captura.jpg` |
| RUN07-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P07/RUN07-P07-E3-red.json` |
| RUN07-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P07/RUN07-P07-E4-logs.txt` |
| RUN07-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.4/RUN07/P08/RUN07-P08-E1-datos.json` |
| RUN07-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.4/RUN07/P08/RUN07-P08-E2-captura.jpg` |
| RUN07-P08-E3 | Carta sin el producto 6 | `evidencias/v2.4/RUN07/P08/RUN07-P08-E3-captura.jpg` |
| RUN07-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.4/RUN07/P08/RUN07-P08-E4-datos.json` |
| RUN07-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P08/RUN07-P08-E5-red.json` |
| RUN07-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P08/RUN07-P08-E6-logs.txt` |
| RUN07-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.4/RUN07/P09/RUN07-P09-E1-captura.jpg` |
| RUN07-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.4/RUN07/P09/RUN07-P09-E2-captura.jpg` |
| RUN07-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.4/RUN07/P09/RUN07-P09-E3-datos.json` |
| RUN07-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.4/RUN07/P09/RUN07-P09-E4-datos.json` |
| RUN07-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P09/RUN07-P09-E5-red.json` |
| RUN07-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P09/RUN07-P09-E6-logs.txt` |
| RUN07-P10-E1 | Rechazo por falta de stock | `evidencias/v2.4/RUN07/P10/RUN07-P10-E1-captura.jpg` |
| RUN07-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.4/RUN07/P10/RUN07-P10-E2-datos.json` |
| RUN07-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P10/RUN07-P10-E3-red.json` |
| RUN07-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P10/RUN07-P10-E4-logs.txt` |
| RUN07-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.4/RUN07/P33/RUN07-P33-E1-datos.json` |
| RUN07-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.4/RUN07/P33/RUN07-P33-E2-captura.jpg` |
| RUN07-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P33/RUN07-P33-E3-red.json` |
| RUN07-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P33/RUN07-P33-E4-logs.txt` |
| RUN07-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.4/RUN07/P11/RUN07-P11-E1-captura.jpg` |
| RUN07-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.4/RUN07/P11/RUN07-P11-E2-datos.json` |
| RUN07-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.4/RUN07/P11/RUN07-P11-E3-captura.jpg` |
| RUN07-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.4/RUN07/P11/RUN07-P11-E4-datos.json` |
| RUN07-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P11/RUN07-P11-E5-red.json` |
| RUN07-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P11/RUN07-P11-E6-logs.txt` |
| RUN07-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.4/RUN07/P12/RUN07-P12-E1-datos.json` |
| RUN07-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.4/RUN07/P12/RUN07-P12-E2-datos.json` |
| RUN07-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P12/RUN07-P12-E3-logs.txt` |
| RUN07-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.4/RUN07/P13/RUN07-P13-E1-datos.json` |
| RUN07-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.4/RUN07/P13/RUN07-P13-E2-captura.jpg` |
| RUN07-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P13/RUN07-P13-E3-red.json` |
| RUN07-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P13/RUN07-P13-E4-logs.txt` |
| RUN07-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.4/RUN07/P14/RUN07-P14-E1-datos.json` |
| RUN07-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.4/RUN07/P14/RUN07-P14-E2-captura.jpg` |
| RUN07-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P14/RUN07-P14-E3-red.json` |
| RUN07-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P14/RUN07-P14-E4-logs.txt` |
| RUN07-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.4/RUN07/P15/RUN07-P15-E1-captura.jpg` |
| RUN07-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.4/RUN07/P15/RUN07-P15-E2-captura.jpg` |
| RUN07-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P15/RUN07-P15-E3-red.json` |
| RUN07-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P15/RUN07-P15-E4-logs.txt` |
| RUN07-P19-E1 | Correo verificado | `evidencias/v2.4/RUN07/P19/RUN07-P19-E1-captura.jpg` |
| RUN07-P19-E2 | Usuario y cliente creados | `evidencias/v2.4/RUN07/P19/RUN07-P19-E2-datos.json` |
| RUN07-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.4/RUN07/P19/RUN07-P19-E3-captura.jpg` |
| RUN07-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P19/RUN07-P19-E4-red.json` |
| RUN07-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P19/RUN07-P19-E5-logs.txt` |
| RUN07-P20-E1 | RUT inválido rechazado | `evidencias/v2.4/RUN07/P20/RUN07-P20-E1-captura.jpg` |
| RUN07-P20-E2 | Código inválido rechazado | `evidencias/v2.4/RUN07/P20/RUN07-P20-E2-captura.jpg` |
| RUN07-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.4/RUN07/P20/RUN07-P20-E3-captura.jpg` |
| RUN07-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P20/RUN07-P20-E4-red.json` |
| RUN07-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P20/RUN07-P20-E5-logs.txt` |
| RUN07-P21-E1 | Datos guardados | `evidencias/v2.4/RUN07/P21/RUN07-P21-E1-captura.jpg` |
| RUN07-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.4/RUN07/P21/RUN07-P21-E2-captura.jpg` |
| RUN07-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.4/RUN07/P21/RUN07-P21-E3-datos.json` |
| RUN07-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P21/RUN07-P21-E4-red.json` |
| RUN07-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P21/RUN07-P21-E5-logs.txt` |
| RUN07-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.4/RUN07/P22/RUN07-P22-E1-captura.jpg` |
| RUN07-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.4/RUN07/P22/RUN07-P22-E2-captura.jpg` |
| RUN07-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN07/P22/RUN07-P22-E3-red.json` |
| RUN07-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN07/P22/RUN07-P22-E4-logs.txt` |

## RUN08 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.4; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN08-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.4/RUN08/P01/RUN08-P01-E1-captura.jpg` |
| RUN08-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.4/RUN08/P01/RUN08-P01-E2-captura.jpg` |
| RUN08-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P01/RUN08-P01-E3-red.json` |
| RUN08-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P01/RUN08-P01-E4-logs.txt` |
| RUN08-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.4/RUN08/P02/RUN08-P02-E1-captura.jpg` |
| RUN08-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P02/RUN08-P02-E2-red.json` |
| RUN08-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P02/RUN08-P02-E3-logs.txt` |
| RUN08-P03-E1 | Inventario antes del cambio | `evidencias/v2.4/RUN08/P03/RUN08-P03-E1-captura.jpg` |
| RUN08-P03-E2 | Inventario después de recargar | `evidencias/v2.4/RUN08/P03/RUN08-P03-E2-captura.jpg` |
| RUN08-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.4/RUN08/P03/RUN08-P03-E3-datos.json` |
| RUN08-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P03/RUN08-P03-E4-red.json` |
| RUN08-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P03/RUN08-P03-E5-logs.txt` |
| RUN08-P04-E1 | Producto agregado | `evidencias/v2.4/RUN08/P04/RUN08-P04-E1-captura.jpg` |
| RUN08-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.4/RUN08/P04/RUN08-P04-E2-datos.json` |
| RUN08-P04-E3 | Producto eliminado | `evidencias/v2.4/RUN08/P04/RUN08-P04-E3-captura.jpg` |
| RUN08-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.4/RUN08/P04/RUN08-P04-E4-datos.json` |
| RUN08-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P04/RUN08-P04-E5-red.json` |
| RUN08-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P04/RUN08-P04-E6-logs.txt` |
| RUN08-P05-E1 | Inventario visto por el dueño | `evidencias/v2.4/RUN08/P05/RUN08-P05-E1-captura.jpg` |
| RUN08-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P05/RUN08-P05-E2-red.json` |
| RUN08-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P05/RUN08-P05-E3-logs.txt` |
| RUN08-P06-E1 | Aviso de stock inválido | `evidencias/v2.4/RUN08/P06/RUN08-P06-E1-captura.jpg` |
| RUN08-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P06/RUN08-P06-E2-red.json` |
| RUN08-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P06/RUN08-P06-E3-logs.txt` |
| RUN08-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.4/RUN08/P07/RUN08-P07-E1-captura.jpg` |
| RUN08-P07-E2 | Inventario recuperado | `evidencias/v2.4/RUN08/P07/RUN08-P07-E2-captura.jpg` |
| RUN08-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P07/RUN08-P07-E3-red.json` |
| RUN08-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P07/RUN08-P07-E4-logs.txt` |
| RUN08-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.4/RUN08/P08/RUN08-P08-E1-datos.json` |
| RUN08-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.4/RUN08/P08/RUN08-P08-E2-captura.jpg` |
| RUN08-P08-E3 | Carta sin el producto 6 | `evidencias/v2.4/RUN08/P08/RUN08-P08-E3-captura.jpg` |
| RUN08-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.4/RUN08/P08/RUN08-P08-E4-datos.json` |
| RUN08-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P08/RUN08-P08-E5-red.json` |
| RUN08-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P08/RUN08-P08-E6-logs.txt` |
| RUN08-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.4/RUN08/P09/RUN08-P09-E1-captura.jpg` |
| RUN08-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.4/RUN08/P09/RUN08-P09-E2-captura.jpg` |
| RUN08-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.4/RUN08/P09/RUN08-P09-E3-datos.json` |
| RUN08-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.4/RUN08/P09/RUN08-P09-E4-datos.json` |
| RUN08-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P09/RUN08-P09-E5-red.json` |
| RUN08-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P09/RUN08-P09-E6-logs.txt` |
| RUN08-P10-E1 | Rechazo por falta de stock | `evidencias/v2.4/RUN08/P10/RUN08-P10-E1-captura.jpg` |
| RUN08-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.4/RUN08/P10/RUN08-P10-E2-datos.json` |
| RUN08-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P10/RUN08-P10-E3-red.json` |
| RUN08-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P10/RUN08-P10-E4-logs.txt` |
| RUN08-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.4/RUN08/P33/RUN08-P33-E1-datos.json` |
| RUN08-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.4/RUN08/P33/RUN08-P33-E2-captura.jpg` |
| RUN08-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P33/RUN08-P33-E3-red.json` |
| RUN08-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P33/RUN08-P33-E4-logs.txt` |
| RUN08-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.4/RUN08/P11/RUN08-P11-E1-captura.jpg` |
| RUN08-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.4/RUN08/P11/RUN08-P11-E2-datos.json` |
| RUN08-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.4/RUN08/P11/RUN08-P11-E3-captura.jpg` |
| RUN08-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.4/RUN08/P11/RUN08-P11-E4-datos.json` |
| RUN08-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P11/RUN08-P11-E5-red.json` |
| RUN08-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P11/RUN08-P11-E6-logs.txt` |
| RUN08-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.4/RUN08/P12/RUN08-P12-E1-datos.json` |
| RUN08-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.4/RUN08/P12/RUN08-P12-E2-datos.json` |
| RUN08-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P12/RUN08-P12-E3-logs.txt` |
| RUN08-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.4/RUN08/P13/RUN08-P13-E1-datos.json` |
| RUN08-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.4/RUN08/P13/RUN08-P13-E2-captura.jpg` |
| RUN08-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P13/RUN08-P13-E3-red.json` |
| RUN08-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P13/RUN08-P13-E4-logs.txt` |
| RUN08-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.4/RUN08/P14/RUN08-P14-E1-datos.json` |
| RUN08-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.4/RUN08/P14/RUN08-P14-E2-captura.jpg` |
| RUN08-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P14/RUN08-P14-E3-red.json` |
| RUN08-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P14/RUN08-P14-E4-logs.txt` |
| RUN08-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.4/RUN08/P15/RUN08-P15-E1-captura.jpg` |
| RUN08-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.4/RUN08/P15/RUN08-P15-E2-captura.jpg` |
| RUN08-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P15/RUN08-P15-E3-red.json` |
| RUN08-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P15/RUN08-P15-E4-logs.txt` |
| RUN08-P19-E1 | Correo verificado | `evidencias/v2.4/RUN08/P19/RUN08-P19-E1-captura.jpg` |
| RUN08-P19-E2 | Usuario y cliente creados | `evidencias/v2.4/RUN08/P19/RUN08-P19-E2-datos.json` |
| RUN08-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.4/RUN08/P19/RUN08-P19-E3-captura.jpg` |
| RUN08-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P19/RUN08-P19-E4-red.json` |
| RUN08-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P19/RUN08-P19-E5-logs.txt` |
| RUN08-P20-E1 | RUT inválido rechazado | `evidencias/v2.4/RUN08/P20/RUN08-P20-E1-captura.jpg` |
| RUN08-P20-E2 | Código inválido rechazado | `evidencias/v2.4/RUN08/P20/RUN08-P20-E2-captura.jpg` |
| RUN08-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.4/RUN08/P20/RUN08-P20-E3-captura.jpg` |
| RUN08-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P20/RUN08-P20-E4-red.json` |
| RUN08-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P20/RUN08-P20-E5-logs.txt` |
| RUN08-P21-E1 | Datos guardados | `evidencias/v2.4/RUN08/P21/RUN08-P21-E1-captura.jpg` |
| RUN08-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.4/RUN08/P21/RUN08-P21-E2-captura.jpg` |
| RUN08-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.4/RUN08/P21/RUN08-P21-E3-datos.json` |
| RUN08-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P21/RUN08-P21-E4-red.json` |
| RUN08-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P21/RUN08-P21-E5-logs.txt` |
| RUN08-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.4/RUN08/P22/RUN08-P22-E1-captura.jpg` |
| RUN08-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.4/RUN08/P22/RUN08-P22-E2-captura.jpg` |
| RUN08-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/RUN08/P22/RUN08-P22-E3-red.json` |
| RUN08-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/RUN08/P22/RUN08-P22-E4-logs.txt` |

## RUN09 (escritorio 1366 x 768; versión v2.5; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN09-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.5/RUN09/P01/RUN09-P01-E1-captura.jpg` |
| RUN09-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.5/RUN09/P01/RUN09-P01-E2-captura.jpg` |
| RUN09-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P01/RUN09-P01-E3-red.json` |
| RUN09-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P01/RUN09-P01-E4-logs.txt` |
| RUN09-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.5/RUN09/P02/RUN09-P02-E1-captura.jpg` |
| RUN09-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P02/RUN09-P02-E2-red.json` |
| RUN09-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P02/RUN09-P02-E3-logs.txt` |
| RUN09-P03-E1 | Inventario antes del cambio | `evidencias/v2.5/RUN09/P03/RUN09-P03-E1-captura.jpg` |
| RUN09-P03-E2 | Inventario después de recargar | `evidencias/v2.5/RUN09/P03/RUN09-P03-E2-captura.jpg` |
| RUN09-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.5/RUN09/P03/RUN09-P03-E3-datos.json` |
| RUN09-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P03/RUN09-P03-E4-red.json` |
| RUN09-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P03/RUN09-P03-E5-logs.txt` |
| RUN09-P04-E1 | Producto agregado | `evidencias/v2.5/RUN09/P04/RUN09-P04-E1-captura.jpg` |
| RUN09-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.5/RUN09/P04/RUN09-P04-E2-datos.json` |
| RUN09-P04-E3 | Producto eliminado | `evidencias/v2.5/RUN09/P04/RUN09-P04-E3-captura.jpg` |
| RUN09-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.5/RUN09/P04/RUN09-P04-E4-datos.json` |
| RUN09-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P04/RUN09-P04-E5-red.json` |
| RUN09-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P04/RUN09-P04-E6-logs.txt` |
| RUN09-P05-E1 | Inventario visto por el dueño | `evidencias/v2.5/RUN09/P05/RUN09-P05-E1-captura.jpg` |
| RUN09-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P05/RUN09-P05-E2-red.json` |
| RUN09-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P05/RUN09-P05-E3-logs.txt` |
| RUN09-P06-E1 | Aviso de stock inválido | `evidencias/v2.5/RUN09/P06/RUN09-P06-E1-captura.jpg` |
| RUN09-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P06/RUN09-P06-E2-red.json` |
| RUN09-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P06/RUN09-P06-E3-logs.txt` |
| RUN09-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.5/RUN09/P07/RUN09-P07-E1-captura.jpg` |
| RUN09-P07-E2 | Inventario recuperado | `evidencias/v2.5/RUN09/P07/RUN09-P07-E2-captura.jpg` |
| RUN09-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P07/RUN09-P07-E3-red.json` |
| RUN09-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P07/RUN09-P07-E4-logs.txt` |
| RUN09-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.5/RUN09/P08/RUN09-P08-E1-datos.json` |
| RUN09-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.5/RUN09/P08/RUN09-P08-E2-captura.jpg` |
| RUN09-P08-E3 | Carta sin el producto 6 | `evidencias/v2.5/RUN09/P08/RUN09-P08-E3-captura.jpg` |
| RUN09-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.5/RUN09/P08/RUN09-P08-E4-datos.json` |
| RUN09-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P08/RUN09-P08-E5-red.json` |
| RUN09-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P08/RUN09-P08-E6-logs.txt` |
| RUN09-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.5/RUN09/P09/RUN09-P09-E1-captura.jpg` |
| RUN09-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.5/RUN09/P09/RUN09-P09-E2-captura.jpg` |
| RUN09-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.5/RUN09/P09/RUN09-P09-E3-datos.json` |
| RUN09-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.5/RUN09/P09/RUN09-P09-E4-datos.json` |
| RUN09-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P09/RUN09-P09-E5-red.json` |
| RUN09-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P09/RUN09-P09-E6-logs.txt` |
| RUN09-P10-E1 | Rechazo por falta de stock | `evidencias/v2.5/RUN09/P10/RUN09-P10-E1-captura.jpg` |
| RUN09-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.5/RUN09/P10/RUN09-P10-E2-datos.json` |
| RUN09-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P10/RUN09-P10-E3-red.json` |
| RUN09-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P10/RUN09-P10-E4-logs.txt` |
| RUN09-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.5/RUN09/P33/RUN09-P33-E1-datos.json` |
| RUN09-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.5/RUN09/P33/RUN09-P33-E2-captura.jpg` |
| RUN09-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P33/RUN09-P33-E3-red.json` |
| RUN09-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P33/RUN09-P33-E4-logs.txt` |
| RUN09-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.5/RUN09/P11/RUN09-P11-E1-captura.jpg` |
| RUN09-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.5/RUN09/P11/RUN09-P11-E2-datos.json` |
| RUN09-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.5/RUN09/P11/RUN09-P11-E3-captura.jpg` |
| RUN09-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.5/RUN09/P11/RUN09-P11-E4-datos.json` |
| RUN09-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P11/RUN09-P11-E5-red.json` |
| RUN09-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P11/RUN09-P11-E6-logs.txt` |
| RUN09-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.5/RUN09/P12/RUN09-P12-E1-datos.json` |
| RUN09-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.5/RUN09/P12/RUN09-P12-E2-datos.json` |
| RUN09-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P12/RUN09-P12-E3-logs.txt` |
| RUN09-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.5/RUN09/P13/RUN09-P13-E1-datos.json` |
| RUN09-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.5/RUN09/P13/RUN09-P13-E2-captura.jpg` |
| RUN09-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P13/RUN09-P13-E3-red.json` |
| RUN09-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P13/RUN09-P13-E4-logs.txt` |
| RUN09-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.5/RUN09/P14/RUN09-P14-E1-datos.json` |
| RUN09-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.5/RUN09/P14/RUN09-P14-E2-captura.jpg` |
| RUN09-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P14/RUN09-P14-E3-red.json` |
| RUN09-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P14/RUN09-P14-E4-logs.txt` |
| RUN09-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.5/RUN09/P15/RUN09-P15-E1-captura.jpg` |
| RUN09-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.5/RUN09/P15/RUN09-P15-E2-captura.jpg` |
| RUN09-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P15/RUN09-P15-E3-red.json` |
| RUN09-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P15/RUN09-P15-E4-logs.txt` |
| RUN09-P16-E1 | Respuesta de la consulta demasiado profunda | `evidencias/v2.5/RUN09/P16/RUN09-P16-E1-datos.json` |
| RUN09-P16-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P16/RUN09-P16-E2-red.json` |
| RUN09-P16-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P16/RUN09-P16-E3-logs.txt` |
| RUN09-P17-E1 | Pedido anulado | `evidencias/v2.5/RUN09/P17/RUN09-P17-E1-captura.jpg` |
| RUN09-P17-E2 | Pedido y stock después de anular | `evidencias/v2.5/RUN09/P17/RUN09-P17-E2-datos.json` |
| RUN09-P17-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P17/RUN09-P17-E3-red.json` |
| RUN09-P17-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P17/RUN09-P17-E4-logs.txt` |
| RUN09-P18-E1 | Rechazo del motivo corto | `evidencias/v2.5/RUN09/P18/RUN09-P18-E1-captura.jpg` |
| RUN09-P18-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P18/RUN09-P18-E2-red.json` |
| RUN09-P18-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P18/RUN09-P18-E3-logs.txt` |
| RUN09-P19-E1 | Correo verificado | `evidencias/v2.5/RUN09/P19/RUN09-P19-E1-captura.jpg` |
| RUN09-P19-E2 | Usuario y cliente creados | `evidencias/v2.5/RUN09/P19/RUN09-P19-E2-datos.json` |
| RUN09-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.5/RUN09/P19/RUN09-P19-E3-captura.jpg` |
| RUN09-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P19/RUN09-P19-E4-red.json` |
| RUN09-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P19/RUN09-P19-E5-logs.txt` |
| RUN09-P20-E1 | RUT inválido rechazado | `evidencias/v2.5/RUN09/P20/RUN09-P20-E1-captura.jpg` |
| RUN09-P20-E2 | Código inválido rechazado | `evidencias/v2.5/RUN09/P20/RUN09-P20-E2-captura.jpg` |
| RUN09-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.5/RUN09/P20/RUN09-P20-E3-captura.jpg` |
| RUN09-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P20/RUN09-P20-E4-red.json` |
| RUN09-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P20/RUN09-P20-E5-logs.txt` |
| RUN09-P21-E1 | Datos guardados | `evidencias/v2.5/RUN09/P21/RUN09-P21-E1-captura.jpg` |
| RUN09-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.5/RUN09/P21/RUN09-P21-E2-captura.jpg` |
| RUN09-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.5/RUN09/P21/RUN09-P21-E3-datos.json` |
| RUN09-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P21/RUN09-P21-E4-red.json` |
| RUN09-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P21/RUN09-P21-E5-logs.txt` |
| RUN09-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.5/RUN09/P22/RUN09-P22-E1-captura.jpg` |
| RUN09-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.5/RUN09/P22/RUN09-P22-E2-captura.jpg` |
| RUN09-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P22/RUN09-P22-E3-red.json` |
| RUN09-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P22/RUN09-P22-E4-logs.txt` |
| RUN09-P23-E1 | Confirmación del contacto | `evidencias/v2.5/RUN09/P23/RUN09-P23-E1-captura.jpg` |
| RUN09-P23-E2 | Mensaje en fn_clients.contact_messages | `evidencias/v2.5/RUN09/P23/RUN09-P23-E2-datos.json` |
| RUN09-P23-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P23/RUN09-P23-E3-red.json` |
| RUN09-P23-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P23/RUN09-P23-E4-logs.txt` |
| RUN09-P24-E1 | Cliente editado y dado de baja | `evidencias/v2.5/RUN09/P24/RUN09-P24-E1-captura.jpg` |
| RUN09-P24-E2 | Pedro en clients y users | `evidencias/v2.5/RUN09/P24/RUN09-P24-E2-datos.json` |
| RUN09-P24-E3 | Inicio de sesión de la cuenta dada de baja | `evidencias/v2.5/RUN09/P24/RUN09-P24-E3-captura.jpg` |
| RUN09-P24-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P24/RUN09-P24-E4-red.json` |
| RUN09-P24-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P24/RUN09-P24-E5-logs.txt` |
| RUN09-P25-E1 | Usuario creado y con perfil cambiado | `evidencias/v2.5/RUN09/P25/RUN09-P25-E1-captura.jpg` |
| RUN09-P25-E2 | Usuario en fn_auth.users | `evidencias/v2.5/RUN09/P25/RUN09-P25-E2-datos.json` |
| RUN09-P25-E3 | La cuenta nueva entra con el perfil despacho | `evidencias/v2.5/RUN09/P25/RUN09-P25-E3-captura.jpg` |
| RUN09-P25-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P25/RUN09-P25-E4-red.json` |
| RUN09-P25-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P25/RUN09-P25-E5-logs.txt` |
| RUN09-P26-E1 | Administración vista por un cliente | `evidencias/v2.5/RUN09/P26/RUN09-P26-E1-captura.jpg` |
| RUN09-P26-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P26/RUN09-P26-E2-red.json` |
| RUN09-P26-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P26/RUN09-P26-E3-logs.txt` |
| RUN09-P27-E1 | Pedido recibido en vivo en el panel de despacho | `evidencias/v2.5/RUN09/P27/RUN09-P27-E1-captura.jpg` |
| RUN09-P27-E2 | Pedido en MongoDB después de avanzar | `evidencias/v2.5/RUN09/P27/RUN09-P27-E2-datos.json` |
| RUN09-P27-E3 | Pedido en preparación | `evidencias/v2.5/RUN09/P27/RUN09-P27-E3-captura.jpg` |
| RUN09-P27-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P27/RUN09-P27-E4-red.json` |
| RUN09-P27-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P27/RUN09-P27-E5-logs.txt` |
| RUN09-P28-E1 | Panel reconectado y recibiendo eventos | `evidencias/v2.5/RUN09/P28/RUN09-P28-E1-captura.jpg` |
| RUN09-P28-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P28/RUN09-P28-E2-red.json` |
| RUN09-P28-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P28/RUN09-P28-E3-logs.txt` |
| RUN09-P29-E1 | Boleta emitida | `evidencias/v2.5/RUN09/P29/RUN09-P29-E1-captura.jpg` |
| RUN09-P29-E2 | Boletas del pedido en fn_orders.receipts | `evidencias/v2.5/RUN09/P29/RUN09-P29-E2-datos.json` |
| RUN09-P29-E3 | Ana ve la boleta en Mis pedidos | `evidencias/v2.5/RUN09/P29/RUN09-P29-E3-captura.jpg` |
| RUN09-P29-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P29/RUN09-P29-E4-red.json` |
| RUN09-P29-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P29/RUN09-P29-E5-logs.txt` |
| RUN09-P30-E1 | Pedidos vendidos del mes en fn_orders.orders | `evidencias/v2.5/RUN09/P30/RUN09-P30-E1-datos.json` |
| RUN09-P30-E2 | Reporte del dueño | `evidencias/v2.5/RUN09/P30/RUN09-P30-E2-captura.jpg` |
| RUN09-P30-E3 | Reporte visto por el cajero | `evidencias/v2.5/RUN09/P30/RUN09-P30-E3-captura.jpg` |
| RUN09-P30-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P30/RUN09-P30-E4-red.json` |
| RUN09-P30-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P30/RUN09-P30-E5-logs.txt` |
| RUN09-P32-E1 | Límite de intentos de inicio de sesión | `evidencias/v2.5/RUN09/P32/RUN09-P32-E1-captura.jpg` |
| RUN09-P32-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN09/P32/RUN09-P32-E2-red.json` |
| RUN09-P32-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN09/P32/RUN09-P32-E3-logs.txt` |

## RUN10 (escritorio 1366 x 768; versión v2.5; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN10-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.5/RUN10/P01/RUN10-P01-E1-captura.jpg` |
| RUN10-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.5/RUN10/P01/RUN10-P01-E2-captura.jpg` |
| RUN10-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P01/RUN10-P01-E3-red.json` |
| RUN10-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P01/RUN10-P01-E4-logs.txt` |
| RUN10-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.5/RUN10/P02/RUN10-P02-E1-captura.jpg` |
| RUN10-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P02/RUN10-P02-E2-red.json` |
| RUN10-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P02/RUN10-P02-E3-logs.txt` |
| RUN10-P03-E1 | Inventario antes del cambio | `evidencias/v2.5/RUN10/P03/RUN10-P03-E1-captura.jpg` |
| RUN10-P03-E2 | Inventario después de recargar | `evidencias/v2.5/RUN10/P03/RUN10-P03-E2-captura.jpg` |
| RUN10-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.5/RUN10/P03/RUN10-P03-E3-datos.json` |
| RUN10-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P03/RUN10-P03-E4-red.json` |
| RUN10-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P03/RUN10-P03-E5-logs.txt` |
| RUN10-P04-E1 | Producto agregado | `evidencias/v2.5/RUN10/P04/RUN10-P04-E1-captura.jpg` |
| RUN10-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.5/RUN10/P04/RUN10-P04-E2-datos.json` |
| RUN10-P04-E3 | Producto eliminado | `evidencias/v2.5/RUN10/P04/RUN10-P04-E3-captura.jpg` |
| RUN10-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.5/RUN10/P04/RUN10-P04-E4-datos.json` |
| RUN10-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P04/RUN10-P04-E5-red.json` |
| RUN10-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P04/RUN10-P04-E6-logs.txt` |
| RUN10-P05-E1 | Inventario visto por el dueño | `evidencias/v2.5/RUN10/P05/RUN10-P05-E1-captura.jpg` |
| RUN10-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P05/RUN10-P05-E2-red.json` |
| RUN10-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P05/RUN10-P05-E3-logs.txt` |
| RUN10-P06-E1 | Aviso de stock inválido | `evidencias/v2.5/RUN10/P06/RUN10-P06-E1-captura.jpg` |
| RUN10-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P06/RUN10-P06-E2-red.json` |
| RUN10-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P06/RUN10-P06-E3-logs.txt` |
| RUN10-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.5/RUN10/P07/RUN10-P07-E1-captura.jpg` |
| RUN10-P07-E2 | Inventario recuperado | `evidencias/v2.5/RUN10/P07/RUN10-P07-E2-captura.jpg` |
| RUN10-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P07/RUN10-P07-E3-red.json` |
| RUN10-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P07/RUN10-P07-E4-logs.txt` |
| RUN10-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.5/RUN10/P08/RUN10-P08-E1-datos.json` |
| RUN10-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.5/RUN10/P08/RUN10-P08-E2-captura.jpg` |
| RUN10-P08-E3 | Carta sin el producto 6 | `evidencias/v2.5/RUN10/P08/RUN10-P08-E3-captura.jpg` |
| RUN10-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.5/RUN10/P08/RUN10-P08-E4-datos.json` |
| RUN10-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P08/RUN10-P08-E5-red.json` |
| RUN10-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P08/RUN10-P08-E6-logs.txt` |
| RUN10-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.5/RUN10/P09/RUN10-P09-E1-captura.jpg` |
| RUN10-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.5/RUN10/P09/RUN10-P09-E2-captura.jpg` |
| RUN10-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.5/RUN10/P09/RUN10-P09-E3-datos.json` |
| RUN10-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.5/RUN10/P09/RUN10-P09-E4-datos.json` |
| RUN10-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P09/RUN10-P09-E5-red.json` |
| RUN10-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P09/RUN10-P09-E6-logs.txt` |
| RUN10-P10-E1 | Rechazo por falta de stock | `evidencias/v2.5/RUN10/P10/RUN10-P10-E1-captura.jpg` |
| RUN10-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.5/RUN10/P10/RUN10-P10-E2-datos.json` |
| RUN10-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P10/RUN10-P10-E3-red.json` |
| RUN10-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P10/RUN10-P10-E4-logs.txt` |
| RUN10-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.5/RUN10/P33/RUN10-P33-E1-datos.json` |
| RUN10-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.5/RUN10/P33/RUN10-P33-E2-captura.jpg` |
| RUN10-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P33/RUN10-P33-E3-red.json` |
| RUN10-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P33/RUN10-P33-E4-logs.txt` |
| RUN10-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.5/RUN10/P11/RUN10-P11-E1-captura.jpg` |
| RUN10-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.5/RUN10/P11/RUN10-P11-E2-datos.json` |
| RUN10-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.5/RUN10/P11/RUN10-P11-E3-captura.jpg` |
| RUN10-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.5/RUN10/P11/RUN10-P11-E4-datos.json` |
| RUN10-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P11/RUN10-P11-E5-red.json` |
| RUN10-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P11/RUN10-P11-E6-logs.txt` |
| RUN10-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.5/RUN10/P12/RUN10-P12-E1-datos.json` |
| RUN10-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.5/RUN10/P12/RUN10-P12-E2-datos.json` |
| RUN10-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P12/RUN10-P12-E3-logs.txt` |
| RUN10-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.5/RUN10/P13/RUN10-P13-E1-datos.json` |
| RUN10-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.5/RUN10/P13/RUN10-P13-E2-captura.jpg` |
| RUN10-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P13/RUN10-P13-E3-red.json` |
| RUN10-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P13/RUN10-P13-E4-logs.txt` |
| RUN10-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.5/RUN10/P14/RUN10-P14-E1-datos.json` |
| RUN10-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.5/RUN10/P14/RUN10-P14-E2-captura.jpg` |
| RUN10-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P14/RUN10-P14-E3-red.json` |
| RUN10-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P14/RUN10-P14-E4-logs.txt` |
| RUN10-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.5/RUN10/P15/RUN10-P15-E1-captura.jpg` |
| RUN10-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.5/RUN10/P15/RUN10-P15-E2-captura.jpg` |
| RUN10-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P15/RUN10-P15-E3-red.json` |
| RUN10-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P15/RUN10-P15-E4-logs.txt` |
| RUN10-P19-E1 | Correo verificado | `evidencias/v2.5/RUN10/P19/RUN10-P19-E1-captura.jpg` |
| RUN10-P19-E2 | Usuario y cliente creados | `evidencias/v2.5/RUN10/P19/RUN10-P19-E2-datos.json` |
| RUN10-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.5/RUN10/P19/RUN10-P19-E3-captura.jpg` |
| RUN10-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P19/RUN10-P19-E4-red.json` |
| RUN10-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P19/RUN10-P19-E5-logs.txt` |
| RUN10-P20-E1 | RUT inválido rechazado | `evidencias/v2.5/RUN10/P20/RUN10-P20-E1-captura.jpg` |
| RUN10-P20-E2 | Código inválido rechazado | `evidencias/v2.5/RUN10/P20/RUN10-P20-E2-captura.jpg` |
| RUN10-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.5/RUN10/P20/RUN10-P20-E3-captura.jpg` |
| RUN10-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P20/RUN10-P20-E4-red.json` |
| RUN10-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P20/RUN10-P20-E5-logs.txt` |
| RUN10-P21-E1 | Datos guardados | `evidencias/v2.5/RUN10/P21/RUN10-P21-E1-captura.jpg` |
| RUN10-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.5/RUN10/P21/RUN10-P21-E2-captura.jpg` |
| RUN10-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.5/RUN10/P21/RUN10-P21-E3-datos.json` |
| RUN10-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P21/RUN10-P21-E4-red.json` |
| RUN10-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P21/RUN10-P21-E5-logs.txt` |
| RUN10-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.5/RUN10/P22/RUN10-P22-E1-captura.jpg` |
| RUN10-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.5/RUN10/P22/RUN10-P22-E2-captura.jpg` |
| RUN10-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN10/P22/RUN10-P22-E3-red.json` |
| RUN10-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN10/P22/RUN10-P22-E4-logs.txt` |

## RUN11 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.5; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN11-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.5/RUN11/P01/RUN11-P01-E1-captura.jpg` |
| RUN11-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.5/RUN11/P01/RUN11-P01-E2-captura.jpg` |
| RUN11-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P01/RUN11-P01-E3-red.json` |
| RUN11-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P01/RUN11-P01-E4-logs.txt` |
| RUN11-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.5/RUN11/P02/RUN11-P02-E1-captura.jpg` |
| RUN11-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P02/RUN11-P02-E2-red.json` |
| RUN11-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P02/RUN11-P02-E3-logs.txt` |
| RUN11-P03-E1 | Inventario antes del cambio | `evidencias/v2.5/RUN11/P03/RUN11-P03-E1-captura.jpg` |
| RUN11-P03-E2 | Inventario después de recargar | `evidencias/v2.5/RUN11/P03/RUN11-P03-E2-captura.jpg` |
| RUN11-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.5/RUN11/P03/RUN11-P03-E3-datos.json` |
| RUN11-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P03/RUN11-P03-E4-red.json` |
| RUN11-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P03/RUN11-P03-E5-logs.txt` |
| RUN11-P04-E1 | Producto agregado | `evidencias/v2.5/RUN11/P04/RUN11-P04-E1-captura.jpg` |
| RUN11-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.5/RUN11/P04/RUN11-P04-E2-datos.json` |
| RUN11-P04-E3 | Producto eliminado | `evidencias/v2.5/RUN11/P04/RUN11-P04-E3-captura.jpg` |
| RUN11-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.5/RUN11/P04/RUN11-P04-E4-datos.json` |
| RUN11-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P04/RUN11-P04-E5-red.json` |
| RUN11-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P04/RUN11-P04-E6-logs.txt` |
| RUN11-P05-E1 | Inventario visto por el dueño | `evidencias/v2.5/RUN11/P05/RUN11-P05-E1-captura.jpg` |
| RUN11-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P05/RUN11-P05-E2-red.json` |
| RUN11-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P05/RUN11-P05-E3-logs.txt` |
| RUN11-P06-E1 | Aviso de stock inválido | `evidencias/v2.5/RUN11/P06/RUN11-P06-E1-captura.jpg` |
| RUN11-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P06/RUN11-P06-E2-red.json` |
| RUN11-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P06/RUN11-P06-E3-logs.txt` |
| RUN11-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.5/RUN11/P07/RUN11-P07-E1-captura.jpg` |
| RUN11-P07-E2 | Inventario recuperado | `evidencias/v2.5/RUN11/P07/RUN11-P07-E2-captura.jpg` |
| RUN11-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P07/RUN11-P07-E3-red.json` |
| RUN11-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P07/RUN11-P07-E4-logs.txt` |
| RUN11-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.5/RUN11/P08/RUN11-P08-E1-datos.json` |
| RUN11-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.5/RUN11/P08/RUN11-P08-E2-captura.jpg` |
| RUN11-P08-E3 | Carta sin el producto 6 | `evidencias/v2.5/RUN11/P08/RUN11-P08-E3-captura.jpg` |
| RUN11-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.5/RUN11/P08/RUN11-P08-E4-datos.json` |
| RUN11-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P08/RUN11-P08-E5-red.json` |
| RUN11-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P08/RUN11-P08-E6-logs.txt` |
| RUN11-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.5/RUN11/P09/RUN11-P09-E1-captura.jpg` |
| RUN11-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.5/RUN11/P09/RUN11-P09-E2-captura.jpg` |
| RUN11-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.5/RUN11/P09/RUN11-P09-E3-datos.json` |
| RUN11-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.5/RUN11/P09/RUN11-P09-E4-datos.json` |
| RUN11-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P09/RUN11-P09-E5-red.json` |
| RUN11-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P09/RUN11-P09-E6-logs.txt` |
| RUN11-P10-E1 | Rechazo por falta de stock | `evidencias/v2.5/RUN11/P10/RUN11-P10-E1-captura.jpg` |
| RUN11-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.5/RUN11/P10/RUN11-P10-E2-datos.json` |
| RUN11-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P10/RUN11-P10-E3-red.json` |
| RUN11-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P10/RUN11-P10-E4-logs.txt` |
| RUN11-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.5/RUN11/P33/RUN11-P33-E1-datos.json` |
| RUN11-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.5/RUN11/P33/RUN11-P33-E2-captura.jpg` |
| RUN11-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P33/RUN11-P33-E3-red.json` |
| RUN11-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P33/RUN11-P33-E4-logs.txt` |
| RUN11-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.5/RUN11/P11/RUN11-P11-E1-captura.jpg` |
| RUN11-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.5/RUN11/P11/RUN11-P11-E2-datos.json` |
| RUN11-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.5/RUN11/P11/RUN11-P11-E3-captura.jpg` |
| RUN11-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.5/RUN11/P11/RUN11-P11-E4-datos.json` |
| RUN11-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P11/RUN11-P11-E5-red.json` |
| RUN11-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P11/RUN11-P11-E6-logs.txt` |
| RUN11-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.5/RUN11/P12/RUN11-P12-E1-datos.json` |
| RUN11-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.5/RUN11/P12/RUN11-P12-E2-datos.json` |
| RUN11-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P12/RUN11-P12-E3-logs.txt` |
| RUN11-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.5/RUN11/P13/RUN11-P13-E1-datos.json` |
| RUN11-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.5/RUN11/P13/RUN11-P13-E2-captura.jpg` |
| RUN11-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P13/RUN11-P13-E3-red.json` |
| RUN11-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P13/RUN11-P13-E4-logs.txt` |
| RUN11-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.5/RUN11/P14/RUN11-P14-E1-datos.json` |
| RUN11-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.5/RUN11/P14/RUN11-P14-E2-captura.jpg` |
| RUN11-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P14/RUN11-P14-E3-red.json` |
| RUN11-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P14/RUN11-P14-E4-logs.txt` |
| RUN11-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.5/RUN11/P15/RUN11-P15-E1-captura.jpg` |
| RUN11-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.5/RUN11/P15/RUN11-P15-E2-captura.jpg` |
| RUN11-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P15/RUN11-P15-E3-red.json` |
| RUN11-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P15/RUN11-P15-E4-logs.txt` |
| RUN11-P19-E1 | Correo verificado | `evidencias/v2.5/RUN11/P19/RUN11-P19-E1-captura.jpg` |
| RUN11-P19-E2 | Usuario y cliente creados | `evidencias/v2.5/RUN11/P19/RUN11-P19-E2-datos.json` |
| RUN11-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.5/RUN11/P19/RUN11-P19-E3-captura.jpg` |
| RUN11-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P19/RUN11-P19-E4-red.json` |
| RUN11-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P19/RUN11-P19-E5-logs.txt` |
| RUN11-P20-E1 | RUT inválido rechazado | `evidencias/v2.5/RUN11/P20/RUN11-P20-E1-captura.jpg` |
| RUN11-P20-E2 | Código inválido rechazado | `evidencias/v2.5/RUN11/P20/RUN11-P20-E2-captura.jpg` |
| RUN11-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.5/RUN11/P20/RUN11-P20-E3-captura.jpg` |
| RUN11-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P20/RUN11-P20-E4-red.json` |
| RUN11-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P20/RUN11-P20-E5-logs.txt` |
| RUN11-P21-E1 | Datos guardados | `evidencias/v2.5/RUN11/P21/RUN11-P21-E1-captura.jpg` |
| RUN11-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.5/RUN11/P21/RUN11-P21-E2-captura.jpg` |
| RUN11-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.5/RUN11/P21/RUN11-P21-E3-datos.json` |
| RUN11-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P21/RUN11-P21-E4-red.json` |
| RUN11-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P21/RUN11-P21-E5-logs.txt` |
| RUN11-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.5/RUN11/P22/RUN11-P22-E1-captura.jpg` |
| RUN11-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.5/RUN11/P22/RUN11-P22-E2-captura.jpg` |
| RUN11-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN11/P22/RUN11-P22-E3-red.json` |
| RUN11-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN11/P22/RUN11-P22-E4-logs.txt` |

## RUN12 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.5; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN12-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.5/RUN12/P01/RUN12-P01-E1-captura.jpg` |
| RUN12-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.5/RUN12/P01/RUN12-P01-E2-captura.jpg` |
| RUN12-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P01/RUN12-P01-E3-red.json` |
| RUN12-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P01/RUN12-P01-E4-logs.txt` |
| RUN12-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.5/RUN12/P02/RUN12-P02-E1-captura.jpg` |
| RUN12-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P02/RUN12-P02-E2-red.json` |
| RUN12-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P02/RUN12-P02-E3-logs.txt` |
| RUN12-P03-E1 | Inventario antes del cambio | `evidencias/v2.5/RUN12/P03/RUN12-P03-E1-captura.jpg` |
| RUN12-P03-E2 | Inventario después de recargar | `evidencias/v2.5/RUN12/P03/RUN12-P03-E2-captura.jpg` |
| RUN12-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.5/RUN12/P03/RUN12-P03-E3-datos.json` |
| RUN12-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P03/RUN12-P03-E4-red.json` |
| RUN12-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P03/RUN12-P03-E5-logs.txt` |
| RUN12-P04-E1 | Producto agregado | `evidencias/v2.5/RUN12/P04/RUN12-P04-E1-captura.jpg` |
| RUN12-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.5/RUN12/P04/RUN12-P04-E2-datos.json` |
| RUN12-P04-E3 | Producto eliminado | `evidencias/v2.5/RUN12/P04/RUN12-P04-E3-captura.jpg` |
| RUN12-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.5/RUN12/P04/RUN12-P04-E4-datos.json` |
| RUN12-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P04/RUN12-P04-E5-red.json` |
| RUN12-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P04/RUN12-P04-E6-logs.txt` |
| RUN12-P05-E1 | Inventario visto por el dueño | `evidencias/v2.5/RUN12/P05/RUN12-P05-E1-captura.jpg` |
| RUN12-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P05/RUN12-P05-E2-red.json` |
| RUN12-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P05/RUN12-P05-E3-logs.txt` |
| RUN12-P06-E1 | Aviso de stock inválido | `evidencias/v2.5/RUN12/P06/RUN12-P06-E1-captura.jpg` |
| RUN12-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P06/RUN12-P06-E2-red.json` |
| RUN12-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P06/RUN12-P06-E3-logs.txt` |
| RUN12-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.5/RUN12/P07/RUN12-P07-E1-captura.jpg` |
| RUN12-P07-E2 | Inventario recuperado | `evidencias/v2.5/RUN12/P07/RUN12-P07-E2-captura.jpg` |
| RUN12-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P07/RUN12-P07-E3-red.json` |
| RUN12-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P07/RUN12-P07-E4-logs.txt` |
| RUN12-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.5/RUN12/P08/RUN12-P08-E1-datos.json` |
| RUN12-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.5/RUN12/P08/RUN12-P08-E2-captura.jpg` |
| RUN12-P08-E3 | Carta sin el producto 6 | `evidencias/v2.5/RUN12/P08/RUN12-P08-E3-captura.jpg` |
| RUN12-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.5/RUN12/P08/RUN12-P08-E4-datos.json` |
| RUN12-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P08/RUN12-P08-E5-red.json` |
| RUN12-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P08/RUN12-P08-E6-logs.txt` |
| RUN12-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.5/RUN12/P09/RUN12-P09-E1-captura.jpg` |
| RUN12-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.5/RUN12/P09/RUN12-P09-E2-captura.jpg` |
| RUN12-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.5/RUN12/P09/RUN12-P09-E3-datos.json` |
| RUN12-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.5/RUN12/P09/RUN12-P09-E4-datos.json` |
| RUN12-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P09/RUN12-P09-E5-red.json` |
| RUN12-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P09/RUN12-P09-E6-logs.txt` |
| RUN12-P10-E1 | Rechazo por falta de stock | `evidencias/v2.5/RUN12/P10/RUN12-P10-E1-captura.jpg` |
| RUN12-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.5/RUN12/P10/RUN12-P10-E2-datos.json` |
| RUN12-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P10/RUN12-P10-E3-red.json` |
| RUN12-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P10/RUN12-P10-E4-logs.txt` |
| RUN12-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.5/RUN12/P33/RUN12-P33-E1-datos.json` |
| RUN12-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.5/RUN12/P33/RUN12-P33-E2-captura.jpg` |
| RUN12-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P33/RUN12-P33-E3-red.json` |
| RUN12-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P33/RUN12-P33-E4-logs.txt` |
| RUN12-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.5/RUN12/P11/RUN12-P11-E1-captura.jpg` |
| RUN12-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.5/RUN12/P11/RUN12-P11-E2-datos.json` |
| RUN12-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.5/RUN12/P11/RUN12-P11-E3-captura.jpg` |
| RUN12-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.5/RUN12/P11/RUN12-P11-E4-datos.json` |
| RUN12-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P11/RUN12-P11-E5-red.json` |
| RUN12-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P11/RUN12-P11-E6-logs.txt` |
| RUN12-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.5/RUN12/P12/RUN12-P12-E1-datos.json` |
| RUN12-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.5/RUN12/P12/RUN12-P12-E2-datos.json` |
| RUN12-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P12/RUN12-P12-E3-logs.txt` |
| RUN12-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.5/RUN12/P13/RUN12-P13-E1-datos.json` |
| RUN12-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.5/RUN12/P13/RUN12-P13-E2-captura.jpg` |
| RUN12-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P13/RUN12-P13-E3-red.json` |
| RUN12-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P13/RUN12-P13-E4-logs.txt` |
| RUN12-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.5/RUN12/P14/RUN12-P14-E1-datos.json` |
| RUN12-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.5/RUN12/P14/RUN12-P14-E2-captura.jpg` |
| RUN12-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P14/RUN12-P14-E3-red.json` |
| RUN12-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P14/RUN12-P14-E4-logs.txt` |
| RUN12-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.5/RUN12/P15/RUN12-P15-E1-captura.jpg` |
| RUN12-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.5/RUN12/P15/RUN12-P15-E2-captura.jpg` |
| RUN12-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P15/RUN12-P15-E3-red.json` |
| RUN12-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P15/RUN12-P15-E4-logs.txt` |
| RUN12-P19-E1 | Correo verificado | `evidencias/v2.5/RUN12/P19/RUN12-P19-E1-captura.jpg` |
| RUN12-P19-E2 | Usuario y cliente creados | `evidencias/v2.5/RUN12/P19/RUN12-P19-E2-datos.json` |
| RUN12-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.5/RUN12/P19/RUN12-P19-E3-captura.jpg` |
| RUN12-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P19/RUN12-P19-E4-red.json` |
| RUN12-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P19/RUN12-P19-E5-logs.txt` |
| RUN12-P20-E1 | RUT inválido rechazado | `evidencias/v2.5/RUN12/P20/RUN12-P20-E1-captura.jpg` |
| RUN12-P20-E2 | Código inválido rechazado | `evidencias/v2.5/RUN12/P20/RUN12-P20-E2-captura.jpg` |
| RUN12-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.5/RUN12/P20/RUN12-P20-E3-captura.jpg` |
| RUN12-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P20/RUN12-P20-E4-red.json` |
| RUN12-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P20/RUN12-P20-E5-logs.txt` |
| RUN12-P21-E1 | Datos guardados | `evidencias/v2.5/RUN12/P21/RUN12-P21-E1-captura.jpg` |
| RUN12-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.5/RUN12/P21/RUN12-P21-E2-captura.jpg` |
| RUN12-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.5/RUN12/P21/RUN12-P21-E3-datos.json` |
| RUN12-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P21/RUN12-P21-E4-red.json` |
| RUN12-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P21/RUN12-P21-E5-logs.txt` |
| RUN12-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.5/RUN12/P22/RUN12-P22-E1-captura.jpg` |
| RUN12-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.5/RUN12/P22/RUN12-P22-E2-captura.jpg` |
| RUN12-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN12/P22/RUN12-P22-E3-red.json` |
| RUN12-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN12/P22/RUN12-P22-E4-logs.txt` |

## RUN13 (escritorio 1366 x 768; versión v2.5; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN13-P27-E1 | Pedido recibido en vivo en el panel de despacho | `evidencias/v2.5/RUN13/P27/RUN13-P27-E1-captura.jpg` |
| RUN13-P27-E2 | Pedido en MongoDB después de avanzar | `evidencias/v2.5/RUN13/P27/RUN13-P27-E2-datos.json` |
| RUN13-P27-E3 | Pedido en preparación | `evidencias/v2.5/RUN13/P27/RUN13-P27-E3-captura.jpg` |
| RUN13-P27-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN13/P27/RUN13-P27-E4-red.json` |
| RUN13-P27-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN13/P27/RUN13-P27-E5-logs.txt` |
| RUN13-P28-E1 | Panel reconectado y recibiendo eventos | `evidencias/v2.5/RUN13/P28/RUN13-P28-E1-captura.jpg` |
| RUN13-P28-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN13/P28/RUN13-P28-E2-red.json` |
| RUN13-P28-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN13/P28/RUN13-P28-E3-logs.txt` |

## RUN14 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.5; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN14-P27-E1 | Pedido recibido en vivo en el panel de despacho | `evidencias/v2.5/RUN14/P27/RUN14-P27-E1-captura.jpg` |
| RUN14-P27-E2 | Pedido en MongoDB después de avanzar | `evidencias/v2.5/RUN14/P27/RUN14-P27-E2-datos.json` |
| RUN14-P27-E3 | Pedido en preparación | `evidencias/v2.5/RUN14/P27/RUN14-P27-E3-captura.jpg` |
| RUN14-P27-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN14/P27/RUN14-P27-E4-red.json` |
| RUN14-P27-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN14/P27/RUN14-P27-E5-logs.txt` |
| RUN14-P28-E1 | Panel reconectado y recibiendo eventos | `evidencias/v2.5/RUN14/P28/RUN14-P28-E1-captura.jpg` |
| RUN14-P28-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/RUN14/P28/RUN14-P28-E2-red.json` |
| RUN14-P28-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/RUN14/P28/RUN14-P28-E3-logs.txt` |

## RUN15 (escritorio 1366 x 768; versión v2.6; versión final, se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN15-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.6/RUN15/P01/RUN15-P01-E1-captura.jpg` |
| RUN15-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.6/RUN15/P01/RUN15-P01-E2-captura.jpg` |
| RUN15-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P01/RUN15-P01-E3-red.json` |
| RUN15-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P01/RUN15-P01-E4-logs.txt` |
| RUN15-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.6/RUN15/P02/RUN15-P02-E1-captura.jpg` |
| RUN15-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P02/RUN15-P02-E2-red.json` |
| RUN15-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P02/RUN15-P02-E3-logs.txt` |
| RUN15-P03-E1 | Inventario antes del cambio | `evidencias/v2.6/RUN15/P03/RUN15-P03-E1-captura.jpg` |
| RUN15-P03-E2 | Inventario después de recargar | `evidencias/v2.6/RUN15/P03/RUN15-P03-E2-captura.jpg` |
| RUN15-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.6/RUN15/P03/RUN15-P03-E3-datos.json` |
| RUN15-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P03/RUN15-P03-E4-red.json` |
| RUN15-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P03/RUN15-P03-E5-logs.txt` |
| RUN15-P04-E1 | Producto agregado | `evidencias/v2.6/RUN15/P04/RUN15-P04-E1-captura.jpg` |
| RUN15-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.6/RUN15/P04/RUN15-P04-E2-datos.json` |
| RUN15-P04-E3 | Producto eliminado | `evidencias/v2.6/RUN15/P04/RUN15-P04-E3-captura.jpg` |
| RUN15-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.6/RUN15/P04/RUN15-P04-E4-datos.json` |
| RUN15-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P04/RUN15-P04-E5-red.json` |
| RUN15-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P04/RUN15-P04-E6-logs.txt` |
| RUN15-P05-E1 | Inventario visto por el dueño | `evidencias/v2.6/RUN15/P05/RUN15-P05-E1-captura.jpg` |
| RUN15-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P05/RUN15-P05-E2-red.json` |
| RUN15-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P05/RUN15-P05-E3-logs.txt` |
| RUN15-P06-E1 | Aviso de stock inválido | `evidencias/v2.6/RUN15/P06/RUN15-P06-E1-captura.jpg` |
| RUN15-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P06/RUN15-P06-E2-red.json` |
| RUN15-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P06/RUN15-P06-E3-logs.txt` |
| RUN15-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.6/RUN15/P07/RUN15-P07-E1-captura.jpg` |
| RUN15-P07-E2 | Inventario recuperado | `evidencias/v2.6/RUN15/P07/RUN15-P07-E2-captura.jpg` |
| RUN15-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P07/RUN15-P07-E3-red.json` |
| RUN15-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P07/RUN15-P07-E4-logs.txt` |
| RUN15-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.6/RUN15/P08/RUN15-P08-E1-datos.json` |
| RUN15-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.6/RUN15/P08/RUN15-P08-E2-captura.jpg` |
| RUN15-P08-E3 | Carta sin el producto 6 | `evidencias/v2.6/RUN15/P08/RUN15-P08-E3-captura.jpg` |
| RUN15-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.6/RUN15/P08/RUN15-P08-E4-datos.json` |
| RUN15-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P08/RUN15-P08-E5-red.json` |
| RUN15-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P08/RUN15-P08-E6-logs.txt` |
| RUN15-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.6/RUN15/P09/RUN15-P09-E1-captura.jpg` |
| RUN15-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.6/RUN15/P09/RUN15-P09-E2-captura.jpg` |
| RUN15-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.6/RUN15/P09/RUN15-P09-E3-datos.json` |
| RUN15-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.6/RUN15/P09/RUN15-P09-E4-datos.json` |
| RUN15-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P09/RUN15-P09-E5-red.json` |
| RUN15-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P09/RUN15-P09-E6-logs.txt` |
| RUN15-P10-E1 | Rechazo por falta de stock | `evidencias/v2.6/RUN15/P10/RUN15-P10-E1-captura.jpg` |
| RUN15-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.6/RUN15/P10/RUN15-P10-E2-datos.json` |
| RUN15-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P10/RUN15-P10-E3-red.json` |
| RUN15-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P10/RUN15-P10-E4-logs.txt` |
| RUN15-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.6/RUN15/P33/RUN15-P33-E1-datos.json` |
| RUN15-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.6/RUN15/P33/RUN15-P33-E2-captura.jpg` |
| RUN15-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P33/RUN15-P33-E3-red.json` |
| RUN15-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P33/RUN15-P33-E4-logs.txt` |
| RUN15-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.6/RUN15/P11/RUN15-P11-E1-captura.jpg` |
| RUN15-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.6/RUN15/P11/RUN15-P11-E2-datos.json` |
| RUN15-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.6/RUN15/P11/RUN15-P11-E3-captura.jpg` |
| RUN15-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.6/RUN15/P11/RUN15-P11-E4-datos.json` |
| RUN15-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P11/RUN15-P11-E5-red.json` |
| RUN15-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P11/RUN15-P11-E6-logs.txt` |
| RUN15-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.6/RUN15/P12/RUN15-P12-E1-datos.json` |
| RUN15-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.6/RUN15/P12/RUN15-P12-E2-datos.json` |
| RUN15-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P12/RUN15-P12-E3-logs.txt` |
| RUN15-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.6/RUN15/P13/RUN15-P13-E1-datos.json` |
| RUN15-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.6/RUN15/P13/RUN15-P13-E2-captura.jpg` |
| RUN15-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P13/RUN15-P13-E3-red.json` |
| RUN15-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P13/RUN15-P13-E4-logs.txt` |
| RUN15-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.6/RUN15/P14/RUN15-P14-E1-datos.json` |
| RUN15-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.6/RUN15/P14/RUN15-P14-E2-captura.jpg` |
| RUN15-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P14/RUN15-P14-E3-red.json` |
| RUN15-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P14/RUN15-P14-E4-logs.txt` |
| RUN15-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.6/RUN15/P15/RUN15-P15-E1-captura.jpg` |
| RUN15-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.6/RUN15/P15/RUN15-P15-E2-captura.jpg` |
| RUN15-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P15/RUN15-P15-E3-red.json` |
| RUN15-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P15/RUN15-P15-E4-logs.txt` |
| RUN15-P16-E1 | Respuesta de la consulta demasiado profunda | `evidencias/v2.6/RUN15/P16/RUN15-P16-E1-datos.json` |
| RUN15-P16-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P16/RUN15-P16-E2-red.json` |
| RUN15-P16-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P16/RUN15-P16-E3-logs.txt` |
| RUN15-P17-E1 | Pedido anulado | `evidencias/v2.6/RUN15/P17/RUN15-P17-E1-captura.jpg` |
| RUN15-P17-E2 | Pedido y stock después de anular | `evidencias/v2.6/RUN15/P17/RUN15-P17-E2-datos.json` |
| RUN15-P17-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P17/RUN15-P17-E3-red.json` |
| RUN15-P17-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P17/RUN15-P17-E4-logs.txt` |
| RUN15-P18-E1 | Rechazo del motivo corto | `evidencias/v2.6/RUN15/P18/RUN15-P18-E1-captura.jpg` |
| RUN15-P18-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P18/RUN15-P18-E2-red.json` |
| RUN15-P18-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P18/RUN15-P18-E3-logs.txt` |
| RUN15-P19-E1 | Correo verificado | `evidencias/v2.6/RUN15/P19/RUN15-P19-E1-captura.jpg` |
| RUN15-P19-E2 | Usuario y cliente creados | `evidencias/v2.6/RUN15/P19/RUN15-P19-E2-datos.json` |
| RUN15-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.6/RUN15/P19/RUN15-P19-E3-captura.jpg` |
| RUN15-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P19/RUN15-P19-E4-red.json` |
| RUN15-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P19/RUN15-P19-E5-logs.txt` |
| RUN15-P20-E1 | RUT inválido rechazado | `evidencias/v2.6/RUN15/P20/RUN15-P20-E1-captura.jpg` |
| RUN15-P20-E2 | Código inválido rechazado | `evidencias/v2.6/RUN15/P20/RUN15-P20-E2-captura.jpg` |
| RUN15-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.6/RUN15/P20/RUN15-P20-E3-captura.jpg` |
| RUN15-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P20/RUN15-P20-E4-red.json` |
| RUN15-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P20/RUN15-P20-E5-logs.txt` |
| RUN15-P21-E1 | Datos guardados | `evidencias/v2.6/RUN15/P21/RUN15-P21-E1-captura.jpg` |
| RUN15-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.6/RUN15/P21/RUN15-P21-E2-captura.jpg` |
| RUN15-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.6/RUN15/P21/RUN15-P21-E3-datos.json` |
| RUN15-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P21/RUN15-P21-E4-red.json` |
| RUN15-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P21/RUN15-P21-E5-logs.txt` |
| RUN15-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.6/RUN15/P22/RUN15-P22-E1-captura.jpg` |
| RUN15-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.6/RUN15/P22/RUN15-P22-E2-captura.jpg` |
| RUN15-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P22/RUN15-P22-E3-red.json` |
| RUN15-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P22/RUN15-P22-E4-logs.txt` |
| RUN15-P23-E1 | Confirmación del contacto | `evidencias/v2.6/RUN15/P23/RUN15-P23-E1-captura.jpg` |
| RUN15-P23-E2 | Mensaje en fn_clients.contact_messages | `evidencias/v2.6/RUN15/P23/RUN15-P23-E2-datos.json` |
| RUN15-P23-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P23/RUN15-P23-E3-red.json` |
| RUN15-P23-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P23/RUN15-P23-E4-logs.txt` |
| RUN15-P24-E1 | Cliente editado y dado de baja | `evidencias/v2.6/RUN15/P24/RUN15-P24-E1-captura.jpg` |
| RUN15-P24-E2 | Pedro en clients y users | `evidencias/v2.6/RUN15/P24/RUN15-P24-E2-datos.json` |
| RUN15-P24-E3 | Inicio de sesión de la cuenta dada de baja | `evidencias/v2.6/RUN15/P24/RUN15-P24-E3-captura.jpg` |
| RUN15-P24-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P24/RUN15-P24-E4-red.json` |
| RUN15-P24-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P24/RUN15-P24-E5-logs.txt` |
| RUN15-P25-E1 | Usuario creado y con perfil cambiado | `evidencias/v2.6/RUN15/P25/RUN15-P25-E1-captura.jpg` |
| RUN15-P25-E2 | Usuario en fn_auth.users | `evidencias/v2.6/RUN15/P25/RUN15-P25-E2-datos.json` |
| RUN15-P25-E3 | La cuenta nueva entra con el perfil despacho | `evidencias/v2.6/RUN15/P25/RUN15-P25-E3-captura.jpg` |
| RUN15-P25-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P25/RUN15-P25-E4-red.json` |
| RUN15-P25-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P25/RUN15-P25-E5-logs.txt` |
| RUN15-P26-E1 | Administración vista por un cliente | `evidencias/v2.6/RUN15/P26/RUN15-P26-E1-captura.jpg` |
| RUN15-P26-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P26/RUN15-P26-E2-red.json` |
| RUN15-P26-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P26/RUN15-P26-E3-logs.txt` |
| RUN15-P27-E1 | Pedido recibido en vivo en el panel de despacho | `evidencias/v2.6/RUN15/P27/RUN15-P27-E1-captura.jpg` |
| RUN15-P27-E2 | Pedido en MongoDB después de avanzar | `evidencias/v2.6/RUN15/P27/RUN15-P27-E2-datos.json` |
| RUN15-P27-E3 | Pedido en preparación | `evidencias/v2.6/RUN15/P27/RUN15-P27-E3-captura.jpg` |
| RUN15-P27-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P27/RUN15-P27-E4-red.json` |
| RUN15-P27-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P27/RUN15-P27-E5-logs.txt` |
| RUN15-P28-E1 | Panel reconectado y recibiendo eventos | `evidencias/v2.6/RUN15/P28/RUN15-P28-E1-captura.jpg` |
| RUN15-P28-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P28/RUN15-P28-E2-red.json` |
| RUN15-P28-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P28/RUN15-P28-E3-logs.txt` |
| RUN15-P29-E1 | Boleta emitida | `evidencias/v2.6/RUN15/P29/RUN15-P29-E1-captura.jpg` |
| RUN15-P29-E2 | Boletas del pedido en fn_orders.receipts | `evidencias/v2.6/RUN15/P29/RUN15-P29-E2-datos.json` |
| RUN15-P29-E3 | Ana ve la boleta en Mis pedidos | `evidencias/v2.6/RUN15/P29/RUN15-P29-E3-captura.jpg` |
| RUN15-P29-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P29/RUN15-P29-E4-red.json` |
| RUN15-P29-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P29/RUN15-P29-E5-logs.txt` |
| RUN15-P30-E1 | Pedidos vendidos del mes en fn_orders.orders | `evidencias/v2.6/RUN15/P30/RUN15-P30-E1-datos.json` |
| RUN15-P30-E2 | Reporte del dueño | `evidencias/v2.6/RUN15/P30/RUN15-P30-E2-captura.jpg` |
| RUN15-P30-E3 | Reporte visto por el cajero | `evidencias/v2.6/RUN15/P30/RUN15-P30-E3-captura.jpg` |
| RUN15-P30-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P30/RUN15-P30-E4-red.json` |
| RUN15-P30-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P30/RUN15-P30-E5-logs.txt` |
| RUN15-P32-E1 | Límite de intentos de inicio de sesión | `evidencias/v2.6/RUN15/P32/RUN15-P32-E1-captura.jpg` |
| RUN15-P32-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN15/P32/RUN15-P32-E2-red.json` |
| RUN15-P32-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN15/P32/RUN15-P32-E3-logs.txt` |

## RUN16 (escritorio 1366 x 768; versión v2.6; versión final, se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN16-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.6/RUN16/P01/RUN16-P01-E1-captura.jpg` |
| RUN16-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.6/RUN16/P01/RUN16-P01-E2-captura.jpg` |
| RUN16-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P01/RUN16-P01-E3-red.json` |
| RUN16-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P01/RUN16-P01-E4-logs.txt` |
| RUN16-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.6/RUN16/P02/RUN16-P02-E1-captura.jpg` |
| RUN16-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P02/RUN16-P02-E2-red.json` |
| RUN16-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P02/RUN16-P02-E3-logs.txt` |
| RUN16-P03-E1 | Inventario antes del cambio | `evidencias/v2.6/RUN16/P03/RUN16-P03-E1-captura.jpg` |
| RUN16-P03-E2 | Inventario después de recargar | `evidencias/v2.6/RUN16/P03/RUN16-P03-E2-captura.jpg` |
| RUN16-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.6/RUN16/P03/RUN16-P03-E3-datos.json` |
| RUN16-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P03/RUN16-P03-E4-red.json` |
| RUN16-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P03/RUN16-P03-E5-logs.txt` |
| RUN16-P04-E1 | Producto agregado | `evidencias/v2.6/RUN16/P04/RUN16-P04-E1-captura.jpg` |
| RUN16-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.6/RUN16/P04/RUN16-P04-E2-datos.json` |
| RUN16-P04-E3 | Producto eliminado | `evidencias/v2.6/RUN16/P04/RUN16-P04-E3-captura.jpg` |
| RUN16-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.6/RUN16/P04/RUN16-P04-E4-datos.json` |
| RUN16-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P04/RUN16-P04-E5-red.json` |
| RUN16-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P04/RUN16-P04-E6-logs.txt` |
| RUN16-P05-E1 | Inventario visto por el dueño | `evidencias/v2.6/RUN16/P05/RUN16-P05-E1-captura.jpg` |
| RUN16-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P05/RUN16-P05-E2-red.json` |
| RUN16-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P05/RUN16-P05-E3-logs.txt` |
| RUN16-P06-E1 | Aviso de stock inválido | `evidencias/v2.6/RUN16/P06/RUN16-P06-E1-captura.jpg` |
| RUN16-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P06/RUN16-P06-E2-red.json` |
| RUN16-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P06/RUN16-P06-E3-logs.txt` |
| RUN16-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.6/RUN16/P07/RUN16-P07-E1-captura.jpg` |
| RUN16-P07-E2 | Inventario recuperado | `evidencias/v2.6/RUN16/P07/RUN16-P07-E2-captura.jpg` |
| RUN16-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P07/RUN16-P07-E3-red.json` |
| RUN16-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P07/RUN16-P07-E4-logs.txt` |
| RUN16-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.6/RUN16/P08/RUN16-P08-E1-datos.json` |
| RUN16-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.6/RUN16/P08/RUN16-P08-E2-captura.jpg` |
| RUN16-P08-E3 | Carta sin el producto 6 | `evidencias/v2.6/RUN16/P08/RUN16-P08-E3-captura.jpg` |
| RUN16-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.6/RUN16/P08/RUN16-P08-E4-datos.json` |
| RUN16-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P08/RUN16-P08-E5-red.json` |
| RUN16-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P08/RUN16-P08-E6-logs.txt` |
| RUN16-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.6/RUN16/P09/RUN16-P09-E1-captura.jpg` |
| RUN16-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.6/RUN16/P09/RUN16-P09-E2-captura.jpg` |
| RUN16-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.6/RUN16/P09/RUN16-P09-E3-datos.json` |
| RUN16-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.6/RUN16/P09/RUN16-P09-E4-datos.json` |
| RUN16-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P09/RUN16-P09-E5-red.json` |
| RUN16-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P09/RUN16-P09-E6-logs.txt` |
| RUN16-P10-E1 | Rechazo por falta de stock | `evidencias/v2.6/RUN16/P10/RUN16-P10-E1-captura.jpg` |
| RUN16-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.6/RUN16/P10/RUN16-P10-E2-datos.json` |
| RUN16-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P10/RUN16-P10-E3-red.json` |
| RUN16-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P10/RUN16-P10-E4-logs.txt` |
| RUN16-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.6/RUN16/P33/RUN16-P33-E1-datos.json` |
| RUN16-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.6/RUN16/P33/RUN16-P33-E2-captura.jpg` |
| RUN16-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P33/RUN16-P33-E3-red.json` |
| RUN16-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P33/RUN16-P33-E4-logs.txt` |
| RUN16-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.6/RUN16/P11/RUN16-P11-E1-captura.jpg` |
| RUN16-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.6/RUN16/P11/RUN16-P11-E2-datos.json` |
| RUN16-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.6/RUN16/P11/RUN16-P11-E3-captura.jpg` |
| RUN16-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.6/RUN16/P11/RUN16-P11-E4-datos.json` |
| RUN16-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P11/RUN16-P11-E5-red.json` |
| RUN16-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P11/RUN16-P11-E6-logs.txt` |
| RUN16-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.6/RUN16/P12/RUN16-P12-E1-datos.json` |
| RUN16-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.6/RUN16/P12/RUN16-P12-E2-datos.json` |
| RUN16-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P12/RUN16-P12-E3-logs.txt` |
| RUN16-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.6/RUN16/P13/RUN16-P13-E1-datos.json` |
| RUN16-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.6/RUN16/P13/RUN16-P13-E2-captura.jpg` |
| RUN16-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P13/RUN16-P13-E3-red.json` |
| RUN16-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P13/RUN16-P13-E4-logs.txt` |
| RUN16-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.6/RUN16/P14/RUN16-P14-E1-datos.json` |
| RUN16-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.6/RUN16/P14/RUN16-P14-E2-captura.jpg` |
| RUN16-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P14/RUN16-P14-E3-red.json` |
| RUN16-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P14/RUN16-P14-E4-logs.txt` |
| RUN16-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.6/RUN16/P15/RUN16-P15-E1-captura.jpg` |
| RUN16-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.6/RUN16/P15/RUN16-P15-E2-captura.jpg` |
| RUN16-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P15/RUN16-P15-E3-red.json` |
| RUN16-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P15/RUN16-P15-E4-logs.txt` |
| RUN16-P19-E1 | Correo verificado | `evidencias/v2.6/RUN16/P19/RUN16-P19-E1-captura.jpg` |
| RUN16-P19-E2 | Usuario y cliente creados | `evidencias/v2.6/RUN16/P19/RUN16-P19-E2-datos.json` |
| RUN16-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.6/RUN16/P19/RUN16-P19-E3-captura.jpg` |
| RUN16-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P19/RUN16-P19-E4-red.json` |
| RUN16-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P19/RUN16-P19-E5-logs.txt` |
| RUN16-P20-E1 | RUT inválido rechazado | `evidencias/v2.6/RUN16/P20/RUN16-P20-E1-captura.jpg` |
| RUN16-P20-E2 | Código inválido rechazado | `evidencias/v2.6/RUN16/P20/RUN16-P20-E2-captura.jpg` |
| RUN16-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.6/RUN16/P20/RUN16-P20-E3-captura.jpg` |
| RUN16-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P20/RUN16-P20-E4-red.json` |
| RUN16-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P20/RUN16-P20-E5-logs.txt` |
| RUN16-P21-E1 | Datos guardados | `evidencias/v2.6/RUN16/P21/RUN16-P21-E1-captura.jpg` |
| RUN16-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.6/RUN16/P21/RUN16-P21-E2-captura.jpg` |
| RUN16-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.6/RUN16/P21/RUN16-P21-E3-datos.json` |
| RUN16-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P21/RUN16-P21-E4-red.json` |
| RUN16-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P21/RUN16-P21-E5-logs.txt` |
| RUN16-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.6/RUN16/P22/RUN16-P22-E1-captura.jpg` |
| RUN16-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.6/RUN16/P22/RUN16-P22-E2-captura.jpg` |
| RUN16-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN16/P22/RUN16-P22-E3-red.json` |
| RUN16-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN16/P22/RUN16-P22-E4-logs.txt` |

## RUN17 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.6; versión final, se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN17-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.6/RUN17/P01/RUN17-P01-E1-captura.jpg` |
| RUN17-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.6/RUN17/P01/RUN17-P01-E2-captura.jpg` |
| RUN17-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P01/RUN17-P01-E3-red.json` |
| RUN17-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P01/RUN17-P01-E4-logs.txt` |
| RUN17-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.6/RUN17/P02/RUN17-P02-E1-captura.jpg` |
| RUN17-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P02/RUN17-P02-E2-red.json` |
| RUN17-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P02/RUN17-P02-E3-logs.txt` |
| RUN17-P03-E1 | Inventario antes del cambio | `evidencias/v2.6/RUN17/P03/RUN17-P03-E1-captura.jpg` |
| RUN17-P03-E2 | Inventario después de recargar | `evidencias/v2.6/RUN17/P03/RUN17-P03-E2-captura.jpg` |
| RUN17-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.6/RUN17/P03/RUN17-P03-E3-datos.json` |
| RUN17-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P03/RUN17-P03-E4-red.json` |
| RUN17-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P03/RUN17-P03-E5-logs.txt` |
| RUN17-P04-E1 | Producto agregado | `evidencias/v2.6/RUN17/P04/RUN17-P04-E1-captura.jpg` |
| RUN17-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.6/RUN17/P04/RUN17-P04-E2-datos.json` |
| RUN17-P04-E3 | Producto eliminado | `evidencias/v2.6/RUN17/P04/RUN17-P04-E3-captura.jpg` |
| RUN17-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.6/RUN17/P04/RUN17-P04-E4-datos.json` |
| RUN17-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P04/RUN17-P04-E5-red.json` |
| RUN17-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P04/RUN17-P04-E6-logs.txt` |
| RUN17-P05-E1 | Inventario visto por el dueño | `evidencias/v2.6/RUN17/P05/RUN17-P05-E1-captura.jpg` |
| RUN17-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P05/RUN17-P05-E2-red.json` |
| RUN17-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P05/RUN17-P05-E3-logs.txt` |
| RUN17-P06-E1 | Aviso de stock inválido | `evidencias/v2.6/RUN17/P06/RUN17-P06-E1-captura.jpg` |
| RUN17-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P06/RUN17-P06-E2-red.json` |
| RUN17-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P06/RUN17-P06-E3-logs.txt` |
| RUN17-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.6/RUN17/P07/RUN17-P07-E1-captura.jpg` |
| RUN17-P07-E2 | Inventario recuperado | `evidencias/v2.6/RUN17/P07/RUN17-P07-E2-captura.jpg` |
| RUN17-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P07/RUN17-P07-E3-red.json` |
| RUN17-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P07/RUN17-P07-E4-logs.txt` |
| RUN17-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.6/RUN17/P08/RUN17-P08-E1-datos.json` |
| RUN17-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.6/RUN17/P08/RUN17-P08-E2-captura.jpg` |
| RUN17-P08-E3 | Carta sin el producto 6 | `evidencias/v2.6/RUN17/P08/RUN17-P08-E3-captura.jpg` |
| RUN17-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.6/RUN17/P08/RUN17-P08-E4-datos.json` |
| RUN17-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P08/RUN17-P08-E5-red.json` |
| RUN17-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P08/RUN17-P08-E6-logs.txt` |
| RUN17-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.6/RUN17/P09/RUN17-P09-E1-captura.jpg` |
| RUN17-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.6/RUN17/P09/RUN17-P09-E2-captura.jpg` |
| RUN17-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.6/RUN17/P09/RUN17-P09-E3-datos.json` |
| RUN17-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.6/RUN17/P09/RUN17-P09-E4-datos.json` |
| RUN17-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P09/RUN17-P09-E5-red.json` |
| RUN17-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P09/RUN17-P09-E6-logs.txt` |
| RUN17-P10-E1 | Rechazo por falta de stock | `evidencias/v2.6/RUN17/P10/RUN17-P10-E1-captura.jpg` |
| RUN17-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.6/RUN17/P10/RUN17-P10-E2-datos.json` |
| RUN17-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P10/RUN17-P10-E3-red.json` |
| RUN17-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P10/RUN17-P10-E4-logs.txt` |
| RUN17-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.6/RUN17/P33/RUN17-P33-E1-datos.json` |
| RUN17-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.6/RUN17/P33/RUN17-P33-E2-captura.jpg` |
| RUN17-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P33/RUN17-P33-E3-red.json` |
| RUN17-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P33/RUN17-P33-E4-logs.txt` |
| RUN17-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.6/RUN17/P11/RUN17-P11-E1-captura.jpg` |
| RUN17-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.6/RUN17/P11/RUN17-P11-E2-datos.json` |
| RUN17-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.6/RUN17/P11/RUN17-P11-E3-captura.jpg` |
| RUN17-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.6/RUN17/P11/RUN17-P11-E4-datos.json` |
| RUN17-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P11/RUN17-P11-E5-red.json` |
| RUN17-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P11/RUN17-P11-E6-logs.txt` |
| RUN17-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.6/RUN17/P12/RUN17-P12-E1-datos.json` |
| RUN17-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.6/RUN17/P12/RUN17-P12-E2-datos.json` |
| RUN17-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P12/RUN17-P12-E3-logs.txt` |
| RUN17-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.6/RUN17/P13/RUN17-P13-E1-datos.json` |
| RUN17-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.6/RUN17/P13/RUN17-P13-E2-captura.jpg` |
| RUN17-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P13/RUN17-P13-E3-red.json` |
| RUN17-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P13/RUN17-P13-E4-logs.txt` |
| RUN17-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.6/RUN17/P14/RUN17-P14-E1-datos.json` |
| RUN17-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.6/RUN17/P14/RUN17-P14-E2-captura.jpg` |
| RUN17-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P14/RUN17-P14-E3-red.json` |
| RUN17-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P14/RUN17-P14-E4-logs.txt` |
| RUN17-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.6/RUN17/P15/RUN17-P15-E1-captura.jpg` |
| RUN17-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.6/RUN17/P15/RUN17-P15-E2-captura.jpg` |
| RUN17-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P15/RUN17-P15-E3-red.json` |
| RUN17-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P15/RUN17-P15-E4-logs.txt` |
| RUN17-P19-E1 | Correo verificado | `evidencias/v2.6/RUN17/P19/RUN17-P19-E1-captura.jpg` |
| RUN17-P19-E2 | Usuario y cliente creados | `evidencias/v2.6/RUN17/P19/RUN17-P19-E2-datos.json` |
| RUN17-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.6/RUN17/P19/RUN17-P19-E3-captura.jpg` |
| RUN17-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P19/RUN17-P19-E4-red.json` |
| RUN17-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P19/RUN17-P19-E5-logs.txt` |
| RUN17-P20-E1 | RUT inválido rechazado | `evidencias/v2.6/RUN17/P20/RUN17-P20-E1-captura.jpg` |
| RUN17-P20-E2 | Código inválido rechazado | `evidencias/v2.6/RUN17/P20/RUN17-P20-E2-captura.jpg` |
| RUN17-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.6/RUN17/P20/RUN17-P20-E3-captura.jpg` |
| RUN17-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P20/RUN17-P20-E4-red.json` |
| RUN17-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P20/RUN17-P20-E5-logs.txt` |
| RUN17-P21-E1 | Datos guardados | `evidencias/v2.6/RUN17/P21/RUN17-P21-E1-captura.jpg` |
| RUN17-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.6/RUN17/P21/RUN17-P21-E2-captura.jpg` |
| RUN17-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.6/RUN17/P21/RUN17-P21-E3-datos.json` |
| RUN17-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P21/RUN17-P21-E4-red.json` |
| RUN17-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P21/RUN17-P21-E5-logs.txt` |
| RUN17-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.6/RUN17/P22/RUN17-P22-E1-captura.jpg` |
| RUN17-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.6/RUN17/P22/RUN17-P22-E2-captura.jpg` |
| RUN17-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN17/P22/RUN17-P22-E3-red.json` |
| RUN17-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN17/P22/RUN17-P22-E4-logs.txt` |

## RUN18 (móvil 390 x 844 (emulación móvil de Chrome); versión v2.6; versión final, se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN18-P01-E1 | Destino del admin después de iniciar sesión | `evidencias/v2.6/RUN18/P01/RUN18-P01-E1-captura.jpg` |
| RUN18-P01-E2 | Destino de ana después de iniciar sesión | `evidencias/v2.6/RUN18/P01/RUN18-P01-E2-captura.jpg` |
| RUN18-P01-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P01/RUN18-P01-E3-red.json` |
| RUN18-P01-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P01/RUN18-P01-E4-logs.txt` |
| RUN18-P02-E1 | Mensaje de credenciales incorrectas | `evidencias/v2.6/RUN18/P02/RUN18-P02-E1-captura.jpg` |
| RUN18-P02-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P02/RUN18-P02-E2-red.json` |
| RUN18-P02-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P02/RUN18-P02-E3-logs.txt` |
| RUN18-P03-E1 | Inventario antes del cambio | `evidencias/v2.6/RUN18/P03/RUN18-P03-E1-captura.jpg` |
| RUN18-P03-E2 | Inventario después de recargar | `evidencias/v2.6/RUN18/P03/RUN18-P03-E2-captura.jpg` |
| RUN18-P03-E3 | Producto 2 en fn_inventory.products después del cambio | `evidencias/v2.6/RUN18/P03/RUN18-P03-E3-datos.json` |
| RUN18-P03-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P03/RUN18-P03-E4-red.json` |
| RUN18-P03-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P03/RUN18-P03-E5-logs.txt` |
| RUN18-P04-E1 | Producto agregado | `evidencias/v2.6/RUN18/P04/RUN18-P04-E1-captura.jpg` |
| RUN18-P04-E2 | Producto 8 en MongoDB después de editarlo | `evidencias/v2.6/RUN18/P04/RUN18-P04-E2-datos.json` |
| RUN18-P04-E3 | Producto eliminado | `evidencias/v2.6/RUN18/P04/RUN18-P04-E3-captura.jpg` |
| RUN18-P04-E4 | Búsqueda del producto 8 en MongoDB después de eliminarlo | `evidencias/v2.6/RUN18/P04/RUN18-P04-E4-datos.json` |
| RUN18-P04-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P04/RUN18-P04-E5-red.json` |
| RUN18-P04-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P04/RUN18-P04-E6-logs.txt` |
| RUN18-P05-E1 | Inventario visto por el dueño | `evidencias/v2.6/RUN18/P05/RUN18-P05-E1-captura.jpg` |
| RUN18-P05-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P05/RUN18-P05-E2-red.json` |
| RUN18-P05-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P05/RUN18-P05-E3-logs.txt` |
| RUN18-P06-E1 | Aviso de stock inválido | `evidencias/v2.6/RUN18/P06/RUN18-P06-E1-captura.jpg` |
| RUN18-P06-E2 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P06/RUN18-P06-E2-red.json` |
| RUN18-P06-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P06/RUN18-P06-E3-logs.txt` |
| RUN18-P07-E1 | Inventario con el servicio detenido | `evidencias/v2.6/RUN18/P07/RUN18-P07-E1-captura.jpg` |
| RUN18-P07-E2 | Inventario recuperado | `evidencias/v2.6/RUN18/P07/RUN18-P07-E2-captura.jpg` |
| RUN18-P07-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P07/RUN18-P07-E3-red.json` |
| RUN18-P07-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P07/RUN18-P07-E4-logs.txt` |
| RUN18-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.6/RUN18/P08/RUN18-P08-E1-datos.json` |
| RUN18-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.6/RUN18/P08/RUN18-P08-E2-captura.jpg` |
| RUN18-P08-E3 | Carta sin el producto 6 | `evidencias/v2.6/RUN18/P08/RUN18-P08-E3-captura.jpg` |
| RUN18-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.6/RUN18/P08/RUN18-P08-E4-datos.json` |
| RUN18-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P08/RUN18-P08-E5-red.json` |
| RUN18-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P08/RUN18-P08-E6-logs.txt` |
| RUN18-P09-E1 | Carrito con dos productos y datos de envío | `evidencias/v2.6/RUN18/P09/RUN18-P09-E1-captura.jpg` |
| RUN18-P09-E2 | Página de pago con el pedido creado | `evidencias/v2.6/RUN18/P09/RUN18-P09-E2-captura.jpg` |
| RUN18-P09-E3 | Pedido PED-000001 en fn_orders.orders | `evidencias/v2.6/RUN18/P09/RUN18-P09-E3-datos.json` |
| RUN18-P09-E4 | Stock de los productos 1 y 3 antes y después | `evidencias/v2.6/RUN18/P09/RUN18-P09-E4-datos.json` |
| RUN18-P09-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P09/RUN18-P09-E5-red.json` |
| RUN18-P09-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P09/RUN18-P09-E6-logs.txt` |
| RUN18-P10-E1 | Rechazo por falta de stock | `evidencias/v2.6/RUN18/P10/RUN18-P10-E1-captura.jpg` |
| RUN18-P10-E2 | Producto 5 en MongoDB después del rechazo | `evidencias/v2.6/RUN18/P10/RUN18-P10-E2-datos.json` |
| RUN18-P10-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P10/RUN18-P10-E3-red.json` |
| RUN18-P10-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P10/RUN18-P10-E4-logs.txt` |
| RUN18-P33-E1 | Carrito guardado en el navegador | `evidencias/v2.6/RUN18/P33/RUN18-P33-E1-datos.json` |
| RUN18-P33-E2 | Cantidad limitada a 50 | `evidencias/v2.6/RUN18/P33/RUN18-P33-E2-captura.jpg` |
| RUN18-P33-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P33/RUN18-P33-E3-red.json` |
| RUN18-P33-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P33/RUN18-P33-E4-logs.txt` |
| RUN18-P11-E1 | Pago iniciado, esperando al proveedor | `evidencias/v2.6/RUN18/P11/RUN18-P11-E1-captura.jpg` |
| RUN18-P11-E2 | Aviso firmado del proveedor de prueba y su respuesta | `evidencias/v2.6/RUN18/P11/RUN18-P11-E2-datos.json` |
| RUN18-P11-E3 | Pago aprobado en la pantalla | `evidencias/v2.6/RUN18/P11/RUN18-P11-E3-captura.jpg` |
| RUN18-P11-E4 | Pago y pedido en MongoDB después del aviso | `evidencias/v2.6/RUN18/P11/RUN18-P11-E4-datos.json` |
| RUN18-P11-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P11/RUN18-P11-E5-red.json` |
| RUN18-P11-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P11/RUN18-P11-E6-logs.txt` |
| RUN18-P12-E1 | Reenvío del mismo aviso y su respuesta | `evidencias/v2.6/RUN18/P12/RUN18-P12-E1-datos.json` |
| RUN18-P12-E2 | Pagos e historial del pedido después del reenvío | `evidencias/v2.6/RUN18/P12/RUN18-P12-E2-datos.json` |
| RUN18-P12-E3 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P12/RUN18-P12-E3-logs.txt` |
| RUN18-P13-E1 | S20 del pedido PED-000001 (lectura autorizada posterior) | `evidencias/v2.6/RUN18/P13/RUN18-P13-E1-datos.json` |
| RUN18-P13-E2 | Detalle del pedido en Mis pedidos | `evidencias/v2.6/RUN18/P13/RUN18-P13-E2-captura.jpg` |
| RUN18-P13-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P13/RUN18-P13-E3-red.json` |
| RUN18-P13-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P13/RUN18-P13-E4-logs.txt` |
| RUN18-P14-E1 | S20 del pedido de ana pedido por pedro | `evidencias/v2.6/RUN18/P14/RUN18-P14-E1-datos.json` |
| RUN18-P14-E2 | Intento de ver un pedido ajeno | `evidencias/v2.6/RUN18/P14/RUN18-P14-E2-captura.jpg` |
| RUN18-P14-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P14/RUN18-P14-E3-red.json` |
| RUN18-P14-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P14/RUN18-P14-E4-logs.txt` |
| RUN18-P15-E1 | Detalle incompleto con inventory detenido | `evidencias/v2.6/RUN18/P15/RUN18-P15-E1-captura.jpg` |
| RUN18-P15-E2 | Detalle completo tras la recuperación | `evidencias/v2.6/RUN18/P15/RUN18-P15-E2-captura.jpg` |
| RUN18-P15-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P15/RUN18-P15-E3-red.json` |
| RUN18-P15-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P15/RUN18-P15-E4-logs.txt` |
| RUN18-P19-E1 | Correo verificado | `evidencias/v2.6/RUN18/P19/RUN18-P19-E1-captura.jpg` |
| RUN18-P19-E2 | Usuario y cliente creados | `evidencias/v2.6/RUN18/P19/RUN18-P19-E2-datos.json` |
| RUN18-P19-E3 | Sesión iniciada con la cuenta nueva | `evidencias/v2.6/RUN18/P19/RUN18-P19-E3-captura.jpg` |
| RUN18-P19-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P19/RUN18-P19-E4-red.json` |
| RUN18-P19-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P19/RUN18-P19-E5-logs.txt` |
| RUN18-P20-E1 | RUT inválido rechazado | `evidencias/v2.6/RUN18/P20/RUN18-P20-E1-captura.jpg` |
| RUN18-P20-E2 | Código inválido rechazado | `evidencias/v2.6/RUN18/P20/RUN18-P20-E2-captura.jpg` |
| RUN18-P20-E3 | Inicio de sesión sin verificar rechazado | `evidencias/v2.6/RUN18/P20/RUN18-P20-E3-captura.jpg` |
| RUN18-P20-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P20/RUN18-P20-E4-red.json` |
| RUN18-P20-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P20/RUN18-P20-E5-logs.txt` |
| RUN18-P21-E1 | Datos guardados | `evidencias/v2.6/RUN18/P21/RUN18-P21-E1-captura.jpg` |
| RUN18-P21-E2 | Mi cuenta en una nueva sesión | `evidencias/v2.6/RUN18/P21/RUN18-P21-E2-captura.jpg` |
| RUN18-P21-E3 | Cliente ana en fn_clients.clients | `evidencias/v2.6/RUN18/P21/RUN18-P21-E3-datos.json` |
| RUN18-P21-E4 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P21/RUN18-P21-E4-red.json` |
| RUN18-P21-E5 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P21/RUN18-P21-E5-logs.txt` |
| RUN18-P22-E1 | Mi cuenta sin sesión | `evidencias/v2.6/RUN18/P22/RUN18-P22-E1-captura.jpg` |
| RUN18-P22-E2 | Vuelta al login con la sesión revocada | `evidencias/v2.6/RUN18/P22/RUN18-P22-E2-captura.jpg` |
| RUN18-P22-E3 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN18/P22/RUN18-P22-E3-red.json` |
| RUN18-P22-E4 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN18/P22/RUN18-P22-E4-logs.txt` |

## RUN19 (escritorio 1366 x 768; versión v2.6; versión final, ejecución dirigida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| RUN19-P08-E1 | Productos de S01 (available=true) | `evidencias/v2.6/RUN19/P08/RUN19-P08-E1-datos.json` |
| RUN19-P08-E2 | Carta con todos los productos disponibles | `evidencias/v2.6/RUN19/P08/RUN19-P08-E2-captura.jpg` |
| RUN19-P08-E3 | Carta sin el producto 6 | `evidencias/v2.6/RUN19/P08/RUN19-P08-E3-captura.jpg` |
| RUN19-P08-E4 | Producto 6 en MongoDB | `evidencias/v2.6/RUN19/P08/RUN19-P08-E4-datos.json` |
| RUN19-P08-E5 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/RUN19/P08/RUN19-P08-E5-red.json` |
| RUN19-P08-E6 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/RUN19/P08/RUN19-P08-E6-logs.txt` |

## P31: revisión responsiva P31 (Fallida; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| P31-REV-E1 | index.html en móvil 390 x 844 | `evidencias/v2.3/P31/P31-REV-E1-captura.jpg` |
| P31-REV-E2 | pedidos_online.html en móvil 390 x 844 | `evidencias/v2.3/P31/P31-REV-E2-captura.jpg` |
| P31-REV-E3 | carrito.html en móvil 390 x 844 | `evidencias/v2.3/P31/P31-REV-E3-captura.jpg` |
| P31-REV-E4 | registrarse.html en móvil 390 x 844 | `evidencias/v2.3/P31/P31-REV-E4-captura.jpg` |
| P31-REV-E5 | verificar_correo.html en móvil 390 x 844 | `evidencias/v2.3/P31/P31-REV-E5-captura.jpg` |
| P31-REV-E6 | iniciar_sesion.html en móvil 390 x 844 | `evidencias/v2.3/P31/P31-REV-E6-captura.jpg` |
| P31-REV-E7 | contacto.html en móvil 390 x 844 | `evidencias/v2.3/P31/P31-REV-E7-captura.jpg` |
| P31-REV-E8 | pago.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.3/P31/P31-REV-E8-captura.jpg` |
| P31-REV-E9 | mis_pedidos.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.3/P31/P31-REV-E9-captura.jpg` |
| P31-REV-E10 | mi_cuenta.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.3/P31/P31-REV-E10-captura.jpg` |
| P31-REV-E11 | inventario.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.3/P31/P31-REV-E11-captura.jpg` |
| P31-REV-E12 | administracion.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.3/P31/P31-REV-E12-captura.jpg` |
| P31-REV-E13 | despacho.html en móvil 390 x 844 como despacho@frionatural.cl | `evidencias/v2.3/P31/P31-REV-E13-captura.jpg` |
| P31-REV-E14 | cajero.html en móvil 390 x 844 como cajero@frionatural.cl | `evidencias/v2.3/P31/P31-REV-E14-captura.jpg` |
| P31-REV-E15 | reporte.html en móvil 390 x 844 como dueno@frionatural.cl | `evidencias/v2.3/P31/P31-REV-E15-captura.jpg` |
| P31-REV-E16 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.3/P31/P31-REV-E16-red.json` |
| P31-REV-E17 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.3/P31/P31-REV-E17-logs.txt` |

## P31-v2: revisión responsiva P31 (Aprobada; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| P31-v2-REV-E1 | index.html en móvil 390 x 844 | `evidencias/v2.4/P31-v2/P31-v2-REV-E1-captura.jpg` |
| P31-v2-REV-E2 | pedidos_online.html en móvil 390 x 844 | `evidencias/v2.4/P31-v2/P31-v2-REV-E2-captura.jpg` |
| P31-v2-REV-E3 | carrito.html en móvil 390 x 844 | `evidencias/v2.4/P31-v2/P31-v2-REV-E3-captura.jpg` |
| P31-v2-REV-E4 | registrarse.html en móvil 390 x 844 | `evidencias/v2.4/P31-v2/P31-v2-REV-E4-captura.jpg` |
| P31-v2-REV-E5 | verificar_correo.html en móvil 390 x 844 | `evidencias/v2.4/P31-v2/P31-v2-REV-E5-captura.jpg` |
| P31-v2-REV-E6 | iniciar_sesion.html en móvil 390 x 844 | `evidencias/v2.4/P31-v2/P31-v2-REV-E6-captura.jpg` |
| P31-v2-REV-E7 | contacto.html en móvil 390 x 844 | `evidencias/v2.4/P31-v2/P31-v2-REV-E7-captura.jpg` |
| P31-v2-REV-E8 | pago.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E8-captura.jpg` |
| P31-v2-REV-E9 | mis_pedidos.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E9-captura.jpg` |
| P31-v2-REV-E10 | mi_cuenta.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E10-captura.jpg` |
| P31-v2-REV-E11 | inventario.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E11-captura.jpg` |
| P31-v2-REV-E12 | administracion.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E12-captura.jpg` |
| P31-v2-REV-E13 | despacho.html en móvil 390 x 844 como despacho@frionatural.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E13-captura.jpg` |
| P31-v2-REV-E14 | cajero.html en móvil 390 x 844 como cajero@frionatural.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E14-captura.jpg` |
| P31-v2-REV-E15 | reporte.html en móvil 390 x 844 como dueno@frionatural.cl | `evidencias/v2.4/P31-v2/P31-v2-REV-E15-captura.jpg` |
| P31-v2-REV-E16 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.4/P31-v2/P31-v2-REV-E16-red.json` |
| P31-v2-REV-E17 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.4/P31-v2/P31-v2-REV-E17-logs.txt` |

## P31-v3: revisión responsiva P31 (Aprobada; versión anterior, no se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| P31-v3-REV-E1 | index.html en móvil 390 x 844 | `evidencias/v2.5/P31-v3/P31-v3-REV-E1-captura.jpg` |
| P31-v3-REV-E2 | pedidos_online.html en móvil 390 x 844 | `evidencias/v2.5/P31-v3/P31-v3-REV-E2-captura.jpg` |
| P31-v3-REV-E3 | carrito.html en móvil 390 x 844 | `evidencias/v2.5/P31-v3/P31-v3-REV-E3-captura.jpg` |
| P31-v3-REV-E4 | registrarse.html en móvil 390 x 844 | `evidencias/v2.5/P31-v3/P31-v3-REV-E4-captura.jpg` |
| P31-v3-REV-E5 | verificar_correo.html en móvil 390 x 844 | `evidencias/v2.5/P31-v3/P31-v3-REV-E5-captura.jpg` |
| P31-v3-REV-E6 | iniciar_sesion.html en móvil 390 x 844 | `evidencias/v2.5/P31-v3/P31-v3-REV-E6-captura.jpg` |
| P31-v3-REV-E7 | contacto.html en móvil 390 x 844 | `evidencias/v2.5/P31-v3/P31-v3-REV-E7-captura.jpg` |
| P31-v3-REV-E8 | pago.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E8-captura.jpg` |
| P31-v3-REV-E9 | mis_pedidos.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E9-captura.jpg` |
| P31-v3-REV-E10 | mi_cuenta.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E10-captura.jpg` |
| P31-v3-REV-E11 | inventario.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E11-captura.jpg` |
| P31-v3-REV-E12 | administracion.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E12-captura.jpg` |
| P31-v3-REV-E13 | despacho.html en móvil 390 x 844 como despacho@frionatural.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E13-captura.jpg` |
| P31-v3-REV-E14 | cajero.html en móvil 390 x 844 como cajero@frionatural.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E14-captura.jpg` |
| P31-v3-REV-E15 | reporte.html en móvil 390 x 844 como dueno@frionatural.cl | `evidencias/v2.5/P31-v3/P31-v3-REV-E15-captura.jpg` |
| P31-v3-REV-E16 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.5/P31-v3/P31-v3-REV-E16-red.json` |
| P31-v3-REV-E17 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.5/P31-v3/P31-v3-REV-E17-logs.txt` |

## P31-v4: revisión responsiva P31 (Aprobada; versión final, se consolida)

| Evidencia | Descripción | Archivo |
|---|---|---|
| P31-v4-REV-E1 | index.html en móvil 390 x 844 | `evidencias/v2.6/P31-v4/P31-v4-REV-E1-captura.jpg` |
| P31-v4-REV-E2 | pedidos_online.html en móvil 390 x 844 | `evidencias/v2.6/P31-v4/P31-v4-REV-E2-captura.jpg` |
| P31-v4-REV-E3 | carrito.html en móvil 390 x 844 | `evidencias/v2.6/P31-v4/P31-v4-REV-E3-captura.jpg` |
| P31-v4-REV-E4 | registrarse.html en móvil 390 x 844 | `evidencias/v2.6/P31-v4/P31-v4-REV-E4-captura.jpg` |
| P31-v4-REV-E5 | verificar_correo.html en móvil 390 x 844 | `evidencias/v2.6/P31-v4/P31-v4-REV-E5-captura.jpg` |
| P31-v4-REV-E6 | iniciar_sesion.html en móvil 390 x 844 | `evidencias/v2.6/P31-v4/P31-v4-REV-E6-captura.jpg` |
| P31-v4-REV-E7 | contacto.html en móvil 390 x 844 | `evidencias/v2.6/P31-v4/P31-v4-REV-E7-captura.jpg` |
| P31-v4-REV-E8 | pago.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E8-captura.jpg` |
| P31-v4-REV-E9 | mis_pedidos.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E9-captura.jpg` |
| P31-v4-REV-E10 | mi_cuenta.html en móvil 390 x 844 como ana@correo.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E10-captura.jpg` |
| P31-v4-REV-E11 | inventario.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E11-captura.jpg` |
| P31-v4-REV-E12 | administracion.html en móvil 390 x 844 como admin@frionatural.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E12-captura.jpg` |
| P31-v4-REV-E13 | despacho.html en móvil 390 x 844 como despacho@frionatural.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E13-captura.jpg` |
| P31-v4-REV-E14 | cajero.html en móvil 390 x 844 como cajero@frionatural.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E14-captura.jpg` |
| P31-v4-REV-E15 | reporte.html en móvil 390 x 844 como dueno@frionatural.cl | `evidencias/v2.6/P31-v4/P31-v4-REV-E15-captura.jpg` |
| P31-v4-REV-E16 | Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) | `evidencias/v2.6/P31-v4/P31-v4-REV-E16-red.json` |
| P31-v4-REV-E17 | Líneas de los logs de los contenedores con los identificadores de correlación de la prueba | `evidencias/v2.6/P31-v4/P31-v4-REV-E17-logs.txt` |

## Regresión del backend

| Evidencia | Descripción | Archivo |
|---|---|---|
| REGRESION-pytest-v2.3 | Salida de la suite de 42 pruebas de API (Regresión del backend (pytest) sobre la versión v2.3, inicio 2026-11-26T23:39:59-03:00) | `evidencias/v2.3/REGRESION-pytest-v2.3.txt` |
| REGRESION-pytest-v2.4 | Salida de la suite de 42 pruebas de API (Regresión del backend (pytest) sobre la versión v2.4, inicio 2026-11-27T00:00:30-03:00) | `evidencias/v2.4/REGRESION-pytest-v2.4.txt` |
| REGRESION-pytest-v2.5 | Salida de la suite de 42 pruebas de API (Regresión del backend (pytest) sobre la versión v2.5, inicio 2026-11-27T00:13:25-03:00) | `evidencias/v2.5/REGRESION-pytest-v2.5.txt` |
| REGRESION-pytest-v2.6 | Salida de la suite de 42 pruebas de API (Regresión del backend (pytest) sobre la versión v2.6, inicio 2026-11-28T14:51:02-03:00) | `evidencias/v2.6/REGRESION-pytest-v2.6.txt` |
