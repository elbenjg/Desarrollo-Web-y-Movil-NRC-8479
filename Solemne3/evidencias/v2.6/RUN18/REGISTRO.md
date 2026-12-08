# Registro de la ejecución RUN18

| Campo | Valor |
|---|---|
| Ejecución | RUN18 |
| Fecha y hora de inicio | 2026-11-28T14:58:38-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.6 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-28T14:59:35-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:58:38-03:00 · **Duración:** 2.1 s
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
- **Identificadores de correlación del frontend:** 66faf276-0d08-4f6c-9f81-657f72759c5f, 79a55537-bf5c-4065-adb3-2befc999d9b0, 9249bd78-f247-427f-89b1-9cd77cb6f316, d14230b1-a20c-40dd-9950-36c82c7bc7b8
- **Evidencias:**
  - RUN18-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.6/RUN18/P01/RUN18-P01-E1-captura.jpg`)
  - RUN18-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.6/RUN18/P01/RUN18-P01-E2-captura.jpg`)
  - RUN18-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P01/RUN18-P01-E3-red.json`)
  - RUN18-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P01/RUN18-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:58:40-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** c0957235-cf77-454d-ad1c-030f51d3a193
- **Evidencias:**
  - RUN18-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.6/RUN18/P02/RUN18-P02-E1-captura.jpg`)
  - RUN18-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P02/RUN18-P02-E2-red.json`)
  - RUN18-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P02/RUN18-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:58:41-03:00 · **Duración:** 6.0 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 018726b4-fd71-49ff-8111-4b1f06417d79, 10e0713f-acd0-4afd-932f-f56eed01867c, 73b8bfbb-6d57-4edb-9bc7-34752777e5da, 87c2bd38-ba97-4e5d-a1b5-8033d562c30a, 87d463e0-22c3-4c7a-a78e-775584cbddf8, a22b1fb3-eb91-4fac-9ee7-4610142b7485
- **Evidencias:**
  - RUN18-P03-E1: Inventario antes del cambio (`evidencias/v2.6/RUN18/P03/RUN18-P03-E1-captura.jpg`)
  - RUN18-P03-E2: Inventario después de recargar (`evidencias/v2.6/RUN18/P03/RUN18-P03-E2-captura.jpg`)
  - RUN18-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.6/RUN18/P03/RUN18-P03-E3-datos.json`)
  - RUN18-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P03/RUN18-P03-E4-red.json`)
  - RUN18-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P03/RUN18-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:58:47-03:00 · **Duración:** 3.1 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 2ffe252d-9d55-4888-9662-f8dbc39928ef, 62145c49-5a6e-440c-bcce-3f57f7d7c57f, a3381821-e3f0-4374-ab11-4ad90180852f, a584dca2-0363-4439-8d44-91bec0add49e, d2082568-afff-4ec1-a0db-5bda56d01859, e9a2725d-91b0-452e-a166-d21e1f45763e, fdb77950-4582-42a5-9dcf-3a9af5412ff3
- **Evidencias:**
  - RUN18-P04-E1: Producto agregado (`evidencias/v2.6/RUN18/P04/RUN18-P04-E1-captura.jpg`)
  - RUN18-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.6/RUN18/P04/RUN18-P04-E2-datos.json`)
  - RUN18-P04-E3: Producto eliminado (`evidencias/v2.6/RUN18/P04/RUN18-P04-E3-captura.jpg`)
  - RUN18-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.6/RUN18/P04/RUN18-P04-E4-datos.json`)
  - RUN18-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P04/RUN18-P04-E5-red.json`)
  - RUN18-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P04/RUN18-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:58:50-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 72f0eb22-50f2-4c1b-879b-062b967b5727, 932e2de9-5901-48b3-a518-76fbf108135c
- **Evidencias:**
  - RUN18-P05-E1: Inventario visto por el dueño (`evidencias/v2.6/RUN18/P05/RUN18-P05-E1-captura.jpg`)
  - RUN18-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P05/RUN18-P05-E2-red.json`)
  - RUN18-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P05/RUN18-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:58:52-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 27abfb40-7213-4f01-9b41-7dd02c1b4283
- **Evidencias:**
  - RUN18-P06-E1: Aviso de stock inválido (`evidencias/v2.6/RUN18/P06/RUN18-P06-E1-captura.jpg`)
  - RUN18-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P06/RUN18-P06-E2-red.json`)
  - RUN18-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P06/RUN18-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:58:53-03:00 · **Duración:** 10.6 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 48404384-8186-4671-a3a5-8f21889d5e3c, 8a70887b-5b59-47fd-b964-fdde6e4429bf, eaebc572-6c74-4584-a927-9d940e512e81
- **Evidencias:**
  - RUN18-P07-E1: Inventario con el servicio detenido (`evidencias/v2.6/RUN18/P07/RUN18-P07-E1-captura.jpg`)
  - RUN18-P07-E2: Inventario recuperado (`evidencias/v2.6/RUN18/P07/RUN18-P07-E2-captura.jpg`)
  - RUN18-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P07/RUN18-P07-E3-red.json`)
  - RUN18-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P07/RUN18-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-28T14:59:03-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** a79c13dc-783e-453e-90c0-e4b0de119935, f7293ac9-b518-491c-b688-305a46c590f8
- **Evidencias:**
  - RUN18-P08-E1: Productos de S01 (available=true) (`evidencias/v2.6/RUN18/P08/RUN18-P08-E1-datos.json`)
  - RUN18-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.6/RUN18/P08/RUN18-P08-E2-captura.jpg`)
  - RUN18-P08-E3: Carta sin el producto 6 (`evidencias/v2.6/RUN18/P08/RUN18-P08-E3-captura.jpg`)
  - RUN18-P08-E4: Producto 6 en MongoDB (`evidencias/v2.6/RUN18/P08/RUN18-P08-E4-datos.json`)
  - RUN18-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P08/RUN18-P08-E5-red.json`)
  - RUN18-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P08/RUN18-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:59:06-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 2b1b08d1-59de-4c41-9a6c-6ca647900a8b, 31e7d65a-4545-48f2-bf59-6bcb8cfb71d7, 718ce87e-f6b9-4f33-a7b8-38d6201bdb06, d36a83de-aae7-4708-8c07-96f4b8e6b6aa
- **Evidencias:**
  - RUN18-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.6/RUN18/P09/RUN18-P09-E1-captura.jpg`)
  - RUN18-P09-E2: Página de pago con el pedido creado (`evidencias/v2.6/RUN18/P09/RUN18-P09-E2-captura.jpg`)
  - RUN18-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.6/RUN18/P09/RUN18-P09-E3-datos.json`)
  - RUN18-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.6/RUN18/P09/RUN18-P09-E4-datos.json`)
  - RUN18-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P09/RUN18-P09-E5-red.json`)
  - RUN18-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P09/RUN18-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:59:08-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 0c42664f-2026-4af3-b470-51c216020def, 7524e3dd-4aa0-4ee1-9cd7-56df84c6e99a
- **Evidencias:**
  - RUN18-P10-E1: Rechazo por falta de stock (`evidencias/v2.6/RUN18/P10/RUN18-P10-E1-captura.jpg`)
  - RUN18-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.6/RUN18/P10/RUN18-P10-E2-datos.json`)
  - RUN18-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P10/RUN18-P10-E3-red.json`)
  - RUN18-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P10/RUN18-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:59:10-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 94ea4dd8-8728-4b68-acf2-b8c3ddcee2bf
- **Evidencias:**
  - RUN18-P33-E1: Carrito guardado en el navegador (`evidencias/v2.6/RUN18/P33/RUN18-P33-E1-datos.json`)
  - RUN18-P33-E2: Cantidad limitada a 50 (`evidencias/v2.6/RUN18/P33/RUN18-P33-E2-captura.jpg`)
  - RUN18-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P33/RUN18-P33-E3-red.json`)
  - RUN18-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P33/RUN18-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:59:11-03:00 · **Duración:** 3.3 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 0c43abc3-9238-4ecd-b6f2-41134d73c212, 5337f7e5-6276-4955-96e7-79be42a8cdee, f89f6d16-fd34-4206-8c01-79979030688f
- **Evidencias:**
  - RUN18-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.6/RUN18/P11/RUN18-P11-E1-captura.jpg`)
  - RUN18-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.6/RUN18/P11/RUN18-P11-E2-datos.json`)
  - RUN18-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.6/RUN18/P11/RUN18-P11-E3-captura.jpg`)
  - RUN18-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.6/RUN18/P11/RUN18-P11-E4-datos.json`)
  - RUN18-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P11/RUN18-P11-E5-red.json`)
  - RUN18-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P11/RUN18-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:59:14-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN18-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.6/RUN18/P12/RUN18-P12-E1-datos.json`)
  - RUN18-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.6/RUN18/P12/RUN18-P12-E2-datos.json`)
  - RUN18-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P12/RUN18-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:59:15-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 311adce5-c2b3-4cd0-933d-52a510dfc6ec, c74eb5e5-e473-407d-96cd-010fea85cc25
- **Evidencias:**
  - RUN18-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.6/RUN18/P13/RUN18-P13-E1-datos.json`)
  - RUN18-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.6/RUN18/P13/RUN18-P13-E2-captura.jpg`)
  - RUN18-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P13/RUN18-P13-E3-red.json`)
  - RUN18-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P13/RUN18-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:59:16-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 00e66e05-b52b-40a9-a169-f2abb24b43b4, 0db2b630-412c-4940-b514-74e0242ce311
- **Evidencias:**
  - RUN18-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.6/RUN18/P14/RUN18-P14-E1-datos.json`)
  - RUN18-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.6/RUN18/P14/RUN18-P14-E2-captura.jpg`)
  - RUN18-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P14/RUN18-P14-E3-red.json`)
  - RUN18-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P14/RUN18-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:59:18-03:00 · **Duración:** 10.1 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 0b4ff362-23dc-461f-bb5e-e630380a48a8, 258ab9c1-a657-4bac-b818-9fe4463e5db4, 9145b114-8942-409a-9caf-e417b840e8b1, bcb9bca1-13ea-45f5-895e-83953fb15e0e
- **Evidencias:**
  - RUN18-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.6/RUN18/P15/RUN18-P15-E1-captura.jpg`)
  - RUN18-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.6/RUN18/P15/RUN18-P15-E2-captura.jpg`)
  - RUN18-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P15/RUN18-P15-E3-red.json`)
  - RUN18-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P15/RUN18-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:59:28-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run18.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run18.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 53358e6e-84ee-460f-ac5e-ab5e27b7dd96, 9b8db071-0bd3-4ea3-82a9-f9e59d93cd6b, c596050e-f7c6-4878-93fc-3e3756db0e78
- **Evidencias:**
  - RUN18-P19-E1: Correo verificado (`evidencias/v2.6/RUN18/P19/RUN18-P19-E1-captura.jpg`)
  - RUN18-P19-E2: Usuario y cliente creados (`evidencias/v2.6/RUN18/P19/RUN18-P19-E2-datos.json`)
  - RUN18-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.6/RUN18/P19/RUN18-P19-E3-captura.jpg`)
  - RUN18-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P19/RUN18-P19-E4-red.json`)
  - RUN18-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P19/RUN18-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:59:30-03:00 · **Duración:** 2.2 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 87357b92-80f5-4213-9d54-3c9c34b3fd1f, e2821cb5-4cd3-451e-aa40-7093b988f6bb, fdb79633-8ff4-4ceb-9dd9-72fffeaf2530
- **Evidencias:**
  - RUN18-P20-E1: RUT inválido rechazado (`evidencias/v2.6/RUN18/P20/RUN18-P20-E1-captura.jpg`)
  - RUN18-P20-E2: Código inválido rechazado (`evidencias/v2.6/RUN18/P20/RUN18-P20-E2-captura.jpg`)
  - RUN18-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.6/RUN18/P20/RUN18-P20-E3-captura.jpg`)
  - RUN18-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P20/RUN18-P20-E4-red.json`)
  - RUN18-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P20/RUN18-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:59:32-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 26a751e8-9395-4159-825a-9f54be4f5f84, 70b8d83e-8922-4cce-a8e7-ddc525ddb254, bb8711d4-2390-48cb-a6db-e6c1598920ab, c2f35bf1-5535-4aba-b2a9-3342812c44d2, f895ab02-2520-49b9-aa1d-1e87415df2ac
- **Evidencias:**
  - RUN18-P21-E1: Datos guardados (`evidencias/v2.6/RUN18/P21/RUN18-P21-E1-captura.jpg`)
  - RUN18-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.6/RUN18/P21/RUN18-P21-E2-captura.jpg`)
  - RUN18-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.6/RUN18/P21/RUN18-P21-E3-datos.json`)
  - RUN18-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P21/RUN18-P21-E4-red.json`)
  - RUN18-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P21/RUN18-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:59:34-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 51183924-1890-4609-bd69-c566488ac9c0, bee957a5-2422-459b-834c-6612331c2d2e, e6a0134c-f8e9-4b81-9f19-59cf89ebd7aa
- **Evidencias:**
  - RUN18-P22-E1: Mi cuenta sin sesión (`evidencias/v2.6/RUN18/P22/RUN18-P22-E1-captura.jpg`)
  - RUN18-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.6/RUN18/P22/RUN18-P22-E2-captura.jpg`)
  - RUN18-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN18/P22/RUN18-P22-E3-red.json`)
  - RUN18-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN18/P22/RUN18-P22-E4-logs.txt`)
