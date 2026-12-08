# Registro de la ejecución RUN07

| Campo | Valor |
|---|---|
| Ejecución | RUN07 |
| Fecha y hora de inicio | 2026-11-26T23:57:06-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.4 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-26T23:58:03-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:57:06-03:00 · **Duración:** 2.3 s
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
- **Identificadores de correlación del frontend:** 33805e87-1207-45d8-9846-6953c286747a, 9126f6d3-08c5-4461-90ec-c7ca796541b1, e324997b-f1b1-45c5-80d0-afe91489ead9, fe92b332-de14-4d8d-bc32-f40f203fe587
- **Evidencias:**
  - RUN07-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.4/RUN07/P01/RUN07-P01-E1-captura.jpg`)
  - RUN07-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.4/RUN07/P01/RUN07-P01-E2-captura.jpg`)
  - RUN07-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P01/RUN07-P01-E3-red.json`)
  - RUN07-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P01/RUN07-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:57:08-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 0914beca-a6fa-43bf-9422-3ec255f2de27
- **Evidencias:**
  - RUN07-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.4/RUN07/P02/RUN07-P02-E1-captura.jpg`)
  - RUN07-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P02/RUN07-P02-E2-red.json`)
  - RUN07-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P02/RUN07-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:57:09-03:00 · **Duración:** 5.9 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 24ef7e2a-06bf-47d3-9532-77e4f6a4ac11, 3d23e2e2-8a85-41a8-ba88-745e28c65e27, 8b634741-15f5-4550-9a6e-ed998aaf3566, 99389880-4bdf-45cc-aadc-43bd975ba484, aea1702a-8bf9-4ed2-bf9b-b578eab6aea3, e4ac725d-8a2e-466a-abf6-b1f6823dc801
- **Evidencias:**
  - RUN07-P03-E1: Inventario antes del cambio (`evidencias/v2.4/RUN07/P03/RUN07-P03-E1-captura.jpg`)
  - RUN07-P03-E2: Inventario después de recargar (`evidencias/v2.4/RUN07/P03/RUN07-P03-E2-captura.jpg`)
  - RUN07-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.4/RUN07/P03/RUN07-P03-E3-datos.json`)
  - RUN07-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P03/RUN07-P03-E4-red.json`)
  - RUN07-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P03/RUN07-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:57:15-03:00 · **Duración:** 2.9 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 0e3b6161-af7e-4ee1-9f2e-9a0a05fb2ff2, 19927f84-69a0-42ec-b9ed-25c6276927b1, 4185d17b-3a05-47f1-a29b-8d61b50516f2, 756e97bf-90bd-4e01-abb6-637d6857238a, aba87ead-69ad-4e1d-aad3-88ddce477772, e5789500-059b-46ae-acae-94f0f2221595, f9462c15-8772-45f0-8310-9ae01a29b6af
- **Evidencias:**
  - RUN07-P04-E1: Producto agregado (`evidencias/v2.4/RUN07/P04/RUN07-P04-E1-captura.jpg`)
  - RUN07-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.4/RUN07/P04/RUN07-P04-E2-datos.json`)
  - RUN07-P04-E3: Producto eliminado (`evidencias/v2.4/RUN07/P04/RUN07-P04-E3-captura.jpg`)
  - RUN07-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.4/RUN07/P04/RUN07-P04-E4-datos.json`)
  - RUN07-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P04/RUN07-P04-E5-red.json`)
  - RUN07-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P04/RUN07-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:57:18-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 19fa30c9-fc03-4749-b6b5-a8768ca19f38, 630a35ce-cc2d-4ceb-b53a-a99da3f720a3
- **Evidencias:**
  - RUN07-P05-E1: Inventario visto por el dueño (`evidencias/v2.4/RUN07/P05/RUN07-P05-E1-captura.jpg`)
  - RUN07-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P05/RUN07-P05-E2-red.json`)
  - RUN07-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P05/RUN07-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:57:19-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** fb11d591-38f3-447a-a120-e0cca474dc3c
- **Evidencias:**
  - RUN07-P06-E1: Aviso de stock inválido (`evidencias/v2.4/RUN07/P06/RUN07-P06-E1-captura.jpg`)
  - RUN07-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P06/RUN07-P06-E2-red.json`)
  - RUN07-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P06/RUN07-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:57:21-03:00 · **Duración:** 10.4 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 0f2e49d0-dbb7-4090-a262-daa9385821b3, 19ccbde1-1ebc-4be2-89ec-9f8e4f2142b4, d7380e23-4df7-4171-9fca-56936d163145
- **Evidencias:**
  - RUN07-P07-E1: Inventario con el servicio detenido (`evidencias/v2.4/RUN07/P07/RUN07-P07-E1-captura.jpg`)
  - RUN07-P07-E2: Inventario recuperado (`evidencias/v2.4/RUN07/P07/RUN07-P07-E2-captura.jpg`)
  - RUN07-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P07/RUN07-P07-E3-red.json`)
  - RUN07-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P07/RUN07-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:57:32-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 11c933ba-a195-435f-9218-63442fa3f240, 2980aa99-3069-4ea2-84b7-5a917b5e6a52
- **Evidencias:**
  - RUN07-P08-E1: Productos de S01 (available=true) (`evidencias/v2.4/RUN07/P08/RUN07-P08-E1-datos.json`)
  - RUN07-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.4/RUN07/P08/RUN07-P08-E2-captura.jpg`)
  - RUN07-P08-E3: Carta sin el producto 6 (`evidencias/v2.4/RUN07/P08/RUN07-P08-E3-captura.jpg`)
  - RUN07-P08-E4: Producto 6 en MongoDB (`evidencias/v2.4/RUN07/P08/RUN07-P08-E4-datos.json`)
  - RUN07-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P08/RUN07-P08-E5-red.json`)
  - RUN07-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P08/RUN07-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:57:34-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 3c78c6a7-df4f-4f2e-a096-4e4ca1c475b2, 62fe1589-cc62-46de-aea2-b8f38ccd1b22, f28e503a-d0ab-48a3-928d-0e0cf67026cc, f4b3bdc5-fd66-4ba2-af7e-3e8ccee4bf13
- **Evidencias:**
  - RUN07-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.4/RUN07/P09/RUN07-P09-E1-captura.jpg`)
  - RUN07-P09-E2: Página de pago con el pedido creado (`evidencias/v2.4/RUN07/P09/RUN07-P09-E2-captura.jpg`)
  - RUN07-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.4/RUN07/P09/RUN07-P09-E3-datos.json`)
  - RUN07-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.4/RUN07/P09/RUN07-P09-E4-datos.json`)
  - RUN07-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P09/RUN07-P09-E5-red.json`)
  - RUN07-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P09/RUN07-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:57:36-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 2ad942ed-d6f5-42c0-8e88-8668c370ef84, 49dc11e0-9c31-43d9-bfbd-41fdeb057817
- **Evidencias:**
  - RUN07-P10-E1: Rechazo por falta de stock (`evidencias/v2.4/RUN07/P10/RUN07-P10-E1-captura.jpg`)
  - RUN07-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.4/RUN07/P10/RUN07-P10-E2-datos.json`)
  - RUN07-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P10/RUN07-P10-E3-red.json`)
  - RUN07-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P10/RUN07-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:57:38-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 55405ed3-94bc-4bf7-83cc-5330d5ef7911
- **Evidencias:**
  - RUN07-P33-E1: Carrito guardado en el navegador (`evidencias/v2.4/RUN07/P33/RUN07-P33-E1-datos.json`)
  - RUN07-P33-E2: Cantidad limitada a 50 (`evidencias/v2.4/RUN07/P33/RUN07-P33-E2-captura.jpg`)
  - RUN07-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P33/RUN07-P33-E3-red.json`)
  - RUN07-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P33/RUN07-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:57:39-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 368f4245-0a1b-444e-b7ac-5b65db4213bf, a6040cb3-cfea-47ea-be9f-d16d933b0230, ce955e91-8c4c-4fe2-905e-d52ba0eada4c
- **Evidencias:**
  - RUN07-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.4/RUN07/P11/RUN07-P11-E1-captura.jpg`)
  - RUN07-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.4/RUN07/P11/RUN07-P11-E2-datos.json`)
  - RUN07-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.4/RUN07/P11/RUN07-P11-E3-captura.jpg`)
  - RUN07-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.4/RUN07/P11/RUN07-P11-E4-datos.json`)
  - RUN07-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P11/RUN07-P11-E5-red.json`)
  - RUN07-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P11/RUN07-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:57:42-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN07-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.4/RUN07/P12/RUN07-P12-E1-datos.json`)
  - RUN07-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.4/RUN07/P12/RUN07-P12-E2-datos.json`)
  - RUN07-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P12/RUN07-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:57:43-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 449eaac4-ab34-4767-9e74-1632b9a9d083, 9eafd613-5b19-468e-9f04-8a5d05eea457
- **Evidencias:**
  - RUN07-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.4/RUN07/P13/RUN07-P13-E1-datos.json`)
  - RUN07-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.4/RUN07/P13/RUN07-P13-E2-captura.jpg`)
  - RUN07-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P13/RUN07-P13-E3-red.json`)
  - RUN07-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P13/RUN07-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:57:44-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** e8f67a1e-b155-4d6b-a358-c78dd3f8dc8f, f6f02edf-293c-4409-9221-70c3c4ac99e7
- **Evidencias:**
  - RUN07-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.4/RUN07/P14/RUN07-P14-E1-datos.json`)
  - RUN07-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.4/RUN07/P14/RUN07-P14-E2-captura.jpg`)
  - RUN07-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P14/RUN07-P14-E3-red.json`)
  - RUN07-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P14/RUN07-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:57:46-03:00 · **Duración:** 9.9 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 5647eb6f-dd87-474a-a7dc-40f66650b74a, 60011958-9f45-4ff8-b332-4e186d6dcf3b, a1a5d821-058b-41cf-9d4e-d2b3573e09de, bb8cc61d-4f59-4441-82f8-2c998fe23968
- **Evidencias:**
  - RUN07-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.4/RUN07/P15/RUN07-P15-E1-captura.jpg`)
  - RUN07-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.4/RUN07/P15/RUN07-P15-E2-captura.jpg`)
  - RUN07-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P15/RUN07-P15-E3-red.json`)
  - RUN07-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P15/RUN07-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:57:56-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run07.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run07.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 6d09291f-dd69-4175-b9f7-bb40f0ef510a, a4e40cf8-4902-4bf4-846d-0292084ec347, e9513b2e-30e8-4083-8898-f713646177c7
- **Evidencias:**
  - RUN07-P19-E1: Correo verificado (`evidencias/v2.4/RUN07/P19/RUN07-P19-E1-captura.jpg`)
  - RUN07-P19-E2: Usuario y cliente creados (`evidencias/v2.4/RUN07/P19/RUN07-P19-E2-datos.json`)
  - RUN07-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.4/RUN07/P19/RUN07-P19-E3-captura.jpg`)
  - RUN07-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P19/RUN07-P19-E4-red.json`)
  - RUN07-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P19/RUN07-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:57:58-03:00 · **Duración:** 2.1 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 303cf32c-3dd8-4fd7-837e-bd1d6afb893e, 7e0d7923-40e1-4a60-8da9-798a94645739, b13b6f04-b814-4193-b788-39f63359445b
- **Evidencias:**
  - RUN07-P20-E1: RUT inválido rechazado (`evidencias/v2.4/RUN07/P20/RUN07-P20-E1-captura.jpg`)
  - RUN07-P20-E2: Código inválido rechazado (`evidencias/v2.4/RUN07/P20/RUN07-P20-E2-captura.jpg`)
  - RUN07-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.4/RUN07/P20/RUN07-P20-E3-captura.jpg`)
  - RUN07-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P20/RUN07-P20-E4-red.json`)
  - RUN07-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P20/RUN07-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:58:00-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 24523a03-ca2d-4119-8f09-35ca52f2c35a, 44330696-5929-472d-9cf0-472c2583d198, 6d0f4bd6-6dce-4278-aed6-ba9be28188e0, bc14307c-9151-4caf-ade9-415001ed41e5, fe4a2dcf-d5aa-41b5-a26a-0c24da1a7143
- **Evidencias:**
  - RUN07-P21-E1: Datos guardados (`evidencias/v2.4/RUN07/P21/RUN07-P21-E1-captura.jpg`)
  - RUN07-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.4/RUN07/P21/RUN07-P21-E2-captura.jpg`)
  - RUN07-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.4/RUN07/P21/RUN07-P21-E3-datos.json`)
  - RUN07-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P21/RUN07-P21-E4-red.json`)
  - RUN07-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P21/RUN07-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:58:01-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 1b99b98c-092c-4e92-b0aa-ecc517f203c0, 4f18b599-8284-4f4b-af14-8fc4065c6d5e, 51fad264-5b47-490c-b177-7dd11657c5af
- **Evidencias:**
  - RUN07-P22-E1: Mi cuenta sin sesión (`evidencias/v2.4/RUN07/P22/RUN07-P22-E1-captura.jpg`)
  - RUN07-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.4/RUN07/P22/RUN07-P22-E2-captura.jpg`)
  - RUN07-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN07/P22/RUN07-P22-E3-red.json`)
  - RUN07-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN07/P22/RUN07-P22-E4-logs.txt`)
