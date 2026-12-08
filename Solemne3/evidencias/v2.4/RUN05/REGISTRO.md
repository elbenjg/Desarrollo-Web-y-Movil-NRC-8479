# Registro de la ejecución RUN05

| Campo | Valor |
|---|---|
| Ejecución | RUN05 |
| Fecha y hora de inicio | 2026-11-26T23:53:53-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.4 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P32 |
| Fecha y hora de término | 2026-11-26T23:55:44-03:00 |

Resultado: 31 aprobadas, 1 fallida, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:53:53-03:00 · **Duración:** 2.1 s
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
- **Identificadores de correlación del frontend:** 372104b8-02a2-457b-8c34-ac5de28676ca, 798f3d3a-65a9-44cb-bb29-d7563f1248df, e6196454-db6f-48bc-8ab8-9c7f59152369, ec04df75-d033-414f-8aee-764a12eed1d3
- **Evidencias:**
  - RUN05-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.4/RUN05/P01/RUN05-P01-E1-captura.jpg`)
  - RUN05-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.4/RUN05/P01/RUN05-P01-E2-captura.jpg`)
  - RUN05-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P01/RUN05-P01-E3-red.json`)
  - RUN05-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P01/RUN05-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:53:55-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** dc063596-b363-4314-a671-2039a5578563
- **Evidencias:**
  - RUN05-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.4/RUN05/P02/RUN05-P02-E1-captura.jpg`)
  - RUN05-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P02/RUN05-P02-E2-red.json`)
  - RUN05-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P02/RUN05-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:53:56-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 401da717-9266-469e-a1bf-7476b54a50bf, 4f2cecdc-b87d-4bac-91ea-41468c1be988, 8d3aef64-44f2-48d9-99a9-fa2a897c5698, 95f6bfb6-b2b5-411a-8c9b-be1a9e9d916b, a55551fe-de00-4ab2-a0e9-dd54d8477dcd, e5d008d1-6dc9-4e7d-b119-2e2522bc577a
- **Evidencias:**
  - RUN05-P03-E1: Inventario antes del cambio (`evidencias/v2.4/RUN05/P03/RUN05-P03-E1-captura.jpg`)
  - RUN05-P03-E2: Inventario después de recargar (`evidencias/v2.4/RUN05/P03/RUN05-P03-E2-captura.jpg`)
  - RUN05-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.4/RUN05/P03/RUN05-P03-E3-datos.json`)
  - RUN05-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P03/RUN05-P03-E4-red.json`)
  - RUN05-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P03/RUN05-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:53:57-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 2096cd42-c0d4-44b3-9c43-7b11f83d2dc5, 24dd5e96-9c44-419e-89e3-6172a7c7209f, 82bbe2fe-f398-4b49-9aa3-6714725d067e, 866c537f-a5bc-4423-ab53-c47ed131d6eb, e602e303-e9e7-471c-8ac7-27694a5573c8, ed512989-f273-4c3b-91fb-d3393a746af9, fdb7d4ba-5c72-4aa4-9001-19ed60443e65
- **Evidencias:**
  - RUN05-P04-E1: Producto agregado (`evidencias/v2.4/RUN05/P04/RUN05-P04-E1-captura.jpg`)
  - RUN05-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.4/RUN05/P04/RUN05-P04-E2-datos.json`)
  - RUN05-P04-E3: Producto eliminado (`evidencias/v2.4/RUN05/P04/RUN05-P04-E3-captura.jpg`)
  - RUN05-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.4/RUN05/P04/RUN05-P04-E4-datos.json`)
  - RUN05-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P04/RUN05-P04-E5-red.json`)
  - RUN05-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P04/RUN05-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:53:59-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 191a736a-a489-464b-9909-3c147d784989, 1d36646c-9790-4996-9001-b3f501535624
- **Evidencias:**
  - RUN05-P05-E1: Inventario visto por el dueño (`evidencias/v2.4/RUN05/P05/RUN05-P05-E1-captura.jpg`)
  - RUN05-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P05/RUN05-P05-E2-red.json`)
  - RUN05-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P05/RUN05-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:54:00-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 4b5ec502-13e8-4211-894b-c5faf891147e
- **Evidencias:**
  - RUN05-P06-E1: Aviso de stock inválido (`evidencias/v2.4/RUN05/P06/RUN05-P06-E1-captura.jpg`)
  - RUN05-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P06/RUN05-P06-E2-red.json`)
  - RUN05-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P06/RUN05-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:54:02-03:00 · **Duración:** 10.1 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 25f3028a-58c1-45a5-afdb-396730259a98, a2e3c67f-107c-4304-927e-f873752bc38f, afc7393a-05c5-4630-b731-533f900313f1
- **Evidencias:**
  - RUN05-P07-E1: Inventario con el servicio detenido (`evidencias/v2.4/RUN05/P07/RUN05-P07-E1-captura.jpg`)
  - RUN05-P07-E2: Inventario recuperado (`evidencias/v2.4/RUN05/P07/RUN05-P07-E2-captura.jpg`)
  - RUN05-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P07/RUN05-P07-E3-red.json`)
  - RUN05-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P07/RUN05-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:54:12-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 44588f4e-4f84-4ce1-9afb-4bdd221d21c3, 8d1c8477-0a70-4ea1-aadb-2be722156c4a
- **Evidencias:**
  - RUN05-P08-E1: Productos de S01 (available=true) (`evidencias/v2.4/RUN05/P08/RUN05-P08-E1-datos.json`)
  - RUN05-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.4/RUN05/P08/RUN05-P08-E2-captura.jpg`)
  - RUN05-P08-E3: Carta sin el producto 6 (`evidencias/v2.4/RUN05/P08/RUN05-P08-E3-captura.jpg`)
  - RUN05-P08-E4: Producto 6 en MongoDB (`evidencias/v2.4/RUN05/P08/RUN05-P08-E4-datos.json`)
  - RUN05-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P08/RUN05-P08-E5-red.json`)
  - RUN05-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P08/RUN05-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:54:14-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 4299c12c-8de4-4f27-9bab-4b15a968fe2f, 7abdf3d5-4e26-4779-a00c-28d8dfc853e2, c2154a37-b89b-437f-8637-326fabebc866, cb18acd5-1e89-418b-8522-902b7b527a75
- **Evidencias:**
  - RUN05-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.4/RUN05/P09/RUN05-P09-E1-captura.jpg`)
  - RUN05-P09-E2: Página de pago con el pedido creado (`evidencias/v2.4/RUN05/P09/RUN05-P09-E2-captura.jpg`)
  - RUN05-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.4/RUN05/P09/RUN05-P09-E3-datos.json`)
  - RUN05-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.4/RUN05/P09/RUN05-P09-E4-datos.json`)
  - RUN05-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P09/RUN05-P09-E5-red.json`)
  - RUN05-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P09/RUN05-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:54:15-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** c5cafac2-a89d-46a0-81cd-40c029020dda, f3ec5ef7-1a6e-4cee-bb21-3ea608fd44e1
- **Evidencias:**
  - RUN05-P10-E1: Rechazo por falta de stock (`evidencias/v2.4/RUN05/P10/RUN05-P10-E1-captura.jpg`)
  - RUN05-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.4/RUN05/P10/RUN05-P10-E2-datos.json`)
  - RUN05-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P10/RUN05-P10-E3-red.json`)
  - RUN05-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P10/RUN05-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:54:17-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** fa93ff85-bbb3-4be2-b463-ff6480f0f4a7
- **Evidencias:**
  - RUN05-P33-E1: Carrito guardado en el navegador (`evidencias/v2.4/RUN05/P33/RUN05-P33-E1-datos.json`)
  - RUN05-P33-E2: Cantidad limitada a 50 (`evidencias/v2.4/RUN05/P33/RUN05-P33-E2-captura.jpg`)
  - RUN05-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P33/RUN05-P33-E3-red.json`)
  - RUN05-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P33/RUN05-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:54:18-03:00 · **Duración:** 3.1 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 0516396f-bb01-444c-acdb-e27941063090, 191af823-79af-40f3-bd6c-036828455868, 4e0bbbd3-19cc-4806-abc9-a44db41643f6
- **Evidencias:**
  - RUN05-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.4/RUN05/P11/RUN05-P11-E1-captura.jpg`)
  - RUN05-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.4/RUN05/P11/RUN05-P11-E2-datos.json`)
  - RUN05-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.4/RUN05/P11/RUN05-P11-E3-captura.jpg`)
  - RUN05-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.4/RUN05/P11/RUN05-P11-E4-datos.json`)
  - RUN05-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P11/RUN05-P11-E5-red.json`)
  - RUN05-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P11/RUN05-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:54:21-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN05-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.4/RUN05/P12/RUN05-P12-E1-datos.json`)
  - RUN05-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.4/RUN05/P12/RUN05-P12-E2-datos.json`)
  - RUN05-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P12/RUN05-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:54:22-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 555b74a0-b28e-4380-a6e2-5caf636936bb, e4177430-d2f4-4b6c-a3df-34c39acc2e6e
- **Evidencias:**
  - RUN05-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.4/RUN05/P13/RUN05-P13-E1-datos.json`)
  - RUN05-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.4/RUN05/P13/RUN05-P13-E2-captura.jpg`)
  - RUN05-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P13/RUN05-P13-E3-red.json`)
  - RUN05-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P13/RUN05-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:54:23-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 7ebf81e8-e0f9-4f9b-9056-8723e8a0a81d, e62423df-8589-47c9-a2ed-293a90cabdc5
- **Evidencias:**
  - RUN05-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.4/RUN05/P14/RUN05-P14-E1-datos.json`)
  - RUN05-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.4/RUN05/P14/RUN05-P14-E2-captura.jpg`)
  - RUN05-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P14/RUN05-P14-E3-red.json`)
  - RUN05-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P14/RUN05-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:54:25-03:00 · **Duración:** 10.0 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 62d18a10-52b9-48e1-a79b-9308f99da5c8, 7f58c7b3-206e-460d-807a-20976987cae4, 85960a94-e7ad-403f-b510-0cb0403c1d73, d7da9506-ecd5-4e7e-9a17-902b41c28605
- **Evidencias:**
  - RUN05-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.4/RUN05/P15/RUN05-P15-E1-captura.jpg`)
  - RUN05-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.4/RUN05/P15/RUN05-P15-E2-captura.jpg`)
  - RUN05-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P15/RUN05-P15-E3-red.json`)
  - RUN05-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P15/RUN05-P15-E4-logs.txt`)

## P16 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:54:35-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La respuesta trae el error "Consulta demasiado profunda (máximo 5)" y no trae datos.
- **Resultado observado:**
  - GraphQL rechazó la consulta (HTTP 400): ['Consulta demasiado profunda (máximo 5)'].
- **Identificadores de correlación del frontend:** 294adaf9-c62a-4d06-bbbf-d7b5442d1597, 801ced4e-2124-42d8-9bd5-620de2944b24
- **Evidencias:**
  - RUN05-P16-E1: Respuesta de la consulta demasiado profunda (`evidencias/v2.4/RUN05/P16/RUN05-P16-E1-datos.json`)
  - RUN05-P16-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P16/RUN05-P16-E2-red.json`)
  - RUN05-P16-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P16/RUN05-P16-E3-logs.txt`)

## P17 (CA07): Aprobada

- **Inicio:** 2026-11-26T23:54:35-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "El pedido … quedó anulado." S21 200. En MongoDB el pedido queda ANULADO con el motivo y el stock del producto 4 vuelve al valor anterior.
- **Resultado observado:**
  - Preparación: ana tiene el pedido PED-000003 PENDIENTE_PAGO (stock del producto 4 bajó a 48).
  - La pantalla muestra "El pedido PED-000003 quedó anulado." en #aviso-accion-pedido.
  - MongoDB: el pedido quedó ANULADO con su motivo.
  - El stock del producto 4 volvió a 50.
- **Identificadores de correlación del frontend:** 7b6c20dd-01d9-47f1-b5b8-f7506f6622f9, 98804fca-f2d6-4d4a-adf2-02cb081e4b92, acaedd6c-77f1-4b16-9c5e-21185f02f978, cc42b91c-d30b-4905-adca-de768ad3ee4c, f7905027-b626-46ea-9530-de2a329b75d9
- **Evidencias:**
  - RUN05-P17-E1: Pedido anulado (`evidencias/v2.4/RUN05/P17/RUN05-P17-E1-captura.jpg`)
  - RUN05-P17-E2: Pedido y stock después de anular (`evidencias/v2.4/RUN05/P17/RUN05-P17-E2-datos.json`)
  - RUN05-P17-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P17/RUN05-P17-E3-red.json`)
  - RUN05-P17-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P17/RUN05-P17-E4-logs.txt`)

## P18 (CA07): Aprobada

- **Inicio:** 2026-11-26T23:54:37-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Aviso "Escribe un motivo de al menos 5 caracteres." No se envía S21 y el pedido sigue PENDIENTE_PAGO.
- **Resultado observado:**
  - La pantalla muestra "Escribe un motivo de al menos 5 caracteres." en #aviso-accion-pedido.
  - No se envió S21.
  - El pedido sigue PENDIENTE_PAGO.
- **Identificadores de correlación del frontend:** 0a4a2178-f905-4b94-a998-cc4f8daa155b, 4debc742-5328-4e3e-a8da-8954cc58cf83
- **Evidencias:**
  - RUN05-P18-E1: Rechazo del motivo corto (`evidencias/v2.4/RUN05/P18/RUN05-P18-E1-captura.jpg`)
  - RUN05-P18-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P18/RUN05-P18-E2-red.json`)
  - RUN05-P18-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P18/RUN05-P18-E3-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:54:38-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run05.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run05.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 7d452cf7-5f90-4644-b120-be9708eac462, d79172b9-ed72-41b7-a523-74955d7d08ed, da915458-b059-492e-8be7-1d3bd0c768f3
- **Evidencias:**
  - RUN05-P19-E1: Correo verificado (`evidencias/v2.4/RUN05/P19/RUN05-P19-E1-captura.jpg`)
  - RUN05-P19-E2: Usuario y cliente creados (`evidencias/v2.4/RUN05/P19/RUN05-P19-E2-datos.json`)
  - RUN05-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.4/RUN05/P19/RUN05-P19-E3-captura.jpg`)
  - RUN05-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P19/RUN05-P19-E4-red.json`)
  - RUN05-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P19/RUN05-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:54:40-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 4ab903e4-0448-4f1b-932d-239681d16b21, 7b467e65-9aed-40b9-88e1-d4e0136ee26c, e4c3cecd-691d-4452-8cea-898dc6108127
- **Evidencias:**
  - RUN05-P20-E1: RUT inválido rechazado (`evidencias/v2.4/RUN05/P20/RUN05-P20-E1-captura.jpg`)
  - RUN05-P20-E2: Código inválido rechazado (`evidencias/v2.4/RUN05/P20/RUN05-P20-E2-captura.jpg`)
  - RUN05-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.4/RUN05/P20/RUN05-P20-E3-captura.jpg`)
  - RUN05-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P20/RUN05-P20-E4-red.json`)
  - RUN05-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P20/RUN05-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:54:42-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 2dc06491-9647-4cbb-8e43-ce60498d2a34, 7f2b66b8-6542-4eff-a6ed-b7484c65df73, 82dd1c6c-7cf5-4560-88db-e01ef3ea63cb, 98b417b3-aede-4079-a06a-de197a39cbc8, b7984974-b539-4515-9209-c0295065f44a
- **Evidencias:**
  - RUN05-P21-E1: Datos guardados (`evidencias/v2.4/RUN05/P21/RUN05-P21-E1-captura.jpg`)
  - RUN05-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.4/RUN05/P21/RUN05-P21-E2-captura.jpg`)
  - RUN05-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.4/RUN05/P21/RUN05-P21-E3-datos.json`)
  - RUN05-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P21/RUN05-P21-E4-red.json`)
  - RUN05-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P21/RUN05-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:54:44-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 63f31470-c789-4e07-8534-3979b4412bd8, c4f06dc8-485c-4124-89d6-90a00f13fdbe, f23fef3b-ad83-4567-b56e-1e4c1580cc66
- **Evidencias:**
  - RUN05-P22-E1: Mi cuenta sin sesión (`evidencias/v2.4/RUN05/P22/RUN05-P22-E1-captura.jpg`)
  - RUN05-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.4/RUN05/P22/RUN05-P22-E2-captura.jpg`)
  - RUN05-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P22/RUN05-P22-E3-red.json`)
  - RUN05-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P22/RUN05-P22-E4-logs.txt`)

## P23 (CA10): Aprobada

- **Inicio:** 2026-11-26T23:54:45-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** Primero: aviso de completar con un correo válido, sin S17. Después: S17 201 y "¡Gracias …! Recibimos tu mensaje…" El mensaje queda en fn_clients.contact_messages.
- **Resultado observado:**
  - La pantalla muestra "Completa todos los campos con un correo válido." en #confirmacion-contacto.
  - No se envió S17 con el correo inválido.
  - La pantalla muestra "¡Gracias Camila! Recibimos tu mensaje" en #confirmacion-contacto.
  - MongoDB guardó el mensaje.
  - S17 respondió 201.
- **Identificadores de correlación del frontend:** a3f8a609-a108-4e13-992b-ee39fd2bcf80
- **Evidencias:**
  - RUN05-P23-E1: Confirmación del contacto (`evidencias/v2.4/RUN05/P23/RUN05-P23-E1-captura.jpg`)
  - RUN05-P23-E2: Mensaje en fn_clients.contact_messages (`evidencias/v2.4/RUN05/P23/RUN05-P23-E2-datos.json`)
  - RUN05-P23-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P23/RUN05-P23-E3-red.json`)
  - RUN05-P23-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P23/RUN05-P23-E4-logs.txt`)

## P24 (CA11): Aprobada

- **Inicio:** 2026-11-26T23:54:46-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S15 200 y aviso de datos guardados. S16 204 y la fila muestra Activo: No. El login de pedro responde 403.
- **Resultado observado:**
  - La pantalla muestra "Se guardaron los datos de" en #aviso-clientes.
  - MongoDB: la comuna de pedro es Ñuñoa.
  - La pantalla muestra "Se dio de baja a" en #aviso-clientes.
  - La fila de pedro muestra Activo: No.
  - La pantalla muestra "Cuenta deshabilitada" en #error-login-general.
  - Respuestas: [('PUT', 200), ('DELETE', 204), ('POST', 403)].
- **Identificadores de correlación del frontend:** 078c7e37-6116-4c54-a979-9cff6e667039, 1c557c9e-35ca-4840-b06d-09235b92c491, 1dde2eb1-5288-4670-97f2-96db4115daa1, 416ec4a8-bbf6-470e-a9d9-b4e964b3e8e4, 480b7d7b-51f2-43bf-82c3-b7bbc119fcea, 58c957b4-210e-4f1f-a687-7b122b1bb570, e86c6150-5daa-44d8-a7b5-3d28a57bf79d
- **Evidencias:**
  - RUN05-P24-E1: Cliente editado y dado de baja (`evidencias/v2.4/RUN05/P24/RUN05-P24-E1-captura.jpg`)
  - RUN05-P24-E2: Pedro en clients y users (`evidencias/v2.4/RUN05/P24/RUN05-P24-E2-datos.json`)
  - RUN05-P24-E3: Inicio de sesión de la cuenta dada de baja (`evidencias/v2.4/RUN05/P24/RUN05-P24-E3-captura.jpg`)
  - RUN05-P24-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P24/RUN05-P24-E4-red.json`)
  - RUN05-P24-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P24/RUN05-P24-E5-logs.txt`)

## P25 (CA12): Aprobada

- **Inicio:** 2026-11-26T23:54:48-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S30 201 y S31 200 con sus avisos. Al entrar, la cuenta llega a despacho.html y ve el enlace Despacho, no Cajero.
- **Resultado observado:**
  - La pantalla muestra "Se creó cajero2.run05.escritorio@frionatural.cl" en #aviso-usuarios.
  - La pantalla muestra "quedó con el perfil despacho" en #aviso-usuarios.
  - MongoDB: el usuario tiene el perfil ['despacho'].
  - La página llega a /despacho.html.
  - La cuenta ve el enlace Despacho y no el de Cajero.
- **Identificadores de correlación del frontend:** 08d5695b-1158-48ad-882d-312caaeb790e, 393dd7b0-1453-4edd-a246-24dec94c5f8e, 59efd6d1-bb92-4633-a275-e51d0651d148, 712572b1-d424-4a5f-a7ee-fca9606bdd10, 81225feb-e4fc-4b2b-9e64-de74a198ac72, c213f3fb-df37-49ea-a057-b078db4984c0, c6c8a40b-47c2-4063-ae56-1307a417c2f8, f0e84e31-c49c-4f11-92f5-b6ba402fbabd, f3bb745d-bfea-496d-a25c-3eea224a3e7f
- **Evidencias:**
  - RUN05-P25-E1: Usuario creado y con perfil cambiado (`evidencias/v2.4/RUN05/P25/RUN05-P25-E1-captura.jpg`)
  - RUN05-P25-E2: Usuario en fn_auth.users (`evidencias/v2.4/RUN05/P25/RUN05-P25-E2-datos.json`)
  - RUN05-P25-E3: La cuenta nueva entra con el perfil despacho (`evidencias/v2.4/RUN05/P25/RUN05-P25-E3-captura.jpg`)
  - RUN05-P25-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P25/RUN05-P25-E4-red.json`)
  - RUN05-P25-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P25/RUN05-P25-E5-logs.txt`)

## P26 (CA12): Aprobada

- **Inicio:** 2026-11-26T23:54:50-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** Mensaje "Tu cuenta no tiene permiso para ver esta página." La API responde 403.
- **Resultado observado:**
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-administracion.
  - S29 forzado desde la consola respondió 403.
- **Identificadores de correlación del frontend:** 5ea0c628-c9eb-443a-a51b-5ca93521639e
- **Evidencias:**
  - RUN05-P26-E1: Administración vista por un cliente (`evidencias/v2.4/RUN05/P26/RUN05-P26-E1-captura.jpg`)
  - RUN05-P26-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P26/RUN05-P26-E2-red.json`)
  - RUN05-P26-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P26/RUN05-P26-E3-logs.txt`)

## P27 (CA13): Aprobada

- **Inicio:** 2026-11-26T23:54:51-03:00 · **Duración:** 3.5 s
- **Resultado esperado:** En menos de 5 s aparece el evento del pedido y la fila en la tabla. S22 200 y el pedido queda EN_PREPARACION en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Preparación: ana pagó el pedido PED-000005 (pedido y aviso por la API).
  - El evento PAGADO de PED-000005 apareció en el panel en 1.19 s.
  - La pantalla muestra "El pedido PED-000005 pasó a EN_PREPARACION." en #aviso-despacho.
  - MongoDB: el pedido quedó EN_PREPARACION.
- **Identificadores de correlación del frontend:** 383a1d21-9520-4ea1-a3e8-13aff48945f4, 40c954ac-e10d-44f7-b7c9-8cc01a638edd, 7d55223a-9907-4a9b-86f0-a55724e03187, 8187032c-9ba9-4fa6-bd7b-d285398783e8, bf6bdf75-6a6d-485a-b38d-f32f329259eb, c8b967f1-c47b-48b6-8514-1e833c1888f3
- **Evidencias:**
  - RUN05-P27-E1: Pedido recibido en vivo en el panel de despacho (`evidencias/v2.4/RUN05/P27/RUN05-P27-E1-captura.jpg`)
  - RUN05-P27-E2: Pedido en MongoDB después de avanzar (`evidencias/v2.4/RUN05/P27/RUN05-P27-E2-datos.json`)
  - RUN05-P27-E3: Pedido en preparación (`evidencias/v2.4/RUN05/P27/RUN05-P27-E3-captura.jpg`)
  - RUN05-P27-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P27/RUN05-P27-E4-red.json`)
  - RUN05-P27-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P27/RUN05-P27-E5-logs.txt`)

## P28 (CA13): Fallida

- **Inicio:** 2026-11-26T23:54:54-03:00 · **Duración:** 36.0 s
- **Resultado esperado:** El indicador vuelve a "En vivo" después de la reconexión. El evento del pedido nuevo aparece sin recargar la página.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Se reinició el contenedor orders.
  - La pantalla muestra "En vivo" en #indicador-vivo.
- **Motivo del estado:** La pantalla no llegó al estado esperado a tiempo: Locator.wait_for: Timeout 30000ms exceeded.
- **Identificadores de correlación del frontend:** 1a766a52-a2ed-4ea4-8aaf-c83e4e8929ed, 61c8ec55-db61-401e-a335-6064a3464def, 7e24d7a3-3bd1-4db3-b4ea-517f5b6596bf
- **Evidencias:**
  - RUN05-P28-E1: Estado de la pantalla al terminar la prueba (`evidencias/v2.4/RUN05/P28/RUN05-P28-E1-captura.jpg`)
  - RUN05-P28-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P28/RUN05-P28-E2-red.json`)
  - RUN05-P28-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P28/RUN05-P28-E3-logs.txt`)

## P29 (CA14): Aprobada

- **Inicio:** 2026-11-26T23:55:30-03:00 · **Duración:** 2.5 s
- **Resultado esperado:** S23 201 con neto + IVA = total. La segunda emisión devuelve el mismo número. Ana ve la boleta con el mismo número.
- **Resultado observado:**
  - La pantalla muestra "del pedido PED-000001" en #aviso-cajero.
  - La segunda emisión devolvió la misma boleta N° 1.
  - MongoDB: una boleta con neto 10252 + IVA 1948 = 12200.
  - La pantalla muestra "Boleta N° 1" en #aviso-accion-pedido.
- **Identificadores de correlación del frontend:** 1c257dad-d9d9-4411-a4d3-565ea7d5a227, 2d94bd16-b0ce-472c-9b4a-0105dfaec203, 66aff3ab-da99-45d8-8c8a-00d1543dbadc, 97a780bb-0429-4d94-a300-ff61881da3f3, bca43c16-2376-4354-accc-4a266fdd7a86, cefe3596-09f4-4312-9a87-3e6e0d0fe203
- **Evidencias:**
  - RUN05-P29-E1: Boleta emitida (`evidencias/v2.4/RUN05/P29/RUN05-P29-E1-captura.jpg`)
  - RUN05-P29-E2: Boletas del pedido en fn_orders.receipts (`evidencias/v2.4/RUN05/P29/RUN05-P29-E2-datos.json`)
  - RUN05-P29-E3: Ana ve la boleta en Mis pedidos (`evidencias/v2.4/RUN05/P29/RUN05-P29-E3-captura.jpg`)
  - RUN05-P29-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P29/RUN05-P29-E4-red.json`)
  - RUN05-P29-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P29/RUN05-P29-E5-logs.txt`)

## P30 (CA15): Aprobada

- **Inicio:** 2026-11-26T23:55:33-03:00 · **Duración:** 7.4 s
- **Resultado esperado:** El total coincide con la suma de los pedidos pagados en MongoDB y se muestra la frescura. El cajero ve "Tu cuenta no tiene permiso para ver esta página." y S25 responde 403.
- **Resultado observado:**
  - El total del reporte (23900) coincide con la suma en MongoDB (23900).
  - La pantalla muestra "Datos procesados hasta el evento" en #reporte-frescura.
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-reporte.
  - S25 pedido por el cajero respondió 403.
- **Identificadores de correlación del frontend:** 090f28e9-ad35-4425-ad3f-476e1893d713, 5e210cb7-f601-455b-9394-8f2591a69e3b
- **Evidencias:**
  - RUN05-P30-E1: Pedidos vendidos del mes en fn_orders.orders (`evidencias/v2.4/RUN05/P30/RUN05-P30-E1-datos.json`)
  - RUN05-P30-E2: Reporte del dueño (`evidencias/v2.4/RUN05/P30/RUN05-P30-E2-captura.jpg`)
  - RUN05-P30-E3: Reporte visto por el cajero (`evidencias/v2.4/RUN05/P30/RUN05-P30-E3-captura.jpg`)
  - RUN05-P30-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P30/RUN05-P30-E4-red.json`)
  - RUN05-P30-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P30/RUN05-P30-E5-logs.txt`)

## P32 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:55:40-03:00 · **Duración:** 3.6 s
- **Resultado esperado:** Después de 20 intentos el gateway responde 429 "Demasiadas solicitudes, intenta en un minuto" y la interfaz lo muestra.
- **Resultado observado:**
  - La pantalla muestra "Demasiadas solicitudes, intenta en un minuto" en #error-login-general.
  - Respuestas de S07: 13 veces 401 y 1 veces 429.
  - El gateway respondió 429 al superar el límite.
- **Identificadores de correlación del frontend:** 18ecb2f4-5ba0-4605-afd4-0ef1d7d0f883, 1955f50b-c928-4c20-a82e-9298de79592b, 25db5809-9e72-4a1e-a3f5-9369a9a62aba, 5294dd7c-f60f-4c7a-9928-d54c0510275d, 56654e2b-9240-4058-8854-608426aaa5de, 5d3b63f1-f5e7-4b2e-afd1-2a53b0792790, 73a44db8-a8fa-4d37-9e6d-19c5c651c7cb, 7cf3d25b-8c26-4ba2-ad1d-0f29456e5a42, a312263e-d994-4c00-8d76-253d643db9dc, bd32b38c-ef1f-4d44-9dca-f4df011c00a8, c08663d9-ee64-483b-b8a3-483ad6345dae, dac0eace-e594-4f60-b00b-26ec9ac848e1, f9595f19-5a0e-479a-a310-ed7f508770a3, fa85cafb-b6b3-4679-a372-5ac714743417
- **Evidencias:**
  - RUN05-P32-E1: Límite de intentos de inicio de sesión (`evidencias/v2.4/RUN05/P32/RUN05-P32-E1-captura.jpg`)
  - RUN05-P32-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN05/P32/RUN05-P32-E2-red.json`)
  - RUN05-P32-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN05/P32/RUN05-P32-E3-logs.txt`)
