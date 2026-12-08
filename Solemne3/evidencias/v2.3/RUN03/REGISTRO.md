# Registro de la ejecución RUN03

| Campo | Valor |
|---|---|
| Ejecución | RUN03 |
| Fecha y hora de inicio | 2026-11-26T23:37:37-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.3 con cambios sin registrar |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-26T23:38:33-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:37:37-03:00 · **Duración:** 2.1 s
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
- **Identificadores de correlación del frontend:** 1526a469-2c43-4a91-9491-5a433b8e3b84, 649c9421-06b1-4946-9c00-d38c4f32a6f9, 6f245375-e6fe-454d-a294-9953382a80d7, 7c0bcd6d-6ece-4712-9a09-2d1c4fc2934f
- **Evidencias:**
  - RUN03-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.3/RUN03/P01/RUN03-P01-E1-captura.jpg`)
  - RUN03-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.3/RUN03/P01/RUN03-P01-E2-captura.jpg`)
  - RUN03-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P01/RUN03-P01-E3-red.json`)
  - RUN03-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P01/RUN03-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:37:40-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 530108a1-d715-49ce-9ce5-4e51e6c1fb69
- **Evidencias:**
  - RUN03-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.3/RUN03/P02/RUN03-P02-E1-captura.jpg`)
  - RUN03-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P02/RUN03-P02-E2-red.json`)
  - RUN03-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P02/RUN03-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:37:40-03:00 · **Duración:** 2.8 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 06bf9c2a-02cf-4856-add9-9287bee74173, 346a9b23-6014-4bf2-9664-cd135a85ec60, 3a9276cb-78f7-419d-bdcb-09a56bd1ed01, 8b9e2cdc-ca0f-4a2e-afa6-974877f1b8c5, 91d63eb6-8aae-4da5-8bc2-6f6489dcc1ca, b5e02edb-7b12-4251-8109-f0c3b270b027
- **Evidencias:**
  - RUN03-P03-E1: Inventario antes del cambio (`evidencias/v2.3/RUN03/P03/RUN03-P03-E1-captura.jpg`)
  - RUN03-P03-E2: Inventario después de recargar (`evidencias/v2.3/RUN03/P03/RUN03-P03-E2-captura.jpg`)
  - RUN03-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.3/RUN03/P03/RUN03-P03-E3-datos.json`)
  - RUN03-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P03/RUN03-P03-E4-red.json`)
  - RUN03-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P03/RUN03-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:37:43-03:00 · **Duración:** 3.7 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 26170ecd-0d18-420b-93c6-5adaacdf7799, 73579418-9668-40f2-9f39-5e551c1b64aa, 74d1bf28-0e05-4d3b-ac50-c75e2ba23853, b8d3c1ad-89bf-4e35-b3c1-5d87e65d0d75, dee77757-ff0e-40e4-afc3-d842381253d4, e12c64b1-b658-4d12-8be1-056d2cc7d058, f89813d2-25c7-4e2e-8939-04ffa62eca0e
- **Evidencias:**
  - RUN03-P04-E1: Producto agregado (`evidencias/v2.3/RUN03/P04/RUN03-P04-E1-captura.jpg`)
  - RUN03-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.3/RUN03/P04/RUN03-P04-E2-datos.json`)
  - RUN03-P04-E3: Producto eliminado (`evidencias/v2.3/RUN03/P04/RUN03-P04-E3-captura.jpg`)
  - RUN03-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.3/RUN03/P04/RUN03-P04-E4-datos.json`)
  - RUN03-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P04/RUN03-P04-E5-red.json`)
  - RUN03-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P04/RUN03-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:37:47-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 11b87676-1402-4c80-a16a-27d8780ff798, c2b7c874-8120-46cb-8e3f-8d6d1e65c4cd
- **Evidencias:**
  - RUN03-P05-E1: Inventario visto por el dueño (`evidencias/v2.3/RUN03/P05/RUN03-P05-E1-captura.jpg`)
  - RUN03-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P05/RUN03-P05-E2-red.json`)
  - RUN03-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P05/RUN03-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:37:48-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 5488e62c-745c-4115-8a03-2c844f3485ed
- **Evidencias:**
  - RUN03-P06-E1: Aviso de stock inválido (`evidencias/v2.3/RUN03/P06/RUN03-P06-E1-captura.jpg`)
  - RUN03-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P06/RUN03-P06-E2-red.json`)
  - RUN03-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P06/RUN03-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:37:50-03:00 · **Duración:** 10.5 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 0bf5804d-bd91-4ca4-adf1-76a7a00770c8, 3b713a67-592c-4b84-a141-f057535eee25, ddff3d03-c11c-4cff-a8af-8872eeac0339
- **Evidencias:**
  - RUN03-P07-E1: Inventario con el servicio detenido (`evidencias/v2.3/RUN03/P07/RUN03-P07-E1-captura.jpg`)
  - RUN03-P07-E2: Inventario recuperado (`evidencias/v2.3/RUN03/P07/RUN03-P07-E2-captura.jpg`)
  - RUN03-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P07/RUN03-P07-E3-red.json`)
  - RUN03-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P07/RUN03-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:38:01-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 96701227-66d2-47b5-9e30-e580af86bc8c, d58b1d2f-5fa1-428f-8e7a-c2342909a693
- **Evidencias:**
  - RUN03-P08-E1: Productos de S01 (available=true) (`evidencias/v2.3/RUN03/P08/RUN03-P08-E1-datos.json`)
  - RUN03-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.3/RUN03/P08/RUN03-P08-E2-captura.jpg`)
  - RUN03-P08-E3: Carta sin el producto 6 (`evidencias/v2.3/RUN03/P08/RUN03-P08-E3-captura.jpg`)
  - RUN03-P08-E4: Producto 6 en MongoDB (`evidencias/v2.3/RUN03/P08/RUN03-P08-E4-datos.json`)
  - RUN03-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P08/RUN03-P08-E5-red.json`)
  - RUN03-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P08/RUN03-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:38:03-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 051928f4-7049-41b5-843a-b9793f729619, 21c228ae-e473-4e38-bb15-3dccb88b137d, 39e6a9c4-97ff-47e6-ac76-362e3af24863, 5b6079f1-b61c-4365-be24-ba861f282830
- **Evidencias:**
  - RUN03-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.3/RUN03/P09/RUN03-P09-E1-captura.jpg`)
  - RUN03-P09-E2: Página de pago con el pedido creado (`evidencias/v2.3/RUN03/P09/RUN03-P09-E2-captura.jpg`)
  - RUN03-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.3/RUN03/P09/RUN03-P09-E3-datos.json`)
  - RUN03-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.3/RUN03/P09/RUN03-P09-E4-datos.json`)
  - RUN03-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P09/RUN03-P09-E5-red.json`)
  - RUN03-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P09/RUN03-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:38:05-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 2d3af818-c37a-40eb-a0c0-67ca6a50144b, 31d3bffd-b3ba-4d28-b623-a5f8643df462
- **Evidencias:**
  - RUN03-P10-E1: Rechazo por falta de stock (`evidencias/v2.3/RUN03/P10/RUN03-P10-E1-captura.jpg`)
  - RUN03-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.3/RUN03/P10/RUN03-P10-E2-datos.json`)
  - RUN03-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P10/RUN03-P10-E3-red.json`)
  - RUN03-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P10/RUN03-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:38:06-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 412e14a3-533e-4ceb-b394-665791a9c3fc
- **Evidencias:**
  - RUN03-P33-E1: Carrito guardado en el navegador (`evidencias/v2.3/RUN03/P33/RUN03-P33-E1-datos.json`)
  - RUN03-P33-E2: Cantidad limitada a 50 (`evidencias/v2.3/RUN03/P33/RUN03-P33-E2-captura.jpg`)
  - RUN03-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P33/RUN03-P33-E3-red.json`)
  - RUN03-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P33/RUN03-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:38:07-03:00 · **Duración:** 3.3 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 3d4c2160-a90c-47db-8047-361c07eb1202, 3f206999-d8c5-4052-ac63-a5077d5a5860, 6cdd6b9e-0b4d-4fe5-baee-4a0acabb08db
- **Evidencias:**
  - RUN03-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.3/RUN03/P11/RUN03-P11-E1-captura.jpg`)
  - RUN03-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.3/RUN03/P11/RUN03-P11-E2-datos.json`)
  - RUN03-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.3/RUN03/P11/RUN03-P11-E3-captura.jpg`)
  - RUN03-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.3/RUN03/P11/RUN03-P11-E4-datos.json`)
  - RUN03-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P11/RUN03-P11-E5-red.json`)
  - RUN03-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P11/RUN03-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:38:11-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN03-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.3/RUN03/P12/RUN03-P12-E1-datos.json`)
  - RUN03-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.3/RUN03/P12/RUN03-P12-E2-datos.json`)
  - RUN03-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P12/RUN03-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:38:11-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 4ce1027a-0b0d-4bbf-bb92-8ec3627a2310, e6572a72-0e8d-4878-8013-7c0b10beadbb
- **Evidencias:**
  - RUN03-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.3/RUN03/P13/RUN03-P13-E1-datos.json`)
  - RUN03-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.3/RUN03/P13/RUN03-P13-E2-captura.jpg`)
  - RUN03-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P13/RUN03-P13-E3-red.json`)
  - RUN03-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P13/RUN03-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:38:13-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 3668970d-16d4-42fb-83cd-3649b0a1df92, ebab6342-2ea8-4d5e-977b-34d908bbc9b1
- **Evidencias:**
  - RUN03-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.3/RUN03/P14/RUN03-P14-E1-datos.json`)
  - RUN03-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.3/RUN03/P14/RUN03-P14-E2-captura.jpg`)
  - RUN03-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P14/RUN03-P14-E3-red.json`)
  - RUN03-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P14/RUN03-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:38:15-03:00 · **Duración:** 9.9 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 112a18c5-b610-4641-9fce-73b35db34060, 38c01f7d-98b3-4e79-8afd-5a6533e9eb1a, 7bc31079-f521-4c98-be28-aff81c7945a5, c2e958a7-b33e-47d5-b189-b13ade7f252b
- **Evidencias:**
  - RUN03-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.3/RUN03/P15/RUN03-P15-E1-captura.jpg`)
  - RUN03-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.3/RUN03/P15/RUN03-P15-E2-captura.jpg`)
  - RUN03-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P15/RUN03-P15-E3-red.json`)
  - RUN03-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P15/RUN03-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:38:24-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run03.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run03.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 31de586c-023b-464b-8a0e-b279c60d44fa, c32a190f-d60b-4746-8676-7a1ca6f0e445, e070ef73-1fa8-4485-a815-b5a2a086b240
- **Evidencias:**
  - RUN03-P19-E1: Correo verificado (`evidencias/v2.3/RUN03/P19/RUN03-P19-E1-captura.jpg`)
  - RUN03-P19-E2: Usuario y cliente creados (`evidencias/v2.3/RUN03/P19/RUN03-P19-E2-datos.json`)
  - RUN03-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.3/RUN03/P19/RUN03-P19-E3-captura.jpg`)
  - RUN03-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P19/RUN03-P19-E4-red.json`)
  - RUN03-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P19/RUN03-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:38:26-03:00 · **Duración:** 2.5 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 145cc79b-c88c-4f3e-a748-6bc351e6d2db, 839eb2b5-41ce-4d47-858e-3f589ae29c89, f8bcbe77-9d46-4ef2-ab25-fc9313a9d021
- **Evidencias:**
  - RUN03-P20-E1: RUT inválido rechazado (`evidencias/v2.3/RUN03/P20/RUN03-P20-E1-captura.jpg`)
  - RUN03-P20-E2: Código inválido rechazado (`evidencias/v2.3/RUN03/P20/RUN03-P20-E2-captura.jpg`)
  - RUN03-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.3/RUN03/P20/RUN03-P20-E3-captura.jpg`)
  - RUN03-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P20/RUN03-P20-E4-red.json`)
  - RUN03-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P20/RUN03-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:38:29-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 22daffc8-c26f-4d27-9713-902610b3e2a1, 45bcbdf1-8e6c-422d-a7d9-a827652193c3, 71dc80f4-e7b3-4123-98da-dd377ee2d230, 89b7bbb6-bd45-4013-9484-e4ca630f2ac9, ea673c18-10d3-41dc-875e-573a069e1dc8
- **Evidencias:**
  - RUN03-P21-E1: Datos guardados (`evidencias/v2.3/RUN03/P21/RUN03-P21-E1-captura.jpg`)
  - RUN03-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.3/RUN03/P21/RUN03-P21-E2-captura.jpg`)
  - RUN03-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.3/RUN03/P21/RUN03-P21-E3-datos.json`)
  - RUN03-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P21/RUN03-P21-E4-red.json`)
  - RUN03-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P21/RUN03-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:38:30-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 089ec936-152f-466d-bfb5-1d52ad5e3583, 82fde038-6324-48d3-b974-074f72cd8d48, a30bbb56-6141-48e4-ae07-1c793623ad63
- **Evidencias:**
  - RUN03-P22-E1: Mi cuenta sin sesión (`evidencias/v2.3/RUN03/P22/RUN03-P22-E1-captura.jpg`)
  - RUN03-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.3/RUN03/P22/RUN03-P22-E2-captura.jpg`)
  - RUN03-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN03/P22/RUN03-P22-E3-red.json`)
  - RUN03-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN03/P22/RUN03-P22-E4-logs.txt`)
