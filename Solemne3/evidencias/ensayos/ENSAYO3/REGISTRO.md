# Registro de la ejecución ENSAYO3

| Campo | Valor |
|---|---|
| Ejecución | ENSAYO3 |
| Fecha y hora de inicio | 2026-11-26T23:32:31-03:00 |
| Ejecutor | Ensayo de depuración (no formal) |
| Versión | v1.3 con cambios sin registrar |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-26T23:33:24-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:32:31-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** admin llega a inventario.html y la cabecera muestra su correo y los enlaces de su rol. ana llega a index.html con los enlaces Mis pedidos y Mi cuenta. S07 responde 200 en ambos casos.
- **Resultado observado:**
  - La página llega a /inventario.html.
  - La pantalla muestra "admin@frionatural.cl" en #top-auth-links.
  - La cabecera del admin incluye Administración.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - La pantalla muestra "Mis pedidos" en #top-auth-links.
  - La cabecera de ana incluye Mi cuenta.
  - S07 respondió [200, 200] (se esperaba [200, 200]).
- **Identificadores de correlación del frontend:** 2c347a8a-3cb1-42cd-999e-7d034687aae6, 86fb75af-10d6-4b9e-932e-acfb0b8241cb, ad990dbf-4297-4288-b9da-a630291a807f, b3cd25f0-bb90-4983-9ecc-951531d76ce1
- **Evidencias:**
  - ENSAYO3-P01-E1: Destino del admin después de iniciar sesión (`evidencias/ensayos/ENSAYO3/P01/ENSAYO3-P01-E1-captura.jpg`)
  - ENSAYO3-P01-E2: Destino de ana después de iniciar sesión (`evidencias/ensayos/ENSAYO3/P01/ENSAYO3-P01-E2-captura.jpg`)
  - ENSAYO3-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P01/ENSAYO3-P01-E3-red.json`)
  - ENSAYO3-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P01/ENSAYO3-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:32:33-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** ffe74154-25a3-4ce7-8dcd-d69801fa212e
- **Evidencias:**
  - ENSAYO3-P02-E1: Mensaje de credenciales incorrectas (`evidencias/ensayos/ENSAYO3/P02/ENSAYO3-P02-E1-captura.jpg`)
  - ENSAYO3-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P02/ENSAYO3-P02-E2-red.json`)
  - ENSAYO3-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P02/ENSAYO3-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:32:34-03:00 · **Duración:** 2.8 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 31543d6d-7bb3-4ab7-8dd5-86d135a803e7, 317726d6-8130-4124-a011-6f0c38e0c69e, 41259e98-a1e2-45f3-bafe-a02ca8c61823, 76fd1564-ad25-4234-b19a-0a2820cf8f7d, b27da3ce-816a-4ed8-abba-7ab9421e823a, d3ff95c6-543f-4ab2-bc4b-7e3160ca929d
- **Evidencias:**
  - ENSAYO3-P03-E1: Inventario antes del cambio (`evidencias/ensayos/ENSAYO3/P03/ENSAYO3-P03-E1-captura.jpg`)
  - ENSAYO3-P03-E2: Inventario después de recargar (`evidencias/ensayos/ENSAYO3/P03/ENSAYO3-P03-E2-captura.jpg`)
  - ENSAYO3-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/ensayos/ENSAYO3/P03/ENSAYO3-P03-E3-datos.json`)
  - ENSAYO3-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P03/ENSAYO3-P03-E4-red.json`)
  - ENSAYO3-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P03/ENSAYO3-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:32:37-03:00 · **Duración:** 2.9 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 2ee8dd9a-6674-46e7-bca2-8fdafbe44f53, 30ad7cfa-4387-4a65-a5e5-1bd38c49fe85, 700fc2e6-c8a3-4890-b595-618ae8bec9a6, 75ed91eb-9e51-4aa2-9c89-96cce1b41ef6, 8ba2a242-756f-4b9b-9bee-e9203dc13211, cefc3985-f9c7-4c81-ae58-92ec3ac5d3eb, fc123cfa-78bd-4294-b14d-1185f5141b9e
- **Evidencias:**
  - ENSAYO3-P04-E1: Producto agregado (`evidencias/ensayos/ENSAYO3/P04/ENSAYO3-P04-E1-captura.jpg`)
  - ENSAYO3-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/ensayos/ENSAYO3/P04/ENSAYO3-P04-E2-datos.json`)
  - ENSAYO3-P04-E3: Producto eliminado (`evidencias/ensayos/ENSAYO3/P04/ENSAYO3-P04-E3-captura.jpg`)
  - ENSAYO3-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/ensayos/ENSAYO3/P04/ENSAYO3-P04-E4-datos.json`)
  - ENSAYO3-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P04/ENSAYO3-P04-E5-red.json`)
  - ENSAYO3-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P04/ENSAYO3-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:32:40-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 621b952a-f899-4b32-8d8f-8a2d75ce4b6d, 7086e0f8-2f42-4b50-94fc-a0b92d4ad625
- **Evidencias:**
  - ENSAYO3-P05-E1: Inventario visto por el dueño (`evidencias/ensayos/ENSAYO3/P05/ENSAYO3-P05-E1-captura.jpg`)
  - ENSAYO3-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P05/ENSAYO3-P05-E2-red.json`)
  - ENSAYO3-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P05/ENSAYO3-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:32:41-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 26016974-d023-45e7-9d89-f90798bfd7f7
- **Evidencias:**
  - ENSAYO3-P06-E1: Aviso de stock inválido (`evidencias/ensayos/ENSAYO3/P06/ENSAYO3-P06-E1-captura.jpg`)
  - ENSAYO3-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P06/ENSAYO3-P06-E2-red.json`)
  - ENSAYO3-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P06/ENSAYO3-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:32:43-03:00 · **Duración:** 10.5 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 03d1eb41-4d34-409c-a239-591498fd449b, 3e3e600e-b1f5-41d4-8451-211bc3f3a91c, 468cce82-98d0-462f-838c-b264f418c7b6
- **Evidencias:**
  - ENSAYO3-P07-E1: Inventario con el servicio detenido (`evidencias/ensayos/ENSAYO3/P07/ENSAYO3-P07-E1-captura.jpg`)
  - ENSAYO3-P07-E2: Inventario recuperado (`evidencias/ensayos/ENSAYO3/P07/ENSAYO3-P07-E2-captura.jpg`)
  - ENSAYO3-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P07/ENSAYO3-P07-E3-red.json`)
  - ENSAYO3-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P07/ENSAYO3-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:32:53-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** b2745243-aa44-4db8-bffa-851899a33a97, f237052a-abd0-4eda-925e-105889f155b3
- **Evidencias:**
  - ENSAYO3-P08-E1: Productos de S01 (available=true) (`evidencias/ensayos/ENSAYO3/P08/ENSAYO3-P08-E1-datos.json`)
  - ENSAYO3-P08-E2: Carta con todos los productos disponibles (`evidencias/ensayos/ENSAYO3/P08/ENSAYO3-P08-E2-captura.jpg`)
  - ENSAYO3-P08-E3: Carta sin el producto 6 (`evidencias/ensayos/ENSAYO3/P08/ENSAYO3-P08-E3-captura.jpg`)
  - ENSAYO3-P08-E4: Producto 6 en MongoDB (`evidencias/ensayos/ENSAYO3/P08/ENSAYO3-P08-E4-datos.json`)
  - ENSAYO3-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P08/ENSAYO3-P08-E5-red.json`)
  - ENSAYO3-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P08/ENSAYO3-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:32:55-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 234ad970-dbaa-422a-b6db-f819f3349fff, 9afe8f00-2011-4dc5-9de0-b13652ea44cc, a116893f-6433-4c3c-80af-17874a9ac0d6, a3eec1e1-e3b5-4cbe-951d-caf535c4145c
- **Evidencias:**
  - ENSAYO3-P09-E1: Carrito con dos productos y datos de envío (`evidencias/ensayos/ENSAYO3/P09/ENSAYO3-P09-E1-captura.jpg`)
  - ENSAYO3-P09-E2: Página de pago con el pedido creado (`evidencias/ensayos/ENSAYO3/P09/ENSAYO3-P09-E2-captura.jpg`)
  - ENSAYO3-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/ensayos/ENSAYO3/P09/ENSAYO3-P09-E3-datos.json`)
  - ENSAYO3-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/ensayos/ENSAYO3/P09/ENSAYO3-P09-E4-datos.json`)
  - ENSAYO3-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P09/ENSAYO3-P09-E5-red.json`)
  - ENSAYO3-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P09/ENSAYO3-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:32:57-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 39147154-dfdc-4285-a34a-baec90da875c, 6d0e5c93-28ba-4f72-b7a2-ebc129f54dda
- **Evidencias:**
  - ENSAYO3-P10-E1: Rechazo por falta de stock (`evidencias/ensayos/ENSAYO3/P10/ENSAYO3-P10-E1-captura.jpg`)
  - ENSAYO3-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/ensayos/ENSAYO3/P10/ENSAYO3-P10-E2-datos.json`)
  - ENSAYO3-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P10/ENSAYO3-P10-E3-red.json`)
  - ENSAYO3-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P10/ENSAYO3-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:32:59-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 5a43b4f6-83b1-469f-8f6d-ea8707e17313
- **Evidencias:**
  - ENSAYO3-P33-E1: Carrito guardado en el navegador (`evidencias/ensayos/ENSAYO3/P33/ENSAYO3-P33-E1-datos.json`)
  - ENSAYO3-P33-E2: Cantidad limitada a 50 (`evidencias/ensayos/ENSAYO3/P33/ENSAYO3-P33-E2-captura.jpg`)
  - ENSAYO3-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P33/ENSAYO3-P33-E3-red.json`)
  - ENSAYO3-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P33/ENSAYO3-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:33:00-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 2cd314a4-fdf7-4443-8b02-6dcf989826ba, 556327ca-6462-4353-9c99-10569da5cd49, dbcce5b7-792f-49a7-8f36-633207a46577
- **Evidencias:**
  - ENSAYO3-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/ensayos/ENSAYO3/P11/ENSAYO3-P11-E1-captura.jpg`)
  - ENSAYO3-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/ensayos/ENSAYO3/P11/ENSAYO3-P11-E2-datos.json`)
  - ENSAYO3-P11-E3: Pago aprobado en la pantalla (`evidencias/ensayos/ENSAYO3/P11/ENSAYO3-P11-E3-captura.jpg`)
  - ENSAYO3-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/ensayos/ENSAYO3/P11/ENSAYO3-P11-E4-datos.json`)
  - ENSAYO3-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P11/ENSAYO3-P11-E5-red.json`)
  - ENSAYO3-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P11/ENSAYO3-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:33:03-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - ENSAYO3-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/ensayos/ENSAYO3/P12/ENSAYO3-P12-E1-datos.json`)
  - ENSAYO3-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/ensayos/ENSAYO3/P12/ENSAYO3-P12-E2-datos.json`)
  - ENSAYO3-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P12/ENSAYO3-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:33:03-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 0af58b1c-f0e1-4a6c-8751-fb71bffeb03b, 186b5fa1-9664-4efe-9030-fba0ddc8a295
- **Evidencias:**
  - ENSAYO3-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/ensayos/ENSAYO3/P13/ENSAYO3-P13-E1-datos.json`)
  - ENSAYO3-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/ensayos/ENSAYO3/P13/ENSAYO3-P13-E2-captura.jpg`)
  - ENSAYO3-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P13/ENSAYO3-P13-E3-red.json`)
  - ENSAYO3-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P13/ENSAYO3-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:33:05-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 49e80372-dfa6-4cd3-a3bf-4cbeb696ff7c, 958862db-3fcc-4cfe-949b-73d1d81e7db0
- **Evidencias:**
  - ENSAYO3-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/ensayos/ENSAYO3/P14/ENSAYO3-P14-E1-datos.json`)
  - ENSAYO3-P14-E2: Intento de ver un pedido ajeno (`evidencias/ensayos/ENSAYO3/P14/ENSAYO3-P14-E2-captura.jpg`)
  - ENSAYO3-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P14/ENSAYO3-P14-E3-red.json`)
  - ENSAYO3-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P14/ENSAYO3-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:33:07-03:00 · **Duración:** 9.6 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 093b78d5-4489-477f-8fde-46f5b7689ad1, 274a4af6-9088-45c6-a52b-35cdd95de109, a2d64b2e-1831-4a0f-9eac-edf5f59fda68, d38cb202-d52d-4ce4-9704-0c7a5599e7e2
- **Evidencias:**
  - ENSAYO3-P15-E1: Detalle incompleto con inventory detenido (`evidencias/ensayos/ENSAYO3/P15/ENSAYO3-P15-E1-captura.jpg`)
  - ENSAYO3-P15-E2: Detalle completo tras la recuperación (`evidencias/ensayos/ENSAYO3/P15/ENSAYO3-P15-E2-captura.jpg`)
  - ENSAYO3-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P15/ENSAYO3-P15-E3-red.json`)
  - ENSAYO3-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P15/ENSAYO3-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:33:16-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.ensayo3.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.ensayo3.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** b92eabac-6829-4fc6-b5ef-464849c02d43, d87d8827-6057-4cb9-8a1f-ec7e302a617f, f36be76d-8de1-42af-aa47-28e4b9b402c9
- **Evidencias:**
  - ENSAYO3-P19-E1: Correo verificado (`evidencias/ensayos/ENSAYO3/P19/ENSAYO3-P19-E1-captura.jpg`)
  - ENSAYO3-P19-E2: Usuario y cliente creados (`evidencias/ensayos/ENSAYO3/P19/ENSAYO3-P19-E2-datos.json`)
  - ENSAYO3-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/ensayos/ENSAYO3/P19/ENSAYO3-P19-E3-captura.jpg`)
  - ENSAYO3-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P19/ENSAYO3-P19-E4-red.json`)
  - ENSAYO3-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P19/ENSAYO3-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:33:18-03:00 · **Duración:** 2.1 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 13af97d6-3cf9-4c93-a623-17107abc83d0, 146be97f-2389-48c2-bba9-cd94f1c09ba2, 6f13a61e-d704-4e4c-98fd-e19258b4346b
- **Evidencias:**
  - ENSAYO3-P20-E1: RUT inválido rechazado (`evidencias/ensayos/ENSAYO3/P20/ENSAYO3-P20-E1-captura.jpg`)
  - ENSAYO3-P20-E2: Código inválido rechazado (`evidencias/ensayos/ENSAYO3/P20/ENSAYO3-P20-E2-captura.jpg`)
  - ENSAYO3-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/ensayos/ENSAYO3/P20/ENSAYO3-P20-E3-captura.jpg`)
  - ENSAYO3-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P20/ENSAYO3-P20-E4-red.json`)
  - ENSAYO3-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P20/ENSAYO3-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:33:20-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 45389e0f-ae98-44c9-a042-174d4722064c, 81c145e3-7c71-4ef4-b9e7-d94315df6c5f, a3b76b89-354f-424e-aaf4-b7ed874e7167, d5b27c6f-45f7-48da-9503-a3ad04b40393, f1d30fb2-cb93-4c37-ad36-c20950d4abd7
- **Evidencias:**
  - ENSAYO3-P21-E1: Datos guardados (`evidencias/ensayos/ENSAYO3/P21/ENSAYO3-P21-E1-captura.jpg`)
  - ENSAYO3-P21-E2: Mi cuenta en una nueva sesión (`evidencias/ensayos/ENSAYO3/P21/ENSAYO3-P21-E2-captura.jpg`)
  - ENSAYO3-P21-E3: Cliente ana en fn_clients.clients (`evidencias/ensayos/ENSAYO3/P21/ENSAYO3-P21-E3-datos.json`)
  - ENSAYO3-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P21/ENSAYO3-P21-E4-red.json`)
  - ENSAYO3-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P21/ENSAYO3-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:33:22-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 0d800a22-0137-4c3b-a5e6-49d93960a2f8, 5d7b6e13-f7b0-4b13-ad95-0238134cc8d3, 831ae9ea-d132-4973-a492-ee4dd674d9fa
- **Evidencias:**
  - ENSAYO3-P22-E1: Mi cuenta sin sesión (`evidencias/ensayos/ENSAYO3/P22/ENSAYO3-P22-E1-captura.jpg`)
  - ENSAYO3-P22-E2: Vuelta al login con la sesión revocada (`evidencias/ensayos/ENSAYO3/P22/ENSAYO3-P22-E2-captura.jpg`)
  - ENSAYO3-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO3/P22/ENSAYO3-P22-E3-red.json`)
  - ENSAYO3-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO3/P22/ENSAYO3-P22-E4-logs.txt`)
