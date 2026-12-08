# Registro de la ejecución RUN11

| Campo | Valor |
|---|---|
| Ejecución | RUN11 |
| Fecha y hora de inicio | 2026-11-27T00:08:59-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.5 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-27T00:09:56-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:08:59-03:00 · **Duración:** 2.2 s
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
- **Identificadores de correlación del frontend:** 41493a41-3fd8-40c3-b0ca-f7c73450cb7c, 6950d965-5037-4b1c-807d-00e9dce6f4dd, b0517786-d81f-4236-ae68-6f3008592e31, ca935949-6555-44b6-af24-d69930736013
- **Evidencias:**
  - RUN11-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.5/RUN11/P01/RUN11-P01-E1-captura.jpg`)
  - RUN11-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.5/RUN11/P01/RUN11-P01-E2-captura.jpg`)
  - RUN11-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P01/RUN11-P01-E3-red.json`)
  - RUN11-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P01/RUN11-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:09:01-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 5961a082-8cf1-4a54-9176-e9b3ac4ead14
- **Evidencias:**
  - RUN11-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.5/RUN11/P02/RUN11-P02-E1-captura.jpg`)
  - RUN11-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P02/RUN11-P02-E2-red.json`)
  - RUN11-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P02/RUN11-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:09:02-03:00 · **Duración:** 5.9 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 4e940456-6659-42b3-9c7c-bd5bbba81aac, 5a043d35-0cf6-4239-b768-bfdc126ce657, 751289a2-0d52-45af-b32f-f5bf631c39d1, 8cc67781-f89b-4cfc-957e-f3063bf415a7, c52cc6f0-b371-46a8-9b3b-aa75d6cbf74c, c6a0892a-3eb9-4943-9b04-0f70e8b6a70c
- **Evidencias:**
  - RUN11-P03-E1: Inventario antes del cambio (`evidencias/v2.5/RUN11/P03/RUN11-P03-E1-captura.jpg`)
  - RUN11-P03-E2: Inventario después de recargar (`evidencias/v2.5/RUN11/P03/RUN11-P03-E2-captura.jpg`)
  - RUN11-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.5/RUN11/P03/RUN11-P03-E3-datos.json`)
  - RUN11-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P03/RUN11-P03-E4-red.json`)
  - RUN11-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P03/RUN11-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:09:08-03:00 · **Duración:** 3.0 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 25d136b2-d597-4c37-877a-aa5f32e9df52, 4944eeb6-b13a-47b9-b822-ed00774cb6db, 55d72eef-0cf5-46e3-a035-a744999a1829, 8897e25f-aa03-4339-9319-2470a9c0f314, c97c7d72-f94e-460a-93fa-0c3e2bab0a32, e7105bb9-9f2f-4b42-8b2a-30bc527b4db6, ed68eaaf-4470-4444-99d0-45e5908ec806
- **Evidencias:**
  - RUN11-P04-E1: Producto agregado (`evidencias/v2.5/RUN11/P04/RUN11-P04-E1-captura.jpg`)
  - RUN11-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.5/RUN11/P04/RUN11-P04-E2-datos.json`)
  - RUN11-P04-E3: Producto eliminado (`evidencias/v2.5/RUN11/P04/RUN11-P04-E3-captura.jpg`)
  - RUN11-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.5/RUN11/P04/RUN11-P04-E4-datos.json`)
  - RUN11-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P04/RUN11-P04-E5-red.json`)
  - RUN11-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P04/RUN11-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:09:11-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 69f45622-a43a-4ef8-9d72-bd902c81903f, c4f1881b-4971-40d4-9f24-7e738fefd0bf
- **Evidencias:**
  - RUN11-P05-E1: Inventario visto por el dueño (`evidencias/v2.5/RUN11/P05/RUN11-P05-E1-captura.jpg`)
  - RUN11-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P05/RUN11-P05-E2-red.json`)
  - RUN11-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P05/RUN11-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:09:12-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** d92efcfc-4503-4e50-9ae3-3ea7c0770aed
- **Evidencias:**
  - RUN11-P06-E1: Aviso de stock inválido (`evidencias/v2.5/RUN11/P06/RUN11-P06-E1-captura.jpg`)
  - RUN11-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P06/RUN11-P06-E2-red.json`)
  - RUN11-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P06/RUN11-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:09:14-03:00 · **Duración:** 10.5 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 10161fa0-df6b-4a10-a815-a6763fc57711, 67802840-76eb-47cd-abcd-52cf4a07c992, c6e788e8-2c7c-4939-95e6-f2d23f2042c6
- **Evidencias:**
  - RUN11-P07-E1: Inventario con el servicio detenido (`evidencias/v2.5/RUN11/P07/RUN11-P07-E1-captura.jpg`)
  - RUN11-P07-E2: Inventario recuperado (`evidencias/v2.5/RUN11/P07/RUN11-P07-E2-captura.jpg`)
  - RUN11-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P07/RUN11-P07-E3-red.json`)
  - RUN11-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P07/RUN11-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-27T00:09:25-03:00 · **Duración:** 2.2 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 4315ec8b-d2e0-4238-a12e-f0bb4857b715, 83825a4c-eadd-45a4-b1e2-f24065b9173b
- **Evidencias:**
  - RUN11-P08-E1: Productos de S01 (available=true) (`evidencias/v2.5/RUN11/P08/RUN11-P08-E1-datos.json`)
  - RUN11-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.5/RUN11/P08/RUN11-P08-E2-captura.jpg`)
  - RUN11-P08-E3: Carta sin el producto 6 (`evidencias/v2.5/RUN11/P08/RUN11-P08-E3-captura.jpg`)
  - RUN11-P08-E4: Producto 6 en MongoDB (`evidencias/v2.5/RUN11/P08/RUN11-P08-E4-datos.json`)
  - RUN11-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P08/RUN11-P08-E5-red.json`)
  - RUN11-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P08/RUN11-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:09:27-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 2f38a820-2c17-45d3-bff6-ddc6333fec0a, 4ce220b0-cee7-4512-b1d4-107d6e9c567d, 91d8fa34-2148-4c5a-965a-5a33577e2dc2, c58acc58-3631-4b66-b883-6645eca7bb21
- **Evidencias:**
  - RUN11-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.5/RUN11/P09/RUN11-P09-E1-captura.jpg`)
  - RUN11-P09-E2: Página de pago con el pedido creado (`evidencias/v2.5/RUN11/P09/RUN11-P09-E2-captura.jpg`)
  - RUN11-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.5/RUN11/P09/RUN11-P09-E3-datos.json`)
  - RUN11-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.5/RUN11/P09/RUN11-P09-E4-datos.json`)
  - RUN11-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P09/RUN11-P09-E5-red.json`)
  - RUN11-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P09/RUN11-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:09:29-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** c11513af-2514-4be7-9592-94821f37d4ab, c398c893-42c8-42d2-ae1f-632390c15796
- **Evidencias:**
  - RUN11-P10-E1: Rechazo por falta de stock (`evidencias/v2.5/RUN11/P10/RUN11-P10-E1-captura.jpg`)
  - RUN11-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.5/RUN11/P10/RUN11-P10-E2-datos.json`)
  - RUN11-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P10/RUN11-P10-E3-red.json`)
  - RUN11-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P10/RUN11-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:09:30-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** e3c9f1d7-3a72-410e-8ea4-d4eac3df3e32
- **Evidencias:**
  - RUN11-P33-E1: Carrito guardado en el navegador (`evidencias/v2.5/RUN11/P33/RUN11-P33-E1-datos.json`)
  - RUN11-P33-E2: Cantidad limitada a 50 (`evidencias/v2.5/RUN11/P33/RUN11-P33-E2-captura.jpg`)
  - RUN11-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P33/RUN11-P33-E3-red.json`)
  - RUN11-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P33/RUN11-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:09:31-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 1c5ac9c2-c72a-4092-bf8e-f7acb4afede3, 1f8930b8-95cc-41ac-beab-c5ddfed77c33, c7c2ac65-063e-40be-8c90-6ff971e4812e
- **Evidencias:**
  - RUN11-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.5/RUN11/P11/RUN11-P11-E1-captura.jpg`)
  - RUN11-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.5/RUN11/P11/RUN11-P11-E2-datos.json`)
  - RUN11-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.5/RUN11/P11/RUN11-P11-E3-captura.jpg`)
  - RUN11-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.5/RUN11/P11/RUN11-P11-E4-datos.json`)
  - RUN11-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P11/RUN11-P11-E5-red.json`)
  - RUN11-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P11/RUN11-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:09:35-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN11-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.5/RUN11/P12/RUN11-P12-E1-datos.json`)
  - RUN11-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.5/RUN11/P12/RUN11-P12-E2-datos.json`)
  - RUN11-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P12/RUN11-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:09:35-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 12a2cc3d-8722-48f2-a6ff-93ec5b86d6a7, 751b84ef-eaa4-4d0e-be21-b1d1e9951a24
- **Evidencias:**
  - RUN11-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.5/RUN11/P13/RUN11-P13-E1-datos.json`)
  - RUN11-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.5/RUN11/P13/RUN11-P13-E2-captura.jpg`)
  - RUN11-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P13/RUN11-P13-E3-red.json`)
  - RUN11-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P13/RUN11-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:09:37-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 44eeaf61-0587-423a-8443-1ed4cfdc2bd1, 78730c3a-7520-4af7-b6df-463126700b15
- **Evidencias:**
  - RUN11-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.5/RUN11/P14/RUN11-P14-E1-datos.json`)
  - RUN11-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.5/RUN11/P14/RUN11-P14-E2-captura.jpg`)
  - RUN11-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P14/RUN11-P14-E3-red.json`)
  - RUN11-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P14/RUN11-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:09:39-03:00 · **Duración:** 9.7 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 11a7c0eb-43fc-48a8-a449-1e6e90299c1f, 90f8ff82-6e72-4464-a9e2-4d878be017e0, dee14acd-9f4b-4d1a-b832-6a9dd2eb257b, f7440b90-d503-4706-83f3-d181c1528aaa
- **Evidencias:**
  - RUN11-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.5/RUN11/P15/RUN11-P15-E1-captura.jpg`)
  - RUN11-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.5/RUN11/P15/RUN11-P15-E2-captura.jpg`)
  - RUN11-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P15/RUN11-P15-E3-red.json`)
  - RUN11-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P15/RUN11-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:09:48-03:00 · **Duración:** 2.1 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run11.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run11.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 5ef8e04b-69a4-4fa3-ab9c-ecad8b71481c, d9b0216a-d524-4ad6-a086-19c8cffea8bb, f240adc1-d08d-47fd-9d21-2b884ce54c33
- **Evidencias:**
  - RUN11-P19-E1: Correo verificado (`evidencias/v2.5/RUN11/P19/RUN11-P19-E1-captura.jpg`)
  - RUN11-P19-E2: Usuario y cliente creados (`evidencias/v2.5/RUN11/P19/RUN11-P19-E2-datos.json`)
  - RUN11-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.5/RUN11/P19/RUN11-P19-E3-captura.jpg`)
  - RUN11-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P19/RUN11-P19-E4-red.json`)
  - RUN11-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P19/RUN11-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:09:50-03:00 · **Duración:** 2.1 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 649030e1-5b3f-421e-a078-ca1d7d0221d9, 6821e457-8672-4f94-a677-0e1cb157add8, bef0a011-4a5e-4dfd-aa63-da3025a6027c
- **Evidencias:**
  - RUN11-P20-E1: RUT inválido rechazado (`evidencias/v2.5/RUN11/P20/RUN11-P20-E1-captura.jpg`)
  - RUN11-P20-E2: Código inválido rechazado (`evidencias/v2.5/RUN11/P20/RUN11-P20-E2-captura.jpg`)
  - RUN11-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.5/RUN11/P20/RUN11-P20-E3-captura.jpg`)
  - RUN11-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P20/RUN11-P20-E4-red.json`)
  - RUN11-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P20/RUN11-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:09:52-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 27e331fd-228a-4610-a501-c3a00d82de5e, 292a2bb2-a465-4577-bfd3-86e9ae32a363, 5b91e3fa-a3a1-4676-80cb-78383804496b, c8ed6202-82d9-48ec-b4e9-245f71d806d0, ee58790e-8b94-4f3c-974e-0f2dfdd003e2
- **Evidencias:**
  - RUN11-P21-E1: Datos guardados (`evidencias/v2.5/RUN11/P21/RUN11-P21-E1-captura.jpg`)
  - RUN11-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.5/RUN11/P21/RUN11-P21-E2-captura.jpg`)
  - RUN11-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.5/RUN11/P21/RUN11-P21-E3-datos.json`)
  - RUN11-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P21/RUN11-P21-E4-red.json`)
  - RUN11-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P21/RUN11-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:09:54-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 9c3a366b-81b6-4dba-a8ae-0dc9c1a54dea, a12b93ca-8dc8-4220-9064-5a99dc1f39fa, e6f72191-be6c-468c-b6c5-32b9a6312122
- **Evidencias:**
  - RUN11-P22-E1: Mi cuenta sin sesión (`evidencias/v2.5/RUN11/P22/RUN11-P22-E1-captura.jpg`)
  - RUN11-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.5/RUN11/P22/RUN11-P22-E2-captura.jpg`)
  - RUN11-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN11/P22/RUN11-P22-E3-red.json`)
  - RUN11-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN11/P22/RUN11-P22-E4-logs.txt`)
