# Registro de la ejecución RUN12

| Campo | Valor |
|---|---|
| Ejecución | RUN12 |
| Fecha y hora de inicio | 2026-11-27T00:10:12-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.5 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-27T00:11:09-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:10:13-03:00 · **Duración:** 2.2 s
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
- **Identificadores de correlación del frontend:** 02441e80-c75f-4e15-a07b-54b888048178, 0fa5692c-63b3-4cc4-a831-b63243878d59, 38c088d6-358d-4def-8e59-e4977ee081a8, a2206131-464c-4aed-b021-16360303b749
- **Evidencias:**
  - RUN12-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.5/RUN12/P01/RUN12-P01-E1-captura.jpg`)
  - RUN12-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.5/RUN12/P01/RUN12-P01-E2-captura.jpg`)
  - RUN12-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P01/RUN12-P01-E3-red.json`)
  - RUN12-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P01/RUN12-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:10:15-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** c9e211ab-2769-48a6-b581-309d15f9f71e
- **Evidencias:**
  - RUN12-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.5/RUN12/P02/RUN12-P02-E1-captura.jpg`)
  - RUN12-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P02/RUN12-P02-E2-red.json`)
  - RUN12-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P02/RUN12-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:10:16-03:00 · **Duración:** 5.9 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 47afd9cf-8302-47c2-a067-a38af1083d27, 53aa34a8-a042-4352-aaf8-cbdf3ca1d9e2, 72ed41b6-10a6-43ca-873a-2128a5426324, 83f61b60-698b-4437-ab83-fda626293b5e, 8644a834-9f3c-4ed3-bc91-f14cf5f619ef, faddf676-e41b-4a54-a244-2e41cbc2c4c7
- **Evidencias:**
  - RUN12-P03-E1: Inventario antes del cambio (`evidencias/v2.5/RUN12/P03/RUN12-P03-E1-captura.jpg`)
  - RUN12-P03-E2: Inventario después de recargar (`evidencias/v2.5/RUN12/P03/RUN12-P03-E2-captura.jpg`)
  - RUN12-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.5/RUN12/P03/RUN12-P03-E3-datos.json`)
  - RUN12-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P03/RUN12-P03-E4-red.json`)
  - RUN12-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P03/RUN12-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:10:22-03:00 · **Duración:** 3.9 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 29c2ee9e-8a5b-4e27-998b-a81804cc5f58, 34f86347-33ed-49fa-b48a-51796e17627d, 60603683-2f63-43d4-b54c-97dd25a0f99d, 6ed7e45c-2bfa-4088-820a-97bedd9b8b39, ad7559fc-945d-41df-a84d-bd6f514e1bce, e7aabc87-cba2-46b6-ae3c-9ab650f3282a, e9cdff13-cc4a-4957-a890-7703bdd62266
- **Evidencias:**
  - RUN12-P04-E1: Producto agregado (`evidencias/v2.5/RUN12/P04/RUN12-P04-E1-captura.jpg`)
  - RUN12-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.5/RUN12/P04/RUN12-P04-E2-datos.json`)
  - RUN12-P04-E3: Producto eliminado (`evidencias/v2.5/RUN12/P04/RUN12-P04-E3-captura.jpg`)
  - RUN12-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.5/RUN12/P04/RUN12-P04-E4-datos.json`)
  - RUN12-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P04/RUN12-P04-E5-red.json`)
  - RUN12-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P04/RUN12-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:10:25-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 07db9219-4aad-4a63-8422-1307e6e247aa, 73b34cbd-034d-4ad4-a290-241223eb4e92
- **Evidencias:**
  - RUN12-P05-E1: Inventario visto por el dueño (`evidencias/v2.5/RUN12/P05/RUN12-P05-E1-captura.jpg`)
  - RUN12-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P05/RUN12-P05-E2-red.json`)
  - RUN12-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P05/RUN12-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:10:27-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 2fb2306f-2d1f-43a9-92dd-a12f435627be
- **Evidencias:**
  - RUN12-P06-E1: Aviso de stock inválido (`evidencias/v2.5/RUN12/P06/RUN12-P06-E1-captura.jpg`)
  - RUN12-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P06/RUN12-P06-E2-red.json`)
  - RUN12-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P06/RUN12-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:10:28-03:00 · **Duración:** 10.5 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 38031e04-7054-4c98-88c5-2923702e81a3, 92898fd2-bb30-4f29-bce7-94b9845f2f56, abb1f4e5-20aa-442f-90c5-3c7cf2a5dca7
- **Evidencias:**
  - RUN12-P07-E1: Inventario con el servicio detenido (`evidencias/v2.5/RUN12/P07/RUN12-P07-E1-captura.jpg`)
  - RUN12-P07-E2: Inventario recuperado (`evidencias/v2.5/RUN12/P07/RUN12-P07-E2-captura.jpg`)
  - RUN12-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P07/RUN12-P07-E3-red.json`)
  - RUN12-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P07/RUN12-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-27T00:10:38-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 51d29898-090b-4906-a4bc-f420e000b4fd, 92bd150c-6824-41b4-8997-700e8a4f103d
- **Evidencias:**
  - RUN12-P08-E1: Productos de S01 (available=true) (`evidencias/v2.5/RUN12/P08/RUN12-P08-E1-datos.json`)
  - RUN12-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.5/RUN12/P08/RUN12-P08-E2-captura.jpg`)
  - RUN12-P08-E3: Carta sin el producto 6 (`evidencias/v2.5/RUN12/P08/RUN12-P08-E3-captura.jpg`)
  - RUN12-P08-E4: Producto 6 en MongoDB (`evidencias/v2.5/RUN12/P08/RUN12-P08-E4-datos.json`)
  - RUN12-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P08/RUN12-P08-E5-red.json`)
  - RUN12-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P08/RUN12-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:10:41-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 04f5251f-2968-4f57-96e0-b6a349099c86, 33aa6dda-dd7c-4868-93f0-554a9040ba07, 86e5349c-dbcc-4bd5-9997-e3d721e08b42, c78ecbb7-8b7f-414f-bdff-63be868fd92b
- **Evidencias:**
  - RUN12-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.5/RUN12/P09/RUN12-P09-E1-captura.jpg`)
  - RUN12-P09-E2: Página de pago con el pedido creado (`evidencias/v2.5/RUN12/P09/RUN12-P09-E2-captura.jpg`)
  - RUN12-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.5/RUN12/P09/RUN12-P09-E3-datos.json`)
  - RUN12-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.5/RUN12/P09/RUN12-P09-E4-datos.json`)
  - RUN12-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P09/RUN12-P09-E5-red.json`)
  - RUN12-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P09/RUN12-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:10:42-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 4651bfea-49f9-455d-8bbb-88d775101a5e, baef2ba8-6b0c-42b4-87e1-3b43038363d9
- **Evidencias:**
  - RUN12-P10-E1: Rechazo por falta de stock (`evidencias/v2.5/RUN12/P10/RUN12-P10-E1-captura.jpg`)
  - RUN12-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.5/RUN12/P10/RUN12-P10-E2-datos.json`)
  - RUN12-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P10/RUN12-P10-E3-red.json`)
  - RUN12-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P10/RUN12-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:10:44-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 3fa9cfaa-44cd-4b28-b1fa-162377e7348c
- **Evidencias:**
  - RUN12-P33-E1: Carrito guardado en el navegador (`evidencias/v2.5/RUN12/P33/RUN12-P33-E1-datos.json`)
  - RUN12-P33-E2: Cantidad limitada a 50 (`evidencias/v2.5/RUN12/P33/RUN12-P33-E2-captura.jpg`)
  - RUN12-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P33/RUN12-P33-E3-red.json`)
  - RUN12-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P33/RUN12-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:10:45-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 0baeb8b0-336f-449a-946f-1bb649f83a09, 69347a97-f77e-4cc6-9fc7-66c20de53b5d, 8ff5a8a1-7556-4d79-a02d-4a31de0d2cda
- **Evidencias:**
  - RUN12-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.5/RUN12/P11/RUN12-P11-E1-captura.jpg`)
  - RUN12-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.5/RUN12/P11/RUN12-P11-E2-datos.json`)
  - RUN12-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.5/RUN12/P11/RUN12-P11-E3-captura.jpg`)
  - RUN12-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.5/RUN12/P11/RUN12-P11-E4-datos.json`)
  - RUN12-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P11/RUN12-P11-E5-red.json`)
  - RUN12-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P11/RUN12-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:10:48-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN12-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.5/RUN12/P12/RUN12-P12-E1-datos.json`)
  - RUN12-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.5/RUN12/P12/RUN12-P12-E2-datos.json`)
  - RUN12-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P12/RUN12-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:10:49-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 81fca6a7-98f8-4dca-9014-61a0262aec6b, c809ebb9-9300-49de-8a6a-ac9e37ff85a5
- **Evidencias:**
  - RUN12-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.5/RUN12/P13/RUN12-P13-E1-datos.json`)
  - RUN12-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.5/RUN12/P13/RUN12-P13-E2-captura.jpg`)
  - RUN12-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P13/RUN12-P13-E3-red.json`)
  - RUN12-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P13/RUN12-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:10:50-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 521a48d6-fb4d-4038-aab5-4be21c95e003, def955db-cf1a-4191-8aa6-8dd462ecb548
- **Evidencias:**
  - RUN12-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.5/RUN12/P14/RUN12-P14-E1-datos.json`)
  - RUN12-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.5/RUN12/P14/RUN12-P14-E2-captura.jpg`)
  - RUN12-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P14/RUN12-P14-E3-red.json`)
  - RUN12-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P14/RUN12-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:10:52-03:00 · **Duración:** 9.8 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 653aa1e9-fe37-4c91-8c40-698c0fbe7816, 72cb8626-9ee7-482e-8fb0-372737adac1c, d7335367-e53e-4aa6-968c-b043f4bb1e6b, ff805833-d959-436b-934a-a083d1f0b3ee
- **Evidencias:**
  - RUN12-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.5/RUN12/P15/RUN12-P15-E1-captura.jpg`)
  - RUN12-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.5/RUN12/P15/RUN12-P15-E2-captura.jpg`)
  - RUN12-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P15/RUN12-P15-E3-red.json`)
  - RUN12-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P15/RUN12-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:11:02-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run12.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run12.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 02b8142f-37b7-4657-ab73-fe77f433a742, a208f4ec-cd6f-414c-a5cf-21345965a8ff, faff6d7b-a967-4de6-ad72-d785790be5c8
- **Evidencias:**
  - RUN12-P19-E1: Correo verificado (`evidencias/v2.5/RUN12/P19/RUN12-P19-E1-captura.jpg`)
  - RUN12-P19-E2: Usuario y cliente creados (`evidencias/v2.5/RUN12/P19/RUN12-P19-E2-datos.json`)
  - RUN12-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.5/RUN12/P19/RUN12-P19-E3-captura.jpg`)
  - RUN12-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P19/RUN12-P19-E4-red.json`)
  - RUN12-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P19/RUN12-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:11:04-03:00 · **Duración:** 2.1 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 468e3efa-dce0-43e8-b94e-61f26399c726, 4ae2b38d-b26e-4a94-aa53-4f234b74c754, f00e2600-707b-4f6d-9b32-5857014daca4
- **Evidencias:**
  - RUN12-P20-E1: RUT inválido rechazado (`evidencias/v2.5/RUN12/P20/RUN12-P20-E1-captura.jpg`)
  - RUN12-P20-E2: Código inválido rechazado (`evidencias/v2.5/RUN12/P20/RUN12-P20-E2-captura.jpg`)
  - RUN12-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.5/RUN12/P20/RUN12-P20-E3-captura.jpg`)
  - RUN12-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P20/RUN12-P20-E4-red.json`)
  - RUN12-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P20/RUN12-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:11:06-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 0cc90f47-de2a-4856-9843-005dbd590d78, 4e9a7a07-cd69-4e86-ad36-15932ed68901, 56508d57-2abf-4545-9def-f8fd69503a42, ccdaf256-bba1-4061-b182-f028f081212f, d5802c9b-ada1-411e-94b0-ba3f5f47d173
- **Evidencias:**
  - RUN12-P21-E1: Datos guardados (`evidencias/v2.5/RUN12/P21/RUN12-P21-E1-captura.jpg`)
  - RUN12-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.5/RUN12/P21/RUN12-P21-E2-captura.jpg`)
  - RUN12-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.5/RUN12/P21/RUN12-P21-E3-datos.json`)
  - RUN12-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P21/RUN12-P21-E4-red.json`)
  - RUN12-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P21/RUN12-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:11:08-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 1a77e1db-30a8-4dac-b6bd-ba2ce2d09128, 320daa51-e6e1-4b56-96b4-bdd2ccf4e267, 5ab1327b-56b8-4bb3-86fd-c4b9a1a828bf
- **Evidencias:**
  - RUN12-P22-E1: Mi cuenta sin sesión (`evidencias/v2.5/RUN12/P22/RUN12-P22-E1-captura.jpg`)
  - RUN12-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.5/RUN12/P22/RUN12-P22-E2-captura.jpg`)
  - RUN12-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN12/P22/RUN12-P22-E3-red.json`)
  - RUN12-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN12/P22/RUN12-P22-E4-logs.txt`)
