# Registro de la ejecución RUN17

| Campo | Valor |
|---|---|
| Ejecución | RUN17 |
| Fecha y hora de inicio | 2026-11-28T14:57:24-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.6 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-28T14:58:22-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:57:24-03:00 · **Duración:** 2.3 s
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
- **Identificadores de correlación del frontend:** 0a0d0abe-1574-498a-bbff-0c752efcf891, 57df355e-9c2d-4a77-a0f7-7e439c359040, 72354fe0-46a7-4a0b-96f7-7c308bf3b9a7, af65dca4-0de1-4b6a-9e7e-682f181dccc7
- **Evidencias:**
  - RUN17-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.6/RUN17/P01/RUN17-P01-E1-captura.jpg`)
  - RUN17-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.6/RUN17/P01/RUN17-P01-E2-captura.jpg`)
  - RUN17-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P01/RUN17-P01-E3-red.json`)
  - RUN17-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P01/RUN17-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:57:26-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 4ea710ae-1013-45f2-8abe-3f6df26790c4
- **Evidencias:**
  - RUN17-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.6/RUN17/P02/RUN17-P02-E1-captura.jpg`)
  - RUN17-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P02/RUN17-P02-E2-red.json`)
  - RUN17-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P02/RUN17-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:57:27-03:00 · **Duración:** 6.0 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 1fd85ad3-e3c6-4a4c-93c4-758e01ec7e6a, 8285d831-2cfc-4b2a-9f87-3876d1b00ce3, 8c7dd220-884f-4277-86a7-620522975cbf, 8dc1a533-ded1-44dd-bf4a-69b6eb0ce1db, 96b5f4b2-2d78-4a21-976a-f24c3a4370e0, a94cb660-ee9c-4316-a79a-6275fbaa795f
- **Evidencias:**
  - RUN17-P03-E1: Inventario antes del cambio (`evidencias/v2.6/RUN17/P03/RUN17-P03-E1-captura.jpg`)
  - RUN17-P03-E2: Inventario después de recargar (`evidencias/v2.6/RUN17/P03/RUN17-P03-E2-captura.jpg`)
  - RUN17-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.6/RUN17/P03/RUN17-P03-E3-datos.json`)
  - RUN17-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P03/RUN17-P03-E4-red.json`)
  - RUN17-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P03/RUN17-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:57:33-03:00 · **Duración:** 3.1 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 1052ea88-97b3-459a-a67e-e3536235abe0, 4dafacd5-2f54-4b30-a8ea-eda3642a3d6f, 730509d6-a3bd-4777-b7fe-aed196324895, a276f05f-9bf0-4961-8f70-d07e9469552c, b05491d5-96dd-472b-abf7-386624ab836f, b632eb54-5b5e-43a1-8307-056557d980c4, b8f94ebd-4bbf-4fce-b02e-fae112652236
- **Evidencias:**
  - RUN17-P04-E1: Producto agregado (`evidencias/v2.6/RUN17/P04/RUN17-P04-E1-captura.jpg`)
  - RUN17-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.6/RUN17/P04/RUN17-P04-E2-datos.json`)
  - RUN17-P04-E3: Producto eliminado (`evidencias/v2.6/RUN17/P04/RUN17-P04-E3-captura.jpg`)
  - RUN17-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.6/RUN17/P04/RUN17-P04-E4-datos.json`)
  - RUN17-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P04/RUN17-P04-E5-red.json`)
  - RUN17-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P04/RUN17-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:57:36-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 2329afeb-c1a8-43ea-a3fe-0d76e6579eb9, 3cb243f6-f135-4fa7-87c0-53d5b20e307f
- **Evidencias:**
  - RUN17-P05-E1: Inventario visto por el dueño (`evidencias/v2.6/RUN17/P05/RUN17-P05-E1-captura.jpg`)
  - RUN17-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P05/RUN17-P05-E2-red.json`)
  - RUN17-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P05/RUN17-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:57:37-03:00 · **Duración:** 2.6 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** e05ac4c6-61e9-4117-94d8-488bde9a645f
- **Evidencias:**
  - RUN17-P06-E1: Aviso de stock inválido (`evidencias/v2.6/RUN17/P06/RUN17-P06-E1-captura.jpg`)
  - RUN17-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P06/RUN17-P06-E2-red.json`)
  - RUN17-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P06/RUN17-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:57:40-03:00 · **Duración:** 10.6 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 0bcc951d-5127-4f77-b8ff-2c9734270ce5, 3b784b18-e491-457d-9708-ed48d10a68d1, d37562d7-caa2-4903-b3c2-fa0473ad4df9
- **Evidencias:**
  - RUN17-P07-E1: Inventario con el servicio detenido (`evidencias/v2.6/RUN17/P07/RUN17-P07-E1-captura.jpg`)
  - RUN17-P07-E2: Inventario recuperado (`evidencias/v2.6/RUN17/P07/RUN17-P07-E2-captura.jpg`)
  - RUN17-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P07/RUN17-P07-E3-red.json`)
  - RUN17-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P07/RUN17-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-28T14:57:51-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** c3abfc5e-1402-4634-8a73-794ae7af9a63, cb225b00-b52f-4648-b991-caba2b01aec8
- **Evidencias:**
  - RUN17-P08-E1: Productos de S01 (available=true) (`evidencias/v2.6/RUN17/P08/RUN17-P08-E1-datos.json`)
  - RUN17-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.6/RUN17/P08/RUN17-P08-E2-captura.jpg`)
  - RUN17-P08-E3: Carta sin el producto 6 (`evidencias/v2.6/RUN17/P08/RUN17-P08-E3-captura.jpg`)
  - RUN17-P08-E4: Producto 6 en MongoDB (`evidencias/v2.6/RUN17/P08/RUN17-P08-E4-datos.json`)
  - RUN17-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P08/RUN17-P08-E5-red.json`)
  - RUN17-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P08/RUN17-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:57:53-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 272a830b-1e70-4422-81b0-659714be88ed, 3ecf78f2-371f-4fac-8dc1-276cf9813b22, 44ffd54e-a3fe-4260-bbcc-ae29c9e434d9, b2e50521-01ca-4949-a630-bc3fbda39ee0
- **Evidencias:**
  - RUN17-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.6/RUN17/P09/RUN17-P09-E1-captura.jpg`)
  - RUN17-P09-E2: Página de pago con el pedido creado (`evidencias/v2.6/RUN17/P09/RUN17-P09-E2-captura.jpg`)
  - RUN17-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.6/RUN17/P09/RUN17-P09-E3-datos.json`)
  - RUN17-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.6/RUN17/P09/RUN17-P09-E4-datos.json`)
  - RUN17-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P09/RUN17-P09-E5-red.json`)
  - RUN17-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P09/RUN17-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:57:55-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 3ebe7df2-e8d2-45f6-a325-dc13b18c22fc, f7160126-1656-4d0d-9033-d74e1f4f349e
- **Evidencias:**
  - RUN17-P10-E1: Rechazo por falta de stock (`evidencias/v2.6/RUN17/P10/RUN17-P10-E1-captura.jpg`)
  - RUN17-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.6/RUN17/P10/RUN17-P10-E2-datos.json`)
  - RUN17-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P10/RUN17-P10-E3-red.json`)
  - RUN17-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P10/RUN17-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:57:57-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** eeb0d75a-65c0-4009-a61d-bf9e8773e93c
- **Evidencias:**
  - RUN17-P33-E1: Carrito guardado en el navegador (`evidencias/v2.6/RUN17/P33/RUN17-P33-E1-datos.json`)
  - RUN17-P33-E2: Cantidad limitada a 50 (`evidencias/v2.6/RUN17/P33/RUN17-P33-E2-captura.jpg`)
  - RUN17-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P33/RUN17-P33-E3-red.json`)
  - RUN17-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P33/RUN17-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:57:57-03:00 · **Duración:** 3.3 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 4dc84c7d-153a-4aa6-bc71-b17dfb4532fe, 5df36b60-ad11-4666-a224-3b96270eee15, f3dfd919-4e2a-4f3c-b853-4203d46e864c
- **Evidencias:**
  - RUN17-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.6/RUN17/P11/RUN17-P11-E1-captura.jpg`)
  - RUN17-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.6/RUN17/P11/RUN17-P11-E2-datos.json`)
  - RUN17-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.6/RUN17/P11/RUN17-P11-E3-captura.jpg`)
  - RUN17-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.6/RUN17/P11/RUN17-P11-E4-datos.json`)
  - RUN17-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P11/RUN17-P11-E5-red.json`)
  - RUN17-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P11/RUN17-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:58:01-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN17-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.6/RUN17/P12/RUN17-P12-E1-datos.json`)
  - RUN17-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.6/RUN17/P12/RUN17-P12-E2-datos.json`)
  - RUN17-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P12/RUN17-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:58:02-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 09b6f854-588c-41cb-b4a3-6133ebf7c2e6, 25b7c220-3110-4cbf-9413-b86a48ac870a
- **Evidencias:**
  - RUN17-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.6/RUN17/P13/RUN17-P13-E1-datos.json`)
  - RUN17-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.6/RUN17/P13/RUN17-P13-E2-captura.jpg`)
  - RUN17-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P13/RUN17-P13-E3-red.json`)
  - RUN17-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P13/RUN17-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:58:03-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 02321c17-1708-405d-b2fa-0d87d2158e88, bd73d3dc-bcea-4724-b156-f7a737dc84f3
- **Evidencias:**
  - RUN17-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.6/RUN17/P14/RUN17-P14-E1-datos.json`)
  - RUN17-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.6/RUN17/P14/RUN17-P14-E2-captura.jpg`)
  - RUN17-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P14/RUN17-P14-E3-red.json`)
  - RUN17-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P14/RUN17-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:58:05-03:00 · **Duración:** 10.1 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 057ca4f5-39af-4153-b0fa-851e274dd2b7, 28b9d510-ee1c-4f23-a7a3-0f99b79294c8, 512086bc-c5f6-4cf5-be72-1e72a7e17727, 72c12a45-3428-4798-b84e-deacc844712e
- **Evidencias:**
  - RUN17-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.6/RUN17/P15/RUN17-P15-E1-captura.jpg`)
  - RUN17-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.6/RUN17/P15/RUN17-P15-E2-captura.jpg`)
  - RUN17-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P15/RUN17-P15-E3-red.json`)
  - RUN17-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P15/RUN17-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:58:15-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run17.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run17.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 29bf86a1-d307-41a4-8bc0-f4662600fbea, 544b0f30-429b-4eee-8e3e-749483fa97d3, f8d683cb-5aa8-45e1-a6c7-b6cfe83b73e8
- **Evidencias:**
  - RUN17-P19-E1: Correo verificado (`evidencias/v2.6/RUN17/P19/RUN17-P19-E1-captura.jpg`)
  - RUN17-P19-E2: Usuario y cliente creados (`evidencias/v2.6/RUN17/P19/RUN17-P19-E2-datos.json`)
  - RUN17-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.6/RUN17/P19/RUN17-P19-E3-captura.jpg`)
  - RUN17-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P19/RUN17-P19-E4-red.json`)
  - RUN17-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P19/RUN17-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:58:17-03:00 · **Duración:** 2.2 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 01a3188a-d7e3-40d6-afb9-d331f62213d9, 73195a31-93b2-442a-b839-4f5621e7ca36, 811b042a-7d17-4f6c-b9a4-08b3a089ecf4
- **Evidencias:**
  - RUN17-P20-E1: RUT inválido rechazado (`evidencias/v2.6/RUN17/P20/RUN17-P20-E1-captura.jpg`)
  - RUN17-P20-E2: Código inválido rechazado (`evidencias/v2.6/RUN17/P20/RUN17-P20-E2-captura.jpg`)
  - RUN17-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.6/RUN17/P20/RUN17-P20-E3-captura.jpg`)
  - RUN17-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P20/RUN17-P20-E4-red.json`)
  - RUN17-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P20/RUN17-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:58:19-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 261ea48f-96eb-43ec-aa7f-de38ed2b8dd1, 3b8106d5-0855-4f52-a9b3-b2b1420e611b, 58bbf1e2-a7b4-4828-9b79-3304b2e2839d, 6151d8d1-654e-467f-ad3d-245cefc8d526, a884a632-eed8-4d74-98bd-08e7048cceb8
- **Evidencias:**
  - RUN17-P21-E1: Datos guardados (`evidencias/v2.6/RUN17/P21/RUN17-P21-E1-captura.jpg`)
  - RUN17-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.6/RUN17/P21/RUN17-P21-E2-captura.jpg`)
  - RUN17-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.6/RUN17/P21/RUN17-P21-E3-datos.json`)
  - RUN17-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P21/RUN17-P21-E4-red.json`)
  - RUN17-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P21/RUN17-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:58:21-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 1ad16820-1709-4d88-9f52-a12fccb29fe4, f093b04e-8ee0-41e4-a327-7bc40bcd59a4, ffe96947-b800-40f7-8112-289a76c83357
- **Evidencias:**
  - RUN17-P22-E1: Mi cuenta sin sesión (`evidencias/v2.6/RUN17/P22/RUN17-P22-E1-captura.jpg`)
  - RUN17-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.6/RUN17/P22/RUN17-P22-E2-captura.jpg`)
  - RUN17-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN17/P22/RUN17-P22-E3-red.json`)
  - RUN17-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN17/P22/RUN17-P22-E4-logs.txt`)
