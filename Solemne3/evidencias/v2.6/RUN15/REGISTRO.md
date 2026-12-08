# Registro de la ejecución RUN15

| Campo | Valor |
|---|---|
| Ejecución | RUN15 |
| Fecha y hora de inicio | 2026-11-28T14:54:40-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.6 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P32 |
| Fecha y hora de término | 2026-11-28T14:56:01-03:00 |

Resultado: 32 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:54:40-03:00 · **Duración:** 2.0 s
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
- **Identificadores de correlación del frontend:** 00881636-c486-4cbe-b1db-d5a0e7892362, 50ef3353-53b1-4ab7-a84a-34e49ae879f3, b9dffd20-f882-4430-a023-a1e6c6cb43c0, c6f462aa-506d-4ef1-aef5-99614a2eed61
- **Evidencias:**
  - RUN15-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.6/RUN15/P01/RUN15-P01-E1-captura.jpg`)
  - RUN15-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.6/RUN15/P01/RUN15-P01-E2-captura.jpg`)
  - RUN15-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P01/RUN15-P01-E3-red.json`)
  - RUN15-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P01/RUN15-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:54:42-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 23055b2b-76c3-4539-a082-2fbce293d46e
- **Evidencias:**
  - RUN15-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.6/RUN15/P02/RUN15-P02-E1-captura.jpg`)
  - RUN15-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P02/RUN15-P02-E2-red.json`)
  - RUN15-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P02/RUN15-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:54:43-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 0aac56dc-5fc7-4d0e-aefe-d8a59628cc4d, 2360d828-87b3-41d4-94b4-5e84b3314ab3, db8e9c12-4d12-4f64-a759-081fb532c19a, dd1bb04d-99bc-4ac5-a6db-3596eef5302b, ed032609-09d6-4779-807b-15eb6f782608, f3ddc277-b7df-4132-a730-4f4b11b1504d
- **Evidencias:**
  - RUN15-P03-E1: Inventario antes del cambio (`evidencias/v2.6/RUN15/P03/RUN15-P03-E1-captura.jpg`)
  - RUN15-P03-E2: Inventario después de recargar (`evidencias/v2.6/RUN15/P03/RUN15-P03-E2-captura.jpg`)
  - RUN15-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.6/RUN15/P03/RUN15-P03-E3-datos.json`)
  - RUN15-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P03/RUN15-P03-E4-red.json`)
  - RUN15-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P03/RUN15-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:54:45-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 073a26b8-a0a0-4152-956f-5c040ebd81a1, 1023bced-0086-435c-9526-fe1a390e1272, 18beaa32-5ca8-46a8-b160-37b0ad2430db, 2c608e00-379e-4235-9fed-fb1521c5ae9b, 6a723863-4657-4a6c-a857-641d7f288f1c, 82a03d3d-7f97-468e-ab2a-175e4016a872, 977a4ad3-d204-4471-995e-fa2e60812081
- **Evidencias:**
  - RUN15-P04-E1: Producto agregado (`evidencias/v2.6/RUN15/P04/RUN15-P04-E1-captura.jpg`)
  - RUN15-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.6/RUN15/P04/RUN15-P04-E2-datos.json`)
  - RUN15-P04-E3: Producto eliminado (`evidencias/v2.6/RUN15/P04/RUN15-P04-E3-captura.jpg`)
  - RUN15-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.6/RUN15/P04/RUN15-P04-E4-datos.json`)
  - RUN15-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P04/RUN15-P04-E5-red.json`)
  - RUN15-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P04/RUN15-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:54:47-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 4b99f675-d063-4327-b205-15a9c51fabe1, f1f1ad57-dac9-42ea-b433-e36e5b2e394a
- **Evidencias:**
  - RUN15-P05-E1: Inventario visto por el dueño (`evidencias/v2.6/RUN15/P05/RUN15-P05-E1-captura.jpg`)
  - RUN15-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P05/RUN15-P05-E2-red.json`)
  - RUN15-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P05/RUN15-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:54:48-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 02ded1e0-694a-4393-bd27-1596e3b292ce
- **Evidencias:**
  - RUN15-P06-E1: Aviso de stock inválido (`evidencias/v2.6/RUN15/P06/RUN15-P06-E1-captura.jpg`)
  - RUN15-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P06/RUN15-P06-E2-red.json`)
  - RUN15-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P06/RUN15-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:54:49-03:00 · **Duración:** 10.4 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 012d1ea0-dc4a-414b-b8ef-a3be4571a2f6, 7219fa97-b1f6-4e99-843d-cc61fa98c44e, f0bac4f0-502a-4cf5-b5f3-4aaf72ae66f0
- **Evidencias:**
  - RUN15-P07-E1: Inventario con el servicio detenido (`evidencias/v2.6/RUN15/P07/RUN15-P07-E1-captura.jpg`)
  - RUN15-P07-E2: Inventario recuperado (`evidencias/v2.6/RUN15/P07/RUN15-P07-E2-captura.jpg`)
  - RUN15-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P07/RUN15-P07-E3-red.json`)
  - RUN15-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P07/RUN15-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-28T14:54:59-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** ba435f4d-a245-4143-9675-a6a0a1705bda, c9f1918a-0ea6-46cb-a3bf-b3337697f1f7
- **Evidencias:**
  - RUN15-P08-E1: Productos de S01 (available=true) (`evidencias/v2.6/RUN15/P08/RUN15-P08-E1-datos.json`)
  - RUN15-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.6/RUN15/P08/RUN15-P08-E2-captura.jpg`)
  - RUN15-P08-E3: Carta sin el producto 6 (`evidencias/v2.6/RUN15/P08/RUN15-P08-E3-captura.jpg`)
  - RUN15-P08-E4: Producto 6 en MongoDB (`evidencias/v2.6/RUN15/P08/RUN15-P08-E4-datos.json`)
  - RUN15-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P08/RUN15-P08-E5-red.json`)
  - RUN15-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P08/RUN15-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:55:01-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 72f30f28-9ec7-44dd-830f-c31a2f46f67a, 891d4bb5-b777-4f0b-b0a8-060cea1e8baf, c313e2da-11b6-4314-9819-106e6ff0ac67, f7f0bfe4-24db-455d-b96c-3cb35178a5e0
- **Evidencias:**
  - RUN15-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.6/RUN15/P09/RUN15-P09-E1-captura.jpg`)
  - RUN15-P09-E2: Página de pago con el pedido creado (`evidencias/v2.6/RUN15/P09/RUN15-P09-E2-captura.jpg`)
  - RUN15-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.6/RUN15/P09/RUN15-P09-E3-datos.json`)
  - RUN15-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.6/RUN15/P09/RUN15-P09-E4-datos.json`)
  - RUN15-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P09/RUN15-P09-E5-red.json`)
  - RUN15-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P09/RUN15-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:55:03-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** c2767e4e-3da6-4254-a1d0-cbf8d7c8f2bc, c687ca45-88ea-4f6b-8441-d4f1a8671ece
- **Evidencias:**
  - RUN15-P10-E1: Rechazo por falta de stock (`evidencias/v2.6/RUN15/P10/RUN15-P10-E1-captura.jpg`)
  - RUN15-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.6/RUN15/P10/RUN15-P10-E2-datos.json`)
  - RUN15-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P10/RUN15-P10-E3-red.json`)
  - RUN15-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P10/RUN15-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:55:04-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** dedb9739-16dd-4d4c-b42a-6e987c90808e
- **Evidencias:**
  - RUN15-P33-E1: Carrito guardado en el navegador (`evidencias/v2.6/RUN15/P33/RUN15-P33-E1-datos.json`)
  - RUN15-P33-E2: Cantidad limitada a 50 (`evidencias/v2.6/RUN15/P33/RUN15-P33-E2-captura.jpg`)
  - RUN15-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P33/RUN15-P33-E3-red.json`)
  - RUN15-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P33/RUN15-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:55:05-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 52b9cf3b-963c-4a24-a3a8-7dddeef4c8ca, b33f7719-c131-443f-8476-defd3390f1fd, ccc1d813-03a4-4190-ae00-fc32e16ebcdd
- **Evidencias:**
  - RUN15-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.6/RUN15/P11/RUN15-P11-E1-captura.jpg`)
  - RUN15-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.6/RUN15/P11/RUN15-P11-E2-datos.json`)
  - RUN15-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.6/RUN15/P11/RUN15-P11-E3-captura.jpg`)
  - RUN15-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.6/RUN15/P11/RUN15-P11-E4-datos.json`)
  - RUN15-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P11/RUN15-P11-E5-red.json`)
  - RUN15-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P11/RUN15-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:55:08-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN15-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.6/RUN15/P12/RUN15-P12-E1-datos.json`)
  - RUN15-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.6/RUN15/P12/RUN15-P12-E2-datos.json`)
  - RUN15-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P12/RUN15-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:55:09-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 6faab0da-2e4f-48be-8982-24cfbead7299, 88710f2c-17c7-4346-93fb-a3222ecce049
- **Evidencias:**
  - RUN15-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.6/RUN15/P13/RUN15-P13-E1-datos.json`)
  - RUN15-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.6/RUN15/P13/RUN15-P13-E2-captura.jpg`)
  - RUN15-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P13/RUN15-P13-E3-red.json`)
  - RUN15-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P13/RUN15-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:55:10-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 21a83af0-262e-41d6-a298-6e0a12fc442c, 489d1c8b-499b-41c0-a1c1-435b8e024e18
- **Evidencias:**
  - RUN15-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.6/RUN15/P14/RUN15-P14-E1-datos.json`)
  - RUN15-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.6/RUN15/P14/RUN15-P14-E2-captura.jpg`)
  - RUN15-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P14/RUN15-P14-E3-red.json`)
  - RUN15-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P14/RUN15-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:55:12-03:00 · **Duración:** 9.9 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 3f0e3732-7829-45b7-8601-ea997f63c0a3, 57f3abd7-9cde-4883-b2d7-737f268f27a8, d9234942-fc76-4f1e-8dac-9059d8b741c4, ec6c850e-973c-4782-a25f-bfbd969be740
- **Evidencias:**
  - RUN15-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.6/RUN15/P15/RUN15-P15-E1-captura.jpg`)
  - RUN15-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.6/RUN15/P15/RUN15-P15-E2-captura.jpg`)
  - RUN15-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P15/RUN15-P15-E3-red.json`)
  - RUN15-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P15/RUN15-P15-E4-logs.txt`)

## P16 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:55:22-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La respuesta trae el error "Consulta demasiado profunda (máximo 5)" y no trae datos.
- **Resultado observado:**
  - GraphQL rechazó la consulta (HTTP 400): ['Consulta demasiado profunda (máximo 5)'].
- **Identificadores de correlación del frontend:** 104ac1b7-b725-4da2-b54f-58b0630a1ca9, f84cd8b1-7611-44e8-87a4-9caf4715cc91
- **Evidencias:**
  - RUN15-P16-E1: Respuesta de la consulta demasiado profunda (`evidencias/v2.6/RUN15/P16/RUN15-P16-E1-datos.json`)
  - RUN15-P16-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P16/RUN15-P16-E2-red.json`)
  - RUN15-P16-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P16/RUN15-P16-E3-logs.txt`)

## P17 (CA07): Aprobada

- **Inicio:** 2026-11-28T14:55:23-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "El pedido … quedó anulado." S21 200. En MongoDB el pedido queda ANULADO con el motivo y el stock del producto 4 vuelve al valor anterior.
- **Resultado observado:**
  - Preparación: ana tiene el pedido PED-000003 PENDIENTE_PAGO (stock del producto 4 bajó a 48).
  - La pantalla muestra "El pedido PED-000003 quedó anulado." en #aviso-accion-pedido.
  - MongoDB: el pedido quedó ANULADO con su motivo.
  - El stock del producto 4 volvió a 50.
- **Identificadores de correlación del frontend:** 01e51958-b9a1-44df-80eb-23574c32adc2, 19362dbb-dc5d-490b-880f-c86420dcd92b, bfcfa2a6-1ebe-4c1e-b118-ac4bc3049f9b, d153ed24-74ea-4666-aa2f-95e5c8107218, efa04f86-b563-4a99-b70b-8a25ea09f568
- **Evidencias:**
  - RUN15-P17-E1: Pedido anulado (`evidencias/v2.6/RUN15/P17/RUN15-P17-E1-captura.jpg`)
  - RUN15-P17-E2: Pedido y stock después de anular (`evidencias/v2.6/RUN15/P17/RUN15-P17-E2-datos.json`)
  - RUN15-P17-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P17/RUN15-P17-E3-red.json`)
  - RUN15-P17-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P17/RUN15-P17-E4-logs.txt`)

## P18 (CA07): Aprobada

- **Inicio:** 2026-11-28T14:55:24-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** Aviso "Escribe un motivo de al menos 5 caracteres." No se envía S21 y el pedido sigue PENDIENTE_PAGO.
- **Resultado observado:**
  - La pantalla muestra "Escribe un motivo de al menos 5 caracteres." en #aviso-accion-pedido.
  - No se envió S21.
  - El pedido sigue PENDIENTE_PAGO.
- **Identificadores de correlación del frontend:** 398c701a-d825-489e-bcc4-9cf1023d04ef, b2abfbe8-aa90-4fe6-91a3-d448efe4479b
- **Evidencias:**
  - RUN15-P18-E1: Rechazo del motivo corto (`evidencias/v2.6/RUN15/P18/RUN15-P18-E1-captura.jpg`)
  - RUN15-P18-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P18/RUN15-P18-E2-red.json`)
  - RUN15-P18-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P18/RUN15-P18-E3-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:55:26-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run15.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run15.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 46006873-6419-42c2-b55d-f9f63d1b268a, acccfcfe-c997-4619-9881-805d62ef7799, db979b01-d652-4f64-88d5-e9a579df914b
- **Evidencias:**
  - RUN15-P19-E1: Correo verificado (`evidencias/v2.6/RUN15/P19/RUN15-P19-E1-captura.jpg`)
  - RUN15-P19-E2: Usuario y cliente creados (`evidencias/v2.6/RUN15/P19/RUN15-P19-E2-datos.json`)
  - RUN15-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.6/RUN15/P19/RUN15-P19-E3-captura.jpg`)
  - RUN15-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P19/RUN15-P19-E4-red.json`)
  - RUN15-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P19/RUN15-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:55:28-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 1295b4e6-8f67-43a4-a56c-965bcf4eaec9, c188208e-cc9e-4c94-9740-cce20c595709, c840ad65-efcd-47a0-b701-b328268dd323
- **Evidencias:**
  - RUN15-P20-E1: RUT inválido rechazado (`evidencias/v2.6/RUN15/P20/RUN15-P20-E1-captura.jpg`)
  - RUN15-P20-E2: Código inválido rechazado (`evidencias/v2.6/RUN15/P20/RUN15-P20-E2-captura.jpg`)
  - RUN15-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.6/RUN15/P20/RUN15-P20-E3-captura.jpg`)
  - RUN15-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P20/RUN15-P20-E4-red.json`)
  - RUN15-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P20/RUN15-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:55:30-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 641742d2-b8ef-432a-8c6a-177459a0d6cb, 84f6051b-e4f9-45c7-bb1d-12ffb59f454a, ce02cf8a-eb0c-4f0d-825d-297c9c08b36d, d02f9455-44c5-42b3-a165-79e894435246, e9d34d94-ffa0-47a8-a082-7249b33cd70d
- **Evidencias:**
  - RUN15-P21-E1: Datos guardados (`evidencias/v2.6/RUN15/P21/RUN15-P21-E1-captura.jpg`)
  - RUN15-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.6/RUN15/P21/RUN15-P21-E2-captura.jpg`)
  - RUN15-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.6/RUN15/P21/RUN15-P21-E3-datos.json`)
  - RUN15-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P21/RUN15-P21-E4-red.json`)
  - RUN15-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P21/RUN15-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:55:31-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 1ffc1f82-5e5a-4787-8b79-b9067cf6b797, 25cb222a-fa97-4794-82f1-44c7a6440323, 268f9316-3d0e-42fb-822f-1773fe5a2d0b
- **Evidencias:**
  - RUN15-P22-E1: Mi cuenta sin sesión (`evidencias/v2.6/RUN15/P22/RUN15-P22-E1-captura.jpg`)
  - RUN15-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.6/RUN15/P22/RUN15-P22-E2-captura.jpg`)
  - RUN15-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P22/RUN15-P22-E3-red.json`)
  - RUN15-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P22/RUN15-P22-E4-logs.txt`)

## P23 (CA10): Aprobada

- **Inicio:** 2026-11-28T14:55:33-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** Primero: aviso de completar con un correo válido, sin S17. Después: S17 201 y "¡Gracias …! Recibimos tu mensaje…" El mensaje queda en fn_clients.contact_messages.
- **Resultado observado:**
  - La pantalla muestra "Completa todos los campos con un correo válido." en #confirmacion-contacto.
  - No se envió S17 con el correo inválido.
  - La pantalla muestra "¡Gracias Camila! Recibimos tu mensaje" en #confirmacion-contacto.
  - MongoDB guardó el mensaje.
  - S17 respondió 201.
- **Identificadores de correlación del frontend:** e6e0d61d-0fe2-44f4-885c-45eb7a38b022
- **Evidencias:**
  - RUN15-P23-E1: Confirmación del contacto (`evidencias/v2.6/RUN15/P23/RUN15-P23-E1-captura.jpg`)
  - RUN15-P23-E2: Mensaje en fn_clients.contact_messages (`evidencias/v2.6/RUN15/P23/RUN15-P23-E2-datos.json`)
  - RUN15-P23-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P23/RUN15-P23-E3-red.json`)
  - RUN15-P23-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P23/RUN15-P23-E4-logs.txt`)

## P24 (CA11): Aprobada

- **Inicio:** 2026-11-28T14:55:34-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S15 200 y aviso de datos guardados. S16 204 y la fila muestra Activo: No. El login de pedro responde 403.
- **Resultado observado:**
  - La pantalla muestra "Se guardaron los datos de" en #aviso-clientes.
  - MongoDB: la comuna de pedro es Ñuñoa.
  - La pantalla muestra "Se dio de baja a" en #aviso-clientes.
  - La fila de pedro muestra Activo: No.
  - La pantalla muestra "Cuenta deshabilitada" en #error-login-general.
  - Respuestas: [('PUT', 200), ('DELETE', 204), ('POST', 403)].
- **Identificadores de correlación del frontend:** 050a28b9-0c79-4f5c-99e7-d4cad84a902a, 1557fc7c-6598-4c28-93fc-153105e61a8c, 7159a939-d8fc-4164-9b0e-6b25c04504b1, 870a5e9c-8409-4694-9e49-d5d082372884, 9cb2532b-a1dc-4d09-a7a6-4fcd209224d1, bbb63e9c-7ba8-407d-9490-07ed99b023d1, e20f2fa6-2f72-443d-85d9-1c6c335f8b10
- **Evidencias:**
  - RUN15-P24-E1: Cliente editado y dado de baja (`evidencias/v2.6/RUN15/P24/RUN15-P24-E1-captura.jpg`)
  - RUN15-P24-E2: Pedro en clients y users (`evidencias/v2.6/RUN15/P24/RUN15-P24-E2-datos.json`)
  - RUN15-P24-E3: Inicio de sesión de la cuenta dada de baja (`evidencias/v2.6/RUN15/P24/RUN15-P24-E3-captura.jpg`)
  - RUN15-P24-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P24/RUN15-P24-E4-red.json`)
  - RUN15-P24-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P24/RUN15-P24-E5-logs.txt`)

## P25 (CA12): Aprobada

- **Inicio:** 2026-11-28T14:55:35-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** S30 201 y S31 200 con sus avisos. Al entrar, la cuenta llega a despacho.html y ve el enlace Despacho, no Cajero.
- **Resultado observado:**
  - La pantalla muestra "Se creó cajero2.run15.escritorio@frionatural.cl" en #aviso-usuarios.
  - La pantalla muestra "quedó con el perfil despacho" en #aviso-usuarios.
  - MongoDB: el usuario tiene el perfil ['despacho'].
  - La página llega a /despacho.html.
  - La cuenta ve el enlace Despacho y no el de Cajero.
- **Identificadores de correlación del frontend:** 36319ba7-02ba-4399-82c5-8fadaccddad5, 5ea13ac8-0de3-4409-9eeb-ec5b59da0189, 7965a17a-db6c-4772-8fcf-4dc14dd44fea, 7b652a79-557e-407d-a56e-3627ba360c6b, b0882204-429c-48c5-998b-dccdd7564c04, d8b0bc08-aaf7-4794-9632-712c1c27eb1a, ebb1de77-7752-4285-8b62-08e5e0fb5852, fa82d089-74a0-48d8-9208-c69ec37e2f97, fc42398c-63a8-4992-879e-8dd9902dab50
- **Evidencias:**
  - RUN15-P25-E1: Usuario creado y con perfil cambiado (`evidencias/v2.6/RUN15/P25/RUN15-P25-E1-captura.jpg`)
  - RUN15-P25-E2: Usuario en fn_auth.users (`evidencias/v2.6/RUN15/P25/RUN15-P25-E2-datos.json`)
  - RUN15-P25-E3: La cuenta nueva entra con el perfil despacho (`evidencias/v2.6/RUN15/P25/RUN15-P25-E3-captura.jpg`)
  - RUN15-P25-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P25/RUN15-P25-E4-red.json`)
  - RUN15-P25-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P25/RUN15-P25-E5-logs.txt`)

## P26 (CA12): Aprobada

- **Inicio:** 2026-11-28T14:55:38-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** Mensaje "Tu cuenta no tiene permiso para ver esta página." La API responde 403.
- **Resultado observado:**
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-administracion.
  - S29 forzado desde la consola respondió 403.
- **Identificadores de correlación del frontend:** 96fafc49-1a4d-4190-bad3-a5b3fd8fb429
- **Evidencias:**
  - RUN15-P26-E1: Administración vista por un cliente (`evidencias/v2.6/RUN15/P26/RUN15-P26-E1-captura.jpg`)
  - RUN15-P26-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P26/RUN15-P26-E2-red.json`)
  - RUN15-P26-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P26/RUN15-P26-E3-logs.txt`)

## P27 (CA13): Aprobada

- **Inicio:** 2026-11-28T14:55:39-03:00 · **Duración:** 3.0 s
- **Resultado esperado:** En menos de 5 s aparece el evento del pedido y la fila en la tabla. S22 200 y el pedido queda EN_PREPARACION en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Preparación: ana pagó el pedido PED-000005 (pedido y aviso por la API).
  - El evento PAGADO de PED-000005 apareció en el panel en 1.18 s.
  - La pantalla muestra "El pedido PED-000005 pasó a EN_PREPARACION." en #aviso-despacho.
  - MongoDB: el pedido quedó EN_PREPARACION.
- **Identificadores de correlación del frontend:** 593ba2e1-5c8f-4917-9844-7ebd1b5a0b0a, aefaf7ed-72ab-430b-8b75-826c67e9e695, b664b9f4-d361-49fe-bb21-0b284bcbe0a9, cb49f859-27dd-4a10-9d24-a6fb1dd3fcd9, e2e2abfa-dfa6-4caf-9ad1-ceb9938d17e0, e8828756-72ba-404a-a145-6947cea7db6f
- **Evidencias:**
  - RUN15-P27-E1: Pedido recibido en vivo en el panel de despacho (`evidencias/v2.6/RUN15/P27/RUN15-P27-E1-captura.jpg`)
  - RUN15-P27-E2: Pedido en MongoDB después de avanzar (`evidencias/v2.6/RUN15/P27/RUN15-P27-E2-datos.json`)
  - RUN15-P27-E3: Pedido en preparación (`evidencias/v2.6/RUN15/P27/RUN15-P27-E3-captura.jpg`)
  - RUN15-P27-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P27/RUN15-P27-E4-red.json`)
  - RUN15-P27-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P27/RUN15-P27-E5-logs.txt`)

## P28 (CA13): Aprobada

- **Inicio:** 2026-11-28T14:55:42-03:00 · **Duración:** 6.5 s
- **Resultado esperado:** El indicador vuelve a "En vivo" después de la reconexión. El evento del pedido nuevo aparece sin recargar la página.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Se reinició el contenedor orders.
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - El evento del pedido PED-000006 llegó sin recargar la página.
- **Identificadores de correlación del frontend:** 7aba1a16-c296-4545-a2ff-c35bc0c70681, c30be8f5-6fd7-4578-ab9e-2fdf19bb6951, e17d7322-848f-4f26-aeee-ef41f20ae98e, ecfb0a1f-a8de-47e4-9ab4-3020437748fc
- **Evidencias:**
  - RUN15-P28-E1: Panel reconectado y recibiendo eventos (`evidencias/v2.6/RUN15/P28/RUN15-P28-E1-captura.jpg`)
  - RUN15-P28-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P28/RUN15-P28-E2-red.json`)
  - RUN15-P28-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P28/RUN15-P28-E3-logs.txt`)

## P29 (CA14): Aprobada

- **Inicio:** 2026-11-28T14:55:48-03:00 · **Duración:** 2.5 s
- **Resultado esperado:** S23 201 con neto + IVA = total. La segunda emisión devuelve el mismo número. Ana ve la boleta con el mismo número.
- **Resultado observado:**
  - La pantalla muestra "del pedido PED-000001" en #aviso-cajero.
  - La segunda emisión devolvió la misma boleta N° 1.
  - MongoDB: una boleta con neto 10252 + IVA 1948 = 12200.
  - La pantalla muestra "Boleta N° 1" en #aviso-accion-pedido.
- **Identificadores de correlación del frontend:** 5b31076b-c249-4d1e-81bc-ce9d1c095435, 661700ca-67bc-447e-a220-f6566441ac29, 7a7aff2a-206e-439b-9581-ce834cfadbed, 8eed3277-f32a-4105-8143-b6cad6a0f39e, 9a178afd-94ac-4e6e-8576-116fb23e7876, fa376813-7ceb-496d-a426-dad6726ee2e3
- **Evidencias:**
  - RUN15-P29-E1: Boleta emitida (`evidencias/v2.6/RUN15/P29/RUN15-P29-E1-captura.jpg`)
  - RUN15-P29-E2: Boletas del pedido en fn_orders.receipts (`evidencias/v2.6/RUN15/P29/RUN15-P29-E2-datos.json`)
  - RUN15-P29-E3: Ana ve la boleta en Mis pedidos (`evidencias/v2.6/RUN15/P29/RUN15-P29-E3-captura.jpg`)
  - RUN15-P29-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P29/RUN15-P29-E4-red.json`)
  - RUN15-P29-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P29/RUN15-P29-E5-logs.txt`)

## P30 (CA15): Aprobada

- **Inicio:** 2026-11-28T14:55:51-03:00 · **Duración:** 7.4 s
- **Resultado esperado:** El total coincide con la suma de los pedidos pagados en MongoDB y se muestra la frescura. El cajero ve "Tu cuenta no tiene permiso para ver esta página." y S25 responde 403.
- **Resultado observado:**
  - El total del reporte (23900) coincide con la suma en MongoDB (23900).
  - La pantalla muestra "Datos procesados hasta el evento" en #reporte-frescura.
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-reporte.
  - S25 pedido por el cajero respondió 403.
- **Identificadores de correlación del frontend:** 111822c9-da49-48b3-ab39-3c168fc8a4fe, 5bc36338-7bb0-4bbb-8ecd-6a233d2a32d4
- **Evidencias:**
  - RUN15-P30-E1: Pedidos vendidos del mes en fn_orders.orders (`evidencias/v2.6/RUN15/P30/RUN15-P30-E1-datos.json`)
  - RUN15-P30-E2: Reporte del dueño (`evidencias/v2.6/RUN15/P30/RUN15-P30-E2-captura.jpg`)
  - RUN15-P30-E3: Reporte visto por el cajero (`evidencias/v2.6/RUN15/P30/RUN15-P30-E3-captura.jpg`)
  - RUN15-P30-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P30/RUN15-P30-E4-red.json`)
  - RUN15-P30-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P30/RUN15-P30-E5-logs.txt`)

## P32 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:55:58-03:00 · **Duración:** 2.8 s
- **Resultado esperado:** Después de 20 intentos el gateway responde 429 "Demasiadas solicitudes, intenta en un minuto" y la interfaz lo muestra.
- **Resultado observado:**
  - La pantalla muestra "Demasiadas solicitudes, intenta en un minuto" en #error-login-general.
  - Respuestas de S07: 9 veces 401 y 1 veces 429.
  - El gateway respondió 429 al superar el límite.
- **Identificadores de correlación del frontend:** 04e24536-799a-47ac-8d91-73815911afb1, 2780a9b8-7788-49a4-874e-be32f7a81b31, 33129d77-c4d8-4524-9565-cbb1374834fe, 68dea23a-07dc-4c79-95ec-89c141000111, 6d02489e-62e8-40ff-b4ed-7f002ecb9ab4, 7c55226a-d400-4fb7-aee2-90456c8d88a6, a6a51093-97f5-437a-8688-b45f65603444, b912fd24-b9f1-4958-86c8-56f961963576, c93faeb4-7503-4d97-adfd-77090ce8b382, e42f20cb-d408-4c22-b1b7-b2fa3d3b180a
- **Evidencias:**
  - RUN15-P32-E1: Límite de intentos de inicio de sesión (`evidencias/v2.6/RUN15/P32/RUN15-P32-E1-captura.jpg`)
  - RUN15-P32-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN15/P32/RUN15-P32-E2-red.json`)
  - RUN15-P32-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN15/P32/RUN15-P32-E3-logs.txt`)
