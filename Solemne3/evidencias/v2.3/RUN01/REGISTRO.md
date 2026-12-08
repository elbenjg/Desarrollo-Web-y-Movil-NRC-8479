# Registro de la ejecución RUN01

| Campo | Valor |
|---|---|
| Ejecución | RUN01 |
| Fecha y hora de inicio | 2026-11-26T23:34:55-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.3 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P32 |
| Fecha y hora de término | 2026-11-26T23:36:15-03:00 |

Resultado: 32 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:34:55-03:00 · **Duración:** 1.9 s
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
- **Identificadores de correlación del frontend:** 13d259d8-8ea4-4e8b-8c87-7a1e429c34ec, 198dbf17-f999-48f1-acbf-66daec15be36, 9e7c56bc-3a89-46ad-a749-5b58c9e8a304, a34c084e-0606-43ba-b9ae-2c416aa80b20
- **Evidencias:**
  - RUN01-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.3/RUN01/P01/RUN01-P01-E1-captura.jpg`)
  - RUN01-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.3/RUN01/P01/RUN01-P01-E2-captura.jpg`)
  - RUN01-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P01/RUN01-P01-E3-red.json`)
  - RUN01-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P01/RUN01-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:34:57-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 25509f8b-beb3-40ee-a14b-6f05f8802a8c
- **Evidencias:**
  - RUN01-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.3/RUN01/P02/RUN01-P02-E1-captura.jpg`)
  - RUN01-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P02/RUN01-P02-E2-red.json`)
  - RUN01-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P02/RUN01-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:34:58-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 2e69a62f-f2d1-4ade-91c7-dc1168d86fdc, 658340bc-d2ac-46f5-abea-0ea75e43534e, 93e8759a-8afa-4242-a3a4-4de4a31f17bd, a5eebc8d-ce26-4041-854d-00237d533fe6, b099fa13-bd8d-4b7a-9cb8-3daa59a51e9e, b81d331c-5bfd-40d3-be41-8ca106dae29c
- **Evidencias:**
  - RUN01-P03-E1: Inventario antes del cambio (`evidencias/v2.3/RUN01/P03/RUN01-P03-E1-captura.jpg`)
  - RUN01-P03-E2: Inventario después de recargar (`evidencias/v2.3/RUN01/P03/RUN01-P03-E2-captura.jpg`)
  - RUN01-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.3/RUN01/P03/RUN01-P03-E3-datos.json`)
  - RUN01-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P03/RUN01-P03-E4-red.json`)
  - RUN01-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P03/RUN01-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:34:59-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 4882fee0-2eb3-4928-bd2c-61466fd650d5, 5e10304b-8ff9-4f17-9a5e-e88647366250, 669b1f16-e9e2-4ae6-a135-de2b4c334102, 794c121b-1690-4cc0-8734-f6b2ae3a2ef2, 7a90ff96-cbc9-4295-a2e5-799e5b526067, 91ea81ac-b43f-45e6-8dbe-036d3fe23466, f04ee102-ac52-42db-b99e-ed9fa129add8
- **Evidencias:**
  - RUN01-P04-E1: Producto agregado (`evidencias/v2.3/RUN01/P04/RUN01-P04-E1-captura.jpg`)
  - RUN01-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.3/RUN01/P04/RUN01-P04-E2-datos.json`)
  - RUN01-P04-E3: Producto eliminado (`evidencias/v2.3/RUN01/P04/RUN01-P04-E3-captura.jpg`)
  - RUN01-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.3/RUN01/P04/RUN01-P04-E4-datos.json`)
  - RUN01-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P04/RUN01-P04-E5-red.json`)
  - RUN01-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P04/RUN01-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:35:01-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** e6f80970-705c-4e91-be46-beea28ac9253, f4628538-964c-468a-a778-27aeee4f1082
- **Evidencias:**
  - RUN01-P05-E1: Inventario visto por el dueño (`evidencias/v2.3/RUN01/P05/RUN01-P05-E1-captura.jpg`)
  - RUN01-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P05/RUN01-P05-E2-red.json`)
  - RUN01-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P05/RUN01-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:35:02-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 2b78af3d-aee0-451d-bbb1-ec97a79441a6
- **Evidencias:**
  - RUN01-P06-E1: Aviso de stock inválido (`evidencias/v2.3/RUN01/P06/RUN01-P06-E1-captura.jpg`)
  - RUN01-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P06/RUN01-P06-E2-red.json`)
  - RUN01-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P06/RUN01-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:35:03-03:00 · **Duración:** 10.1 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 69b9dd00-7c0a-4095-8a0e-d49e2a4b2914, c46b613f-7f09-4b0c-b7a7-873fc455ed64, e6be7431-05e7-41fe-929b-4ea8e37253e9
- **Evidencias:**
  - RUN01-P07-E1: Inventario con el servicio detenido (`evidencias/v2.3/RUN01/P07/RUN01-P07-E1-captura.jpg`)
  - RUN01-P07-E2: Inventario recuperado (`evidencias/v2.3/RUN01/P07/RUN01-P07-E2-captura.jpg`)
  - RUN01-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P07/RUN01-P07-E3-red.json`)
  - RUN01-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P07/RUN01-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:35:14-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 7a768fbe-541a-417f-b631-af5f550a1abc, 80de125e-e941-4308-96fa-49d2f9dbc0d1
- **Evidencias:**
  - RUN01-P08-E1: Productos de S01 (available=true) (`evidencias/v2.3/RUN01/P08/RUN01-P08-E1-datos.json`)
  - RUN01-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.3/RUN01/P08/RUN01-P08-E2-captura.jpg`)
  - RUN01-P08-E3: Carta sin el producto 6 (`evidencias/v2.3/RUN01/P08/RUN01-P08-E3-captura.jpg`)
  - RUN01-P08-E4: Producto 6 en MongoDB (`evidencias/v2.3/RUN01/P08/RUN01-P08-E4-datos.json`)
  - RUN01-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P08/RUN01-P08-E5-red.json`)
  - RUN01-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P08/RUN01-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:35:16-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 1fa56307-2c72-4215-b085-1dcecb8617d4, 81794bf6-c438-4657-8d8f-9e7ed436799e, c286154f-1a54-42d5-8f41-5412fe36605e, efc22d97-41d0-4237-89c9-c30bbbadd7aa
- **Evidencias:**
  - RUN01-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.3/RUN01/P09/RUN01-P09-E1-captura.jpg`)
  - RUN01-P09-E2: Página de pago con el pedido creado (`evidencias/v2.3/RUN01/P09/RUN01-P09-E2-captura.jpg`)
  - RUN01-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.3/RUN01/P09/RUN01-P09-E3-datos.json`)
  - RUN01-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.3/RUN01/P09/RUN01-P09-E4-datos.json`)
  - RUN01-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P09/RUN01-P09-E5-red.json`)
  - RUN01-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P09/RUN01-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:35:17-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 588749db-d5b0-4f06-a131-3cd058daca93, e5d6a485-a836-4833-b7bf-a6c06b34a3b2
- **Evidencias:**
  - RUN01-P10-E1: Rechazo por falta de stock (`evidencias/v2.3/RUN01/P10/RUN01-P10-E1-captura.jpg`)
  - RUN01-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.3/RUN01/P10/RUN01-P10-E2-datos.json`)
  - RUN01-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P10/RUN01-P10-E3-red.json`)
  - RUN01-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P10/RUN01-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:35:19-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** cc69ea77-870a-4cfe-acb1-2e5a9350b19c
- **Evidencias:**
  - RUN01-P33-E1: Carrito guardado en el navegador (`evidencias/v2.3/RUN01/P33/RUN01-P33-E1-datos.json`)
  - RUN01-P33-E2: Cantidad limitada a 50 (`evidencias/v2.3/RUN01/P33/RUN01-P33-E2-captura.jpg`)
  - RUN01-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P33/RUN01-P33-E3-red.json`)
  - RUN01-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P33/RUN01-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:35:20-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 02c85093-0208-4e0c-9f4c-f9353286a962, 0df2553b-664b-4ce4-bc8d-c8d894febd36, 2038eda8-c410-4a77-b6a2-3c5f4d4be44d
- **Evidencias:**
  - RUN01-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.3/RUN01/P11/RUN01-P11-E1-captura.jpg`)
  - RUN01-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.3/RUN01/P11/RUN01-P11-E2-datos.json`)
  - RUN01-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.3/RUN01/P11/RUN01-P11-E3-captura.jpg`)
  - RUN01-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.3/RUN01/P11/RUN01-P11-E4-datos.json`)
  - RUN01-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P11/RUN01-P11-E5-red.json`)
  - RUN01-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P11/RUN01-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:35:23-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN01-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.3/RUN01/P12/RUN01-P12-E1-datos.json`)
  - RUN01-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.3/RUN01/P12/RUN01-P12-E2-datos.json`)
  - RUN01-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P12/RUN01-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:35:24-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 9a8d01d3-aeec-479b-a430-3f34a4e5565e, c49d621c-ede6-4d6a-aae1-458414740be8
- **Evidencias:**
  - RUN01-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.3/RUN01/P13/RUN01-P13-E1-datos.json`)
  - RUN01-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.3/RUN01/P13/RUN01-P13-E2-captura.jpg`)
  - RUN01-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P13/RUN01-P13-E3-red.json`)
  - RUN01-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P13/RUN01-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:35:25-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 2d3b21a2-9941-427d-b8c3-85280e9e214b, ad1ed239-5869-4a62-b904-1ef1966233c1
- **Evidencias:**
  - RUN01-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.3/RUN01/P14/RUN01-P14-E1-datos.json`)
  - RUN01-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.3/RUN01/P14/RUN01-P14-E2-captura.jpg`)
  - RUN01-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P14/RUN01-P14-E3-red.json`)
  - RUN01-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P14/RUN01-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:35:27-03:00 · **Duración:** 9.9 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 141e0a8d-20b2-441a-8e84-f47efa8a7972, 61a42dc8-55dc-4a6a-b3f2-c97c307d85ba, a2005e3b-a173-4ef8-88a3-4b760213a863, fdb6df99-bb35-40f5-b9fd-dc3e7eccdb99
- **Evidencias:**
  - RUN01-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.3/RUN01/P15/RUN01-P15-E1-captura.jpg`)
  - RUN01-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.3/RUN01/P15/RUN01-P15-E2-captura.jpg`)
  - RUN01-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P15/RUN01-P15-E3-red.json`)
  - RUN01-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P15/RUN01-P15-E4-logs.txt`)

## P16 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:35:37-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La respuesta trae el error "Consulta demasiado profunda (máximo 5)" y no trae datos.
- **Resultado observado:**
  - GraphQL rechazó la consulta (HTTP 400): ['Consulta demasiado profunda (máximo 5)'].
- **Identificadores de correlación del frontend:** 293e4208-fcd8-4343-bcd1-0279e1b8cf1e, bf11f377-bf5c-41a2-b189-65695fc6c04d
- **Evidencias:**
  - RUN01-P16-E1: Respuesta de la consulta demasiado profunda (`evidencias/v2.3/RUN01/P16/RUN01-P16-E1-datos.json`)
  - RUN01-P16-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P16/RUN01-P16-E2-red.json`)
  - RUN01-P16-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P16/RUN01-P16-E3-logs.txt`)

## P17 (CA07): Aprobada

- **Inicio:** 2026-11-26T23:35:37-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** Aviso "El pedido … quedó anulado." S21 200. En MongoDB el pedido queda ANULADO con el motivo y el stock del producto 4 vuelve al valor anterior.
- **Resultado observado:**
  - Preparación: ana tiene el pedido PED-000003 PENDIENTE_PAGO (stock del producto 4 bajó a 48).
  - La pantalla muestra "El pedido PED-000003 quedó anulado." en #aviso-accion-pedido.
  - MongoDB: el pedido quedó ANULADO con su motivo.
  - El stock del producto 4 volvió a 50.
- **Identificadores de correlación del frontend:** 2c14af1f-159a-453c-8302-a24c8915577b, 7c717f75-8a5c-48b1-ad37-bfceaa4a4d53, 8a0d34a9-519e-4766-9ca7-12d01538fdcb, be4eae5b-13ec-4d77-830d-739d8533dc5e, d72a6079-76ea-48f5-a015-9306f0c5fc46
- **Evidencias:**
  - RUN01-P17-E1: Pedido anulado (`evidencias/v2.3/RUN01/P17/RUN01-P17-E1-captura.jpg`)
  - RUN01-P17-E2: Pedido y stock después de anular (`evidencias/v2.3/RUN01/P17/RUN01-P17-E2-datos.json`)
  - RUN01-P17-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P17/RUN01-P17-E3-red.json`)
  - RUN01-P17-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P17/RUN01-P17-E4-logs.txt`)

## P18 (CA07): Aprobada

- **Inicio:** 2026-11-26T23:35:39-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** Aviso "Escribe un motivo de al menos 5 caracteres." No se envía S21 y el pedido sigue PENDIENTE_PAGO.
- **Resultado observado:**
  - La pantalla muestra "Escribe un motivo de al menos 5 caracteres." en #aviso-accion-pedido.
  - No se envió S21.
  - El pedido sigue PENDIENTE_PAGO.
- **Identificadores de correlación del frontend:** ba74e919-24ab-4d1d-adca-baf0d2593e2f, fe6531e9-ab6e-4fba-9844-1397b891928f
- **Evidencias:**
  - RUN01-P18-E1: Rechazo del motivo corto (`evidencias/v2.3/RUN01/P18/RUN01-P18-E1-captura.jpg`)
  - RUN01-P18-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P18/RUN01-P18-E2-red.json`)
  - RUN01-P18-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P18/RUN01-P18-E3-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:35:40-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run01.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run01.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** a3b03632-df01-43ed-9080-11676f0efe0d, b5a0c3d2-fb8e-4617-ba61-802c2caf1c06, d88ce014-4dcb-45a8-beb2-9195e6bc2291
- **Evidencias:**
  - RUN01-P19-E1: Correo verificado (`evidencias/v2.3/RUN01/P19/RUN01-P19-E1-captura.jpg`)
  - RUN01-P19-E2: Usuario y cliente creados (`evidencias/v2.3/RUN01/P19/RUN01-P19-E2-datos.json`)
  - RUN01-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.3/RUN01/P19/RUN01-P19-E3-captura.jpg`)
  - RUN01-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P19/RUN01-P19-E4-red.json`)
  - RUN01-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P19/RUN01-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:35:42-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 5924781a-c86f-4d2c-8343-dc2feabf4a4d, 5d2884c0-4cb8-47d6-aff3-f597abe42ae1, f89dd419-d298-4306-871c-2764944d2785
- **Evidencias:**
  - RUN01-P20-E1: RUT inválido rechazado (`evidencias/v2.3/RUN01/P20/RUN01-P20-E1-captura.jpg`)
  - RUN01-P20-E2: Código inválido rechazado (`evidencias/v2.3/RUN01/P20/RUN01-P20-E2-captura.jpg`)
  - RUN01-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.3/RUN01/P20/RUN01-P20-E3-captura.jpg`)
  - RUN01-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P20/RUN01-P20-E4-red.json`)
  - RUN01-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P20/RUN01-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:35:44-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 3a4126f0-dc41-4c8f-a153-c1ade7a56826, 5b2d508d-0c5f-4501-a00e-6d833df146cd, 69244f23-e011-42a9-ac42-bbec7ea955b5, bd2e874e-e58c-4ce4-9510-9fee58245c42, e77f22c7-345b-4692-8e2d-699bc01cca9d
- **Evidencias:**
  - RUN01-P21-E1: Datos guardados (`evidencias/v2.3/RUN01/P21/RUN01-P21-E1-captura.jpg`)
  - RUN01-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.3/RUN01/P21/RUN01-P21-E2-captura.jpg`)
  - RUN01-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.3/RUN01/P21/RUN01-P21-E3-datos.json`)
  - RUN01-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P21/RUN01-P21-E4-red.json`)
  - RUN01-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P21/RUN01-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:35:45-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 025e61fb-388b-4280-861d-b299702aff03, 055a213a-c64b-4d3c-aa02-f963bcb3dde7, 5a39f81c-adb7-4834-b8f6-85129c563ea5
- **Evidencias:**
  - RUN01-P22-E1: Mi cuenta sin sesión (`evidencias/v2.3/RUN01/P22/RUN01-P22-E1-captura.jpg`)
  - RUN01-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.3/RUN01/P22/RUN01-P22-E2-captura.jpg`)
  - RUN01-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P22/RUN01-P22-E3-red.json`)
  - RUN01-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P22/RUN01-P22-E4-logs.txt`)

## P23 (CA10): Aprobada

- **Inicio:** 2026-11-26T23:35:47-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** Primero: aviso de completar con un correo válido, sin S17. Después: S17 201 y "¡Gracias …! Recibimos tu mensaje…" El mensaje queda en fn_clients.contact_messages.
- **Resultado observado:**
  - La pantalla muestra "Completa todos los campos con un correo válido." en #confirmacion-contacto.
  - No se envió S17 con el correo inválido.
  - La pantalla muestra "¡Gracias Camila! Recibimos tu mensaje" en #confirmacion-contacto.
  - MongoDB guardó el mensaje.
  - S17 respondió 201.
- **Identificadores de correlación del frontend:** ad8ebacb-1423-40e0-96ef-023a26a73980
- **Evidencias:**
  - RUN01-P23-E1: Confirmación del contacto (`evidencias/v2.3/RUN01/P23/RUN01-P23-E1-captura.jpg`)
  - RUN01-P23-E2: Mensaje en fn_clients.contact_messages (`evidencias/v2.3/RUN01/P23/RUN01-P23-E2-datos.json`)
  - RUN01-P23-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P23/RUN01-P23-E3-red.json`)
  - RUN01-P23-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P23/RUN01-P23-E4-logs.txt`)

## P24 (CA11): Aprobada

- **Inicio:** 2026-11-26T23:35:47-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S15 200 y aviso de datos guardados. S16 204 y la fila muestra Activo: No. El login de pedro responde 403.
- **Resultado observado:**
  - La pantalla muestra "Se guardaron los datos de" en #aviso-clientes.
  - MongoDB: la comuna de pedro es Ñuñoa.
  - La pantalla muestra "Se dio de baja a" en #aviso-clientes.
  - La fila de pedro muestra Activo: No.
  - La pantalla muestra "Cuenta deshabilitada" en #error-login-general.
  - Respuestas: [('PUT', 200), ('DELETE', 204), ('POST', 403)].
- **Identificadores de correlación del frontend:** 0cb51b53-1fcc-4423-8c52-0098d3d3f362, 16694287-068f-4c07-9ed4-717875564903, 24124288-c0b4-432c-9704-106815747d63, 2bd4741c-53a7-4fd3-b8a4-67221f737313, 5ccb7952-bd7c-4ea1-a454-88f6d41e05e2, 940e37ba-7e21-4f3b-b5d7-5552d38cdf9d, ca9dcb49-7f8d-49e5-b3d4-5c80e5dee875
- **Evidencias:**
  - RUN01-P24-E1: Cliente editado y dado de baja (`evidencias/v2.3/RUN01/P24/RUN01-P24-E1-captura.jpg`)
  - RUN01-P24-E2: Pedro en clients y users (`evidencias/v2.3/RUN01/P24/RUN01-P24-E2-datos.json`)
  - RUN01-P24-E3: Inicio de sesión de la cuenta dada de baja (`evidencias/v2.3/RUN01/P24/RUN01-P24-E3-captura.jpg`)
  - RUN01-P24-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P24/RUN01-P24-E4-red.json`)
  - RUN01-P24-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P24/RUN01-P24-E5-logs.txt`)

## P25 (CA12): Aprobada

- **Inicio:** 2026-11-26T23:35:49-03:00 · **Duración:** 2.9 s
- **Resultado esperado:** S30 201 y S31 200 con sus avisos. Al entrar, la cuenta llega a despacho.html y ve el enlace Despacho, no Cajero.
- **Resultado observado:**
  - La pantalla muestra "Se creó cajero2.run01.escritorio@frionatural.cl" en #aviso-usuarios.
  - La pantalla muestra "quedó con el perfil despacho" en #aviso-usuarios.
  - MongoDB: el usuario tiene el perfil ['despacho'].
  - La página llega a /despacho.html.
  - La cuenta ve el enlace Despacho y no el de Cajero.
- **Identificadores de correlación del frontend:** 3196c01a-e0d8-41de-8963-cdd001c09d5e, 41c863f7-ab97-4e51-b99c-7c11bc871d23, 58823ec6-e3ee-43aa-b924-979eb0f4e3de, 6b649d20-5d28-4180-979a-c634a162a2ae, 702e397a-7914-4fe0-8983-5f6f88291daf, cba7cde1-4bd3-4654-b20e-ca74ed388281, ddbdd6ab-515e-4025-9ba0-5bedf8bfe772, e0b2cfac-4b65-47ed-8367-f14eea7c1da9, faad3a15-de94-4f26-8e17-b534593dc366
- **Evidencias:**
  - RUN01-P25-E1: Usuario creado y con perfil cambiado (`evidencias/v2.3/RUN01/P25/RUN01-P25-E1-captura.jpg`)
  - RUN01-P25-E2: Usuario en fn_auth.users (`evidencias/v2.3/RUN01/P25/RUN01-P25-E2-datos.json`)
  - RUN01-P25-E3: La cuenta nueva entra con el perfil despacho (`evidencias/v2.3/RUN01/P25/RUN01-P25-E3-captura.jpg`)
  - RUN01-P25-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P25/RUN01-P25-E4-red.json`)
  - RUN01-P25-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P25/RUN01-P25-E5-logs.txt`)

## P26 (CA12): Aprobada

- **Inicio:** 2026-11-26T23:35:52-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** Mensaje "Tu cuenta no tiene permiso para ver esta página." La API responde 403.
- **Resultado observado:**
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-administracion.
  - S29 forzado desde la consola respondió 403.
- **Identificadores de correlación del frontend:** 99e801a3-88b1-4aaa-a94c-9fd8e02e0a0e
- **Evidencias:**
  - RUN01-P26-E1: Administración vista por un cliente (`evidencias/v2.3/RUN01/P26/RUN01-P26-E1-captura.jpg`)
  - RUN01-P26-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P26/RUN01-P26-E2-red.json`)
  - RUN01-P26-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P26/RUN01-P26-E3-logs.txt`)

## P27 (CA13): Aprobada

- **Inicio:** 2026-11-26T23:35:53-03:00 · **Duración:** 3.0 s
- **Resultado esperado:** En menos de 5 s aparece el evento del pedido y la fila en la tabla. S22 200 y el pedido queda EN_PREPARACION en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Preparación: ana pagó el pedido PED-000005 (pedido y aviso por la API).
  - El evento PAGADO de PED-000005 apareció en el panel en 1.19 s.
  - La pantalla muestra "El pedido PED-000005 pasó a EN_PREPARACION." en #aviso-despacho.
  - MongoDB: el pedido quedó EN_PREPARACION.
- **Identificadores de correlación del frontend:** 28a57ab1-8292-40e4-9285-c7ddec41b6f7, 5248a270-bf88-4269-a15b-e273b309fb94, 7e72350d-4095-4505-bd7d-083b0b9a854e, adaa7f86-0819-46b3-a0c8-ca4476110289, b4194a4c-c375-4c4e-923b-7fa51713b65c, c22d4565-2423-4d72-a1ed-c39a1678927a
- **Evidencias:**
  - RUN01-P27-E1: Pedido recibido en vivo en el panel de despacho (`evidencias/v2.3/RUN01/P27/RUN01-P27-E1-captura.jpg`)
  - RUN01-P27-E2: Pedido en MongoDB después de avanzar (`evidencias/v2.3/RUN01/P27/RUN01-P27-E2-datos.json`)
  - RUN01-P27-E3: Pedido en preparación (`evidencias/v2.3/RUN01/P27/RUN01-P27-E3-captura.jpg`)
  - RUN01-P27-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P27/RUN01-P27-E4-red.json`)
  - RUN01-P27-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P27/RUN01-P27-E5-logs.txt`)

## P28 (CA13): Aprobada

- **Inicio:** 2026-11-26T23:35:56-03:00 · **Duración:** 6.6 s
- **Resultado esperado:** El indicador vuelve a "En vivo" después de la reconexión. El evento del pedido nuevo aparece sin recargar la página.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Se reinició el contenedor orders.
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - El evento del pedido PED-000006 llegó sin recargar la página.
- **Identificadores de correlación del frontend:** 55b3257d-8ac8-4f47-83d2-7b3242821c23, 926b3bba-a070-4730-b960-fef7f8c30635, 95ed4a0b-6971-46ef-bcf5-2addd9fcc24e, 9933b372-dd72-4aa7-8991-5cd99b18068e
- **Evidencias:**
  - RUN01-P28-E1: Panel reconectado y recibiendo eventos (`evidencias/v2.3/RUN01/P28/RUN01-P28-E1-captura.jpg`)
  - RUN01-P28-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P28/RUN01-P28-E2-red.json`)
  - RUN01-P28-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P28/RUN01-P28-E3-logs.txt`)

## P29 (CA14): Aprobada

- **Inicio:** 2026-11-26T23:36:03-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** S23 201 con neto + IVA = total. La segunda emisión devuelve el mismo número. Ana ve la boleta con el mismo número.
- **Resultado observado:**
  - La pantalla muestra "del pedido PED-000001" en #aviso-cajero.
  - La segunda emisión devolvió la misma boleta N° 1.
  - MongoDB: una boleta con neto 10252 + IVA 1948 = 12200.
  - La pantalla muestra "Boleta N° 1" en #aviso-accion-pedido.
- **Identificadores de correlación del frontend:** 068bb476-6d36-4f98-8ab6-17f562518e8c, 39eba8a0-be93-4f95-9ce0-c11d6514ec13, 4489bcbb-f5db-452c-87cc-3ba19d88a4e0, 6e1cafc9-16bb-4e86-90a4-ba1fb30f64f0, 85e9095a-ac18-4da4-88d5-e18fadb2aec3, fd7c6cdd-138a-4623-baa6-79a6e572fa8e
- **Evidencias:**
  - RUN01-P29-E1: Boleta emitida (`evidencias/v2.3/RUN01/P29/RUN01-P29-E1-captura.jpg`)
  - RUN01-P29-E2: Boletas del pedido en fn_orders.receipts (`evidencias/v2.3/RUN01/P29/RUN01-P29-E2-datos.json`)
  - RUN01-P29-E3: Ana ve la boleta en Mis pedidos (`evidencias/v2.3/RUN01/P29/RUN01-P29-E3-captura.jpg`)
  - RUN01-P29-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P29/RUN01-P29-E4-red.json`)
  - RUN01-P29-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P29/RUN01-P29-E5-logs.txt`)

## P30 (CA15): Aprobada

- **Inicio:** 2026-11-26T23:36:05-03:00 · **Duración:** 7.4 s
- **Resultado esperado:** El total coincide con la suma de los pedidos pagados en MongoDB y se muestra la frescura. El cajero ve "Tu cuenta no tiene permiso para ver esta página." y S25 responde 403.
- **Resultado observado:**
  - El total del reporte (23900) coincide con la suma en MongoDB (23900).
  - La pantalla muestra "Datos procesados hasta el evento" en #reporte-frescura.
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-reporte.
  - S25 pedido por el cajero respondió 403.
- **Identificadores de correlación del frontend:** 1f45ab77-16a4-4e34-9786-999e5c714d40, 4667af9c-e4eb-4c01-af78-9e774bbb27ce
- **Evidencias:**
  - RUN01-P30-E1: Pedidos vendidos del mes en fn_orders.orders (`evidencias/v2.3/RUN01/P30/RUN01-P30-E1-datos.json`)
  - RUN01-P30-E2: Reporte del dueño (`evidencias/v2.3/RUN01/P30/RUN01-P30-E2-captura.jpg`)
  - RUN01-P30-E3: Reporte visto por el cajero (`evidencias/v2.3/RUN01/P30/RUN01-P30-E3-captura.jpg`)
  - RUN01-P30-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P30/RUN01-P30-E4-red.json`)
  - RUN01-P30-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P30/RUN01-P30-E5-logs.txt`)

## P32 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:36:13-03:00 · **Duración:** 2.8 s
- **Resultado esperado:** Después de 20 intentos el gateway responde 429 "Demasiadas solicitudes, intenta en un minuto" y la interfaz lo muestra.
- **Resultado observado:**
  - La pantalla muestra "Demasiadas solicitudes, intenta en un minuto" en #error-login-general.
  - Respuestas de S07: 9 veces 401 y 1 veces 429.
  - El gateway respondió 429 al superar el límite.
- **Identificadores de correlación del frontend:** 0155a0c0-7e44-4a90-bc6a-3d64bc50f457, 0eafdce1-b2e6-4181-9505-27b5cd2f348c, 18711640-5ae5-4358-9cbb-a315d3456b44, 3c3ab673-4df4-4f73-9c95-5c6d8b0812ac, 60c9b5c5-8e2a-4e37-af24-d37cfbbe5e14, 89191606-dd2e-4875-b384-a3661d007c0b, 99daf337-76ce-4683-825c-fc3874a36286, ab3088be-d3b0-47d0-b8aa-091420da446b, ef3604f4-06db-45eb-b5f1-b342c0659434, f3e83bf4-f5a8-41d6-96c7-43038f5730c6
- **Evidencias:**
  - RUN01-P32-E1: Límite de intentos de inicio de sesión (`evidencias/v2.3/RUN01/P32/RUN01-P32-E1-captura.jpg`)
  - RUN01-P32-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN01/P32/RUN01-P32-E2-red.json`)
  - RUN01-P32-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN01/P32/RUN01-P32-E3-logs.txt`)
