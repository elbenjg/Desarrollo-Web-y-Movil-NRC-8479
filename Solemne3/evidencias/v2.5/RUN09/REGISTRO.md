# Registro de la ejecución RUN09

| Campo | Valor |
|---|---|
| Ejecución | RUN09 |
| Fecha y hora de inicio | 2026-11-27T00:06:16-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.5 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P32 |
| Fecha y hora de término | 2026-11-27T00:07:37-03:00 |

Resultado: 32 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:06:16-03:00 · **Duración:** 2.1 s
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
- **Identificadores de correlación del frontend:** 4f00d915-573c-4a47-80d2-c787c695e7d0, 512a4921-dddf-444d-8a64-7c9446c7351a, 58be988b-e8ac-4dec-becb-e404a7214916, 83ba87bc-c546-4891-8cde-547e0efa0e08
- **Evidencias:**
  - RUN09-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.5/RUN09/P01/RUN09-P01-E1-captura.jpg`)
  - RUN09-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.5/RUN09/P01/RUN09-P01-E2-captura.jpg`)
  - RUN09-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P01/RUN09-P01-E3-red.json`)
  - RUN09-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P01/RUN09-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:06:19-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 4a517f6a-7f76-46bf-8cbe-60453a550010
- **Evidencias:**
  - RUN09-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.5/RUN09/P02/RUN09-P02-E1-captura.jpg`)
  - RUN09-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P02/RUN09-P02-E2-red.json`)
  - RUN09-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P02/RUN09-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:06:19-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 260fad99-ed5e-468f-91d5-18321c418e0a, 5273d186-c7db-4667-bf5f-c3d3f5543316, 7d49e6da-1be1-4434-b325-2502d285abb9, a7f730a2-e1a8-4344-8fb3-41d9f82799b7, e1ab435c-f026-4fbc-ac2b-7d99e0e1d01b, e5d325bf-8a96-4a68-a000-ca095f83f19d
- **Evidencias:**
  - RUN09-P03-E1: Inventario antes del cambio (`evidencias/v2.5/RUN09/P03/RUN09-P03-E1-captura.jpg`)
  - RUN09-P03-E2: Inventario después de recargar (`evidencias/v2.5/RUN09/P03/RUN09-P03-E2-captura.jpg`)
  - RUN09-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.5/RUN09/P03/RUN09-P03-E3-datos.json`)
  - RUN09-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P03/RUN09-P03-E4-red.json`)
  - RUN09-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P03/RUN09-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:06:21-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 07f14c57-2219-4a0d-bc18-48008ddad6d4, 21c50409-8c34-42cf-8cd2-4ffee8338f87, 672e7830-e41b-4bf9-8680-641ef9d5ceb5, 7a1148ae-61c3-43bc-972c-0dfd97392c46, 98213b17-03b3-45e3-af8e-93af03a08a0b, acb76528-f6d4-46ab-8a54-53818c3bc33a, e63120d1-4741-4ca1-b08c-8d41eb2fe8a8
- **Evidencias:**
  - RUN09-P04-E1: Producto agregado (`evidencias/v2.5/RUN09/P04/RUN09-P04-E1-captura.jpg`)
  - RUN09-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.5/RUN09/P04/RUN09-P04-E2-datos.json`)
  - RUN09-P04-E3: Producto eliminado (`evidencias/v2.5/RUN09/P04/RUN09-P04-E3-captura.jpg`)
  - RUN09-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.5/RUN09/P04/RUN09-P04-E4-datos.json`)
  - RUN09-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P04/RUN09-P04-E5-red.json`)
  - RUN09-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P04/RUN09-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:06:23-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 0265e3c4-d1b7-4dc5-bc77-88fbb22cfd14, c1e6c956-7dfe-4735-b200-2b33f45ea80e
- **Evidencias:**
  - RUN09-P05-E1: Inventario visto por el dueño (`evidencias/v2.5/RUN09/P05/RUN09-P05-E1-captura.jpg`)
  - RUN09-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P05/RUN09-P05-E2-red.json`)
  - RUN09-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P05/RUN09-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:06:24-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 1666a16d-58dc-4456-bbfd-0edb05239a08
- **Evidencias:**
  - RUN09-P06-E1: Aviso de stock inválido (`evidencias/v2.5/RUN09/P06/RUN09-P06-E1-captura.jpg`)
  - RUN09-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P06/RUN09-P06-E2-red.json`)
  - RUN09-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P06/RUN09-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:06:25-03:00 · **Duración:** 10.3 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 0a7abbcb-6590-43b5-baba-76bc8318c4d3, 991b47d3-b6a8-4350-88a6-ca1dc7119a92, b80e4d29-9614-4ab1-b554-5e7311da745d
- **Evidencias:**
  - RUN09-P07-E1: Inventario con el servicio detenido (`evidencias/v2.5/RUN09/P07/RUN09-P07-E1-captura.jpg`)
  - RUN09-P07-E2: Inventario recuperado (`evidencias/v2.5/RUN09/P07/RUN09-P07-E2-captura.jpg`)
  - RUN09-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P07/RUN09-P07-E3-red.json`)
  - RUN09-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P07/RUN09-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-27T00:06:35-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 24336ab0-cfec-4415-8276-2cd1a43d0318, a83a7b96-d14a-462a-847c-4a280822096d
- **Evidencias:**
  - RUN09-P08-E1: Productos de S01 (available=true) (`evidencias/v2.5/RUN09/P08/RUN09-P08-E1-datos.json`)
  - RUN09-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.5/RUN09/P08/RUN09-P08-E2-captura.jpg`)
  - RUN09-P08-E3: Carta sin el producto 6 (`evidencias/v2.5/RUN09/P08/RUN09-P08-E3-captura.jpg`)
  - RUN09-P08-E4: Producto 6 en MongoDB (`evidencias/v2.5/RUN09/P08/RUN09-P08-E4-datos.json`)
  - RUN09-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P08/RUN09-P08-E5-red.json`)
  - RUN09-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P08/RUN09-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:06:37-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 346e3c50-96d4-4619-8efb-a962edbf1ebf, 354cce6d-9ebd-4d61-b403-2ce8eb551d6a, 80117344-4f62-4eab-98be-30fb8591f92f, d5bfd6e2-99b9-4adb-ac60-84890cec3dc7
- **Evidencias:**
  - RUN09-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.5/RUN09/P09/RUN09-P09-E1-captura.jpg`)
  - RUN09-P09-E2: Página de pago con el pedido creado (`evidencias/v2.5/RUN09/P09/RUN09-P09-E2-captura.jpg`)
  - RUN09-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.5/RUN09/P09/RUN09-P09-E3-datos.json`)
  - RUN09-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.5/RUN09/P09/RUN09-P09-E4-datos.json`)
  - RUN09-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P09/RUN09-P09-E5-red.json`)
  - RUN09-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P09/RUN09-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:06:39-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 58c04463-5e19-4726-8afa-c1665b2f731d, 94b11467-7e27-4028-be85-d8fc1602c1b5
- **Evidencias:**
  - RUN09-P10-E1: Rechazo por falta de stock (`evidencias/v2.5/RUN09/P10/RUN09-P10-E1-captura.jpg`)
  - RUN09-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.5/RUN09/P10/RUN09-P10-E2-datos.json`)
  - RUN09-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P10/RUN09-P10-E3-red.json`)
  - RUN09-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P10/RUN09-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:06:41-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 186ed6c0-e127-426e-b70b-0df587bfbd64
- **Evidencias:**
  - RUN09-P33-E1: Carrito guardado en el navegador (`evidencias/v2.5/RUN09/P33/RUN09-P33-E1-datos.json`)
  - RUN09-P33-E2: Cantidad limitada a 50 (`evidencias/v2.5/RUN09/P33/RUN09-P33-E2-captura.jpg`)
  - RUN09-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P33/RUN09-P33-E3-red.json`)
  - RUN09-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P33/RUN09-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:06:41-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 5e4c9513-0df3-4e45-b4d6-21e781fd114b, 64d13031-6aae-41fa-bd68-b40dbde42338, 93de636c-49fd-4659-8f25-dc0ca1f65375
- **Evidencias:**
  - RUN09-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.5/RUN09/P11/RUN09-P11-E1-captura.jpg`)
  - RUN09-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.5/RUN09/P11/RUN09-P11-E2-datos.json`)
  - RUN09-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.5/RUN09/P11/RUN09-P11-E3-captura.jpg`)
  - RUN09-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.5/RUN09/P11/RUN09-P11-E4-datos.json`)
  - RUN09-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P11/RUN09-P11-E5-red.json`)
  - RUN09-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P11/RUN09-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:06:45-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN09-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.5/RUN09/P12/RUN09-P12-E1-datos.json`)
  - RUN09-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.5/RUN09/P12/RUN09-P12-E2-datos.json`)
  - RUN09-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P12/RUN09-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:06:45-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 231ac843-b688-490b-a031-c11868436659, 8d820d6b-12d3-43c5-bc6e-b540e34071ea
- **Evidencias:**
  - RUN09-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.5/RUN09/P13/RUN09-P13-E1-datos.json`)
  - RUN09-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.5/RUN09/P13/RUN09-P13-E2-captura.jpg`)
  - RUN09-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P13/RUN09-P13-E3-red.json`)
  - RUN09-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P13/RUN09-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:06:47-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 510d1d1f-bd13-499b-97f0-b8262e78705e, 83028d1e-6fa9-4f96-adf1-749d325d8171
- **Evidencias:**
  - RUN09-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.5/RUN09/P14/RUN09-P14-E1-datos.json`)
  - RUN09-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.5/RUN09/P14/RUN09-P14-E2-captura.jpg`)
  - RUN09-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P14/RUN09-P14-E3-red.json`)
  - RUN09-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P14/RUN09-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:06:48-03:00 · **Duración:** 9.9 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 6d992fe5-c9b4-4bfc-946a-c01367bf957a, ad921b4b-df2b-4c1c-a8dc-e92b696707bd, cd751187-4d41-4214-a488-6318a358ab22, f87e076f-7eae-477e-b0b8-682be1da808b
- **Evidencias:**
  - RUN09-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.5/RUN09/P15/RUN09-P15-E1-captura.jpg`)
  - RUN09-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.5/RUN09/P15/RUN09-P15-E2-captura.jpg`)
  - RUN09-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P15/RUN09-P15-E3-red.json`)
  - RUN09-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P15/RUN09-P15-E4-logs.txt`)

## P16 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:06:58-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La respuesta trae el error "Consulta demasiado profunda (máximo 5)" y no trae datos.
- **Resultado observado:**
  - GraphQL rechazó la consulta (HTTP 400): ['Consulta demasiado profunda (máximo 5)'].
- **Identificadores de correlación del frontend:** a81e215e-5f68-418c-9a30-2f13ee7bc6e7, fee49ac3-59cf-4a24-b99c-91413af9d9a1
- **Evidencias:**
  - RUN09-P16-E1: Respuesta de la consulta demasiado profunda (`evidencias/v2.5/RUN09/P16/RUN09-P16-E1-datos.json`)
  - RUN09-P16-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P16/RUN09-P16-E2-red.json`)
  - RUN09-P16-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P16/RUN09-P16-E3-logs.txt`)

## P17 (CA07): Aprobada

- **Inicio:** 2026-11-27T00:06:59-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** Aviso "El pedido … quedó anulado." S21 200. En MongoDB el pedido queda ANULADO con el motivo y el stock del producto 4 vuelve al valor anterior.
- **Resultado observado:**
  - Preparación: ana tiene el pedido PED-000003 PENDIENTE_PAGO (stock del producto 4 bajó a 48).
  - La pantalla muestra "El pedido PED-000003 quedó anulado." en #aviso-accion-pedido.
  - MongoDB: el pedido quedó ANULADO con su motivo.
  - El stock del producto 4 volvió a 50.
- **Identificadores de correlación del frontend:** 2e3ce32f-e1b8-4107-a05e-87f8b5419e2d, 3088e0f2-c5f9-4302-bd0b-247d7c9a1d67, 45b6fcb3-9e61-42c8-8b2c-5f811793a4a4, 87596f95-ad28-4562-84e5-ffae9c2e8a72, b0f4bb61-eebe-40ca-96a7-1b4736bdd30f
- **Evidencias:**
  - RUN09-P17-E1: Pedido anulado (`evidencias/v2.5/RUN09/P17/RUN09-P17-E1-captura.jpg`)
  - RUN09-P17-E2: Pedido y stock después de anular (`evidencias/v2.5/RUN09/P17/RUN09-P17-E2-datos.json`)
  - RUN09-P17-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P17/RUN09-P17-E3-red.json`)
  - RUN09-P17-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P17/RUN09-P17-E4-logs.txt`)

## P18 (CA07): Aprobada

- **Inicio:** 2026-11-27T00:07:00-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** Aviso "Escribe un motivo de al menos 5 caracteres." No se envía S21 y el pedido sigue PENDIENTE_PAGO.
- **Resultado observado:**
  - La pantalla muestra "Escribe un motivo de al menos 5 caracteres." en #aviso-accion-pedido.
  - No se envió S21.
  - El pedido sigue PENDIENTE_PAGO.
- **Identificadores de correlación del frontend:** 4cd088d5-5852-45df-9a4c-2d4197b32c57, a49cdad7-3c38-45dc-a12e-c5b488648baf
- **Evidencias:**
  - RUN09-P18-E1: Rechazo del motivo corto (`evidencias/v2.5/RUN09/P18/RUN09-P18-E1-captura.jpg`)
  - RUN09-P18-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P18/RUN09-P18-E2-red.json`)
  - RUN09-P18-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P18/RUN09-P18-E3-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:07:02-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run09.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run09.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 09e60e26-5156-4775-b9c6-d5a67b3eeb27, 181018ba-9056-4101-847f-82384b514b76, 8a330724-ebc5-40ea-8da3-52f3b9bd6796
- **Evidencias:**
  - RUN09-P19-E1: Correo verificado (`evidencias/v2.5/RUN09/P19/RUN09-P19-E1-captura.jpg`)
  - RUN09-P19-E2: Usuario y cliente creados (`evidencias/v2.5/RUN09/P19/RUN09-P19-E2-datos.json`)
  - RUN09-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.5/RUN09/P19/RUN09-P19-E3-captura.jpg`)
  - RUN09-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P19/RUN09-P19-E4-red.json`)
  - RUN09-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P19/RUN09-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:07:03-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 5a9cd850-a70c-406d-a58f-22ce8353e140, 8e2e792d-a7c6-4f63-a042-c055d55c9870, c6972451-e1a9-4cc8-a57b-a72c5f1d730a
- **Evidencias:**
  - RUN09-P20-E1: RUT inválido rechazado (`evidencias/v2.5/RUN09/P20/RUN09-P20-E1-captura.jpg`)
  - RUN09-P20-E2: Código inválido rechazado (`evidencias/v2.5/RUN09/P20/RUN09-P20-E2-captura.jpg`)
  - RUN09-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.5/RUN09/P20/RUN09-P20-E3-captura.jpg`)
  - RUN09-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P20/RUN09-P20-E4-red.json`)
  - RUN09-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P20/RUN09-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:07:05-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 06006226-f12a-45d6-b345-f295ddc3773e, 832c70ee-745c-405a-b3aa-fda0e77c5d58, 95c7e3e6-8db2-4bcb-898a-c90060dddf09, c07f191f-45cb-46ef-b162-8acdc19ec061, c302e070-deba-4672-925b-9a016be41eeb
- **Evidencias:**
  - RUN09-P21-E1: Datos guardados (`evidencias/v2.5/RUN09/P21/RUN09-P21-E1-captura.jpg`)
  - RUN09-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.5/RUN09/P21/RUN09-P21-E2-captura.jpg`)
  - RUN09-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.5/RUN09/P21/RUN09-P21-E3-datos.json`)
  - RUN09-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P21/RUN09-P21-E4-red.json`)
  - RUN09-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P21/RUN09-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:07:07-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 7f7b1589-b3af-4e61-ad7e-b0074a8769ce, bbc5d84b-3a2a-4254-9530-d2156e10b747, cc83bca2-c416-48c1-b595-8d6eb1667105
- **Evidencias:**
  - RUN09-P22-E1: Mi cuenta sin sesión (`evidencias/v2.5/RUN09/P22/RUN09-P22-E1-captura.jpg`)
  - RUN09-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.5/RUN09/P22/RUN09-P22-E2-captura.jpg`)
  - RUN09-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P22/RUN09-P22-E3-red.json`)
  - RUN09-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P22/RUN09-P22-E4-logs.txt`)

## P23 (CA10): Aprobada

- **Inicio:** 2026-11-27T00:07:08-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** Primero: aviso de completar con un correo válido, sin S17. Después: S17 201 y "¡Gracias …! Recibimos tu mensaje…" El mensaje queda en fn_clients.contact_messages.
- **Resultado observado:**
  - La pantalla muestra "Completa todos los campos con un correo válido." en #confirmacion-contacto.
  - No se envió S17 con el correo inválido.
  - La pantalla muestra "¡Gracias Camila! Recibimos tu mensaje" en #confirmacion-contacto.
  - MongoDB guardó el mensaje.
  - S17 respondió 201.
- **Identificadores de correlación del frontend:** 049f646d-baa4-4c78-9052-d4c613754475
- **Evidencias:**
  - RUN09-P23-E1: Confirmación del contacto (`evidencias/v2.5/RUN09/P23/RUN09-P23-E1-captura.jpg`)
  - RUN09-P23-E2: Mensaje en fn_clients.contact_messages (`evidencias/v2.5/RUN09/P23/RUN09-P23-E2-datos.json`)
  - RUN09-P23-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P23/RUN09-P23-E3-red.json`)
  - RUN09-P23-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P23/RUN09-P23-E4-logs.txt`)

## P24 (CA11): Aprobada

- **Inicio:** 2026-11-27T00:07:09-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S15 200 y aviso de datos guardados. S16 204 y la fila muestra Activo: No. El login de pedro responde 403.
- **Resultado observado:**
  - La pantalla muestra "Se guardaron los datos de" en #aviso-clientes.
  - MongoDB: la comuna de pedro es Ñuñoa.
  - La pantalla muestra "Se dio de baja a" en #aviso-clientes.
  - La fila de pedro muestra Activo: No.
  - La pantalla muestra "Cuenta deshabilitada" en #error-login-general.
  - Respuestas: [('PUT', 200), ('DELETE', 204), ('POST', 403)].
- **Identificadores de correlación del frontend:** 1334cc29-b7a8-4922-abb1-13953626c0c5, 22ea91a3-6104-407e-812d-0eb388c48953, 5c29c741-83a8-4ff1-9d88-de0da7a92d94, 8259d93e-16fa-46a0-986b-b783be324061, 99d4dbd3-ffd7-4896-a1b8-796bc034446f, bcd9b72f-d998-4228-be35-4960e1efb890, e7d3c166-405d-4c8d-b39c-005d43759352
- **Evidencias:**
  - RUN09-P24-E1: Cliente editado y dado de baja (`evidencias/v2.5/RUN09/P24/RUN09-P24-E1-captura.jpg`)
  - RUN09-P24-E2: Pedro en clients y users (`evidencias/v2.5/RUN09/P24/RUN09-P24-E2-datos.json`)
  - RUN09-P24-E3: Inicio de sesión de la cuenta dada de baja (`evidencias/v2.5/RUN09/P24/RUN09-P24-E3-captura.jpg`)
  - RUN09-P24-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P24/RUN09-P24-E4-red.json`)
  - RUN09-P24-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P24/RUN09-P24-E5-logs.txt`)

## P25 (CA12): Aprobada

- **Inicio:** 2026-11-27T00:07:11-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** S30 201 y S31 200 con sus avisos. Al entrar, la cuenta llega a despacho.html y ve el enlace Despacho, no Cajero.
- **Resultado observado:**
  - La pantalla muestra "Se creó cajero2.run09.escritorio@frionatural.cl" en #aviso-usuarios.
  - La pantalla muestra "quedó con el perfil despacho" en #aviso-usuarios.
  - MongoDB: el usuario tiene el perfil ['despacho'].
  - La página llega a /despacho.html.
  - La cuenta ve el enlace Despacho y no el de Cajero.
- **Identificadores de correlación del frontend:** 4a1987e2-830d-407b-a81e-5a9bcc9b0292, 5c01947b-0e2a-46ef-927c-fb5a4d1f9bf4, 5e4d4924-b649-4b9f-90c2-1427ea197d8a, 5ed5d416-20ce-4462-8cde-e6419996018d, 667da4da-2027-4d63-b68a-dd1a8592c0f7, 9274311e-e62e-43f7-aa7d-fb7f21061fc2, 9c435d08-5c99-4558-a18f-c145f0c69bd1, b042f048-9cdd-451f-a7ad-dfebe37ab3f7, e4409619-bfbe-44a8-abb5-4f05c50dc230
- **Evidencias:**
  - RUN09-P25-E1: Usuario creado y con perfil cambiado (`evidencias/v2.5/RUN09/P25/RUN09-P25-E1-captura.jpg`)
  - RUN09-P25-E2: Usuario en fn_auth.users (`evidencias/v2.5/RUN09/P25/RUN09-P25-E2-datos.json`)
  - RUN09-P25-E3: La cuenta nueva entra con el perfil despacho (`evidencias/v2.5/RUN09/P25/RUN09-P25-E3-captura.jpg`)
  - RUN09-P25-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P25/RUN09-P25-E4-red.json`)
  - RUN09-P25-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P25/RUN09-P25-E5-logs.txt`)

## P26 (CA12): Aprobada

- **Inicio:** 2026-11-27T00:07:13-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** Mensaje "Tu cuenta no tiene permiso para ver esta página." La API responde 403.
- **Resultado observado:**
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-administracion.
  - S29 forzado desde la consola respondió 403.
- **Identificadores de correlación del frontend:** 94c529fe-e548-4bc0-bd5c-0f45b677519e
- **Evidencias:**
  - RUN09-P26-E1: Administración vista por un cliente (`evidencias/v2.5/RUN09/P26/RUN09-P26-E1-captura.jpg`)
  - RUN09-P26-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P26/RUN09-P26-E2-red.json`)
  - RUN09-P26-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P26/RUN09-P26-E3-logs.txt`)

## P27 (CA13): Aprobada

- **Inicio:** 2026-11-27T00:07:14-03:00 · **Duración:** 3.5 s
- **Resultado esperado:** En menos de 5 s aparece el evento del pedido y la fila en la tabla. S22 200 y el pedido queda EN_PREPARACION en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Preparación: ana pagó el pedido PED-000005 (pedido y aviso por la API).
  - El evento PAGADO de PED-000005 apareció en el panel en 1.21 s.
  - La pantalla muestra "El pedido PED-000005 pasó a EN_PREPARACION." en #aviso-despacho.
  - MongoDB: el pedido quedó EN_PREPARACION.
- **Identificadores de correlación del frontend:** 0844c21b-65da-40bc-bfe6-6c875a93d1fb, 3054af0b-5996-4bd1-a064-c7164a64b4c4, b836b863-18d5-4289-ba51-2d15c7a9f73f, de5e3a3a-e0a9-4d06-a66b-e28a699c0110, ea9ae67d-e35c-4105-96a5-452414668342, f37216c8-423a-45ec-9d09-b7adbecbbeff
- **Evidencias:**
  - RUN09-P27-E1: Pedido recibido en vivo en el panel de despacho (`evidencias/v2.5/RUN09/P27/RUN09-P27-E1-captura.jpg`)
  - RUN09-P27-E2: Pedido en MongoDB después de avanzar (`evidencias/v2.5/RUN09/P27/RUN09-P27-E2-datos.json`)
  - RUN09-P27-E3: Pedido en preparación (`evidencias/v2.5/RUN09/P27/RUN09-P27-E3-captura.jpg`)
  - RUN09-P27-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P27/RUN09-P27-E4-red.json`)
  - RUN09-P27-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P27/RUN09-P27-E5-logs.txt`)

## P28 (CA13): Aprobada

- **Inicio:** 2026-11-27T00:07:18-03:00 · **Duración:** 6.5 s
- **Resultado esperado:** El indicador vuelve a "En vivo" después de la reconexión. El evento del pedido nuevo aparece sin recargar la página.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Se reinició el contenedor orders.
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - El evento del pedido PED-000006 llegó sin recargar la página.
- **Identificadores de correlación del frontend:** 42559c9c-c7aa-4816-99ed-ccff213a9db4, 45fcdd86-1aea-4486-93f4-80198131f8c4, d48a111a-26d0-4204-b005-00768dd1ec70, e3b265a1-113a-4db5-a256-fe7ba925b1e7
- **Evidencias:**
  - RUN09-P28-E1: Panel reconectado y recibiendo eventos (`evidencias/v2.5/RUN09/P28/RUN09-P28-E1-captura.jpg`)
  - RUN09-P28-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P28/RUN09-P28-E2-red.json`)
  - RUN09-P28-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P28/RUN09-P28-E3-logs.txt`)

## P29 (CA14): Aprobada

- **Inicio:** 2026-11-27T00:07:24-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** S23 201 con neto + IVA = total. La segunda emisión devuelve el mismo número. Ana ve la boleta con el mismo número.
- **Resultado observado:**
  - La pantalla muestra "del pedido PED-000001" en #aviso-cajero.
  - La segunda emisión devolvió la misma boleta N° 1.
  - MongoDB: una boleta con neto 10252 + IVA 1948 = 12200.
  - La pantalla muestra "Boleta N° 1" en #aviso-accion-pedido.
- **Identificadores de correlación del frontend:** 221a67e8-027a-4fde-92cf-c6bf9773d99e, 26d0bf0d-d894-4a14-9d02-36c175485d09, 2c650895-472e-458c-87c0-5ce2dbcea06a, 57130f3d-a763-449e-b659-095e345ea366, 71578c0a-f5e2-41b7-9497-197d71f98a33, c7c83b84-6556-4bc8-bbd9-d0ee2bc10110
- **Evidencias:**
  - RUN09-P29-E1: Boleta emitida (`evidencias/v2.5/RUN09/P29/RUN09-P29-E1-captura.jpg`)
  - RUN09-P29-E2: Boletas del pedido en fn_orders.receipts (`evidencias/v2.5/RUN09/P29/RUN09-P29-E2-datos.json`)
  - RUN09-P29-E3: Ana ve la boleta en Mis pedidos (`evidencias/v2.5/RUN09/P29/RUN09-P29-E3-captura.jpg`)
  - RUN09-P29-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P29/RUN09-P29-E4-red.json`)
  - RUN09-P29-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P29/RUN09-P29-E5-logs.txt`)

## P30 (CA15): Aprobada

- **Inicio:** 2026-11-27T00:07:27-03:00 · **Duración:** 7.4 s
- **Resultado esperado:** El total coincide con la suma de los pedidos pagados en MongoDB y se muestra la frescura. El cajero ve "Tu cuenta no tiene permiso para ver esta página." y S25 responde 403.
- **Resultado observado:**
  - El total del reporte (23900) coincide con la suma en MongoDB (23900).
  - La pantalla muestra "Datos procesados hasta el evento" en #reporte-frescura.
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-reporte.
  - S25 pedido por el cajero respondió 403.
- **Identificadores de correlación del frontend:** 88c16715-f789-43df-a792-afe323e2c334, ec1fcfc1-bde7-4236-86bb-e3355fe4858c
- **Evidencias:**
  - RUN09-P30-E1: Pedidos vendidos del mes en fn_orders.orders (`evidencias/v2.5/RUN09/P30/RUN09-P30-E1-datos.json`)
  - RUN09-P30-E2: Reporte del dueño (`evidencias/v2.5/RUN09/P30/RUN09-P30-E2-captura.jpg`)
  - RUN09-P30-E3: Reporte visto por el cajero (`evidencias/v2.5/RUN09/P30/RUN09-P30-E3-captura.jpg`)
  - RUN09-P30-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P30/RUN09-P30-E4-red.json`)
  - RUN09-P30-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P30/RUN09-P30-E5-logs.txt`)

## P32 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:07:34-03:00 · **Duración:** 2.8 s
- **Resultado esperado:** Después de 20 intentos el gateway responde 429 "Demasiadas solicitudes, intenta en un minuto" y la interfaz lo muestra.
- **Resultado observado:**
  - La pantalla muestra "Demasiadas solicitudes, intenta en un minuto" en #error-login-general.
  - Respuestas de S07: 9 veces 401 y 1 veces 429.
  - El gateway respondió 429 al superar el límite.
- **Identificadores de correlación del frontend:** 25263ef8-ddf6-4f4a-a366-991917a69460, 30d57cc4-ee91-475d-874b-0f2bc393504a, 4998c762-2685-4165-9693-439d93f2d173, 51a46995-fe38-4a60-ab06-5587553c832a, 96a750b0-cbe8-42f7-ad9f-bcbb5fc54141, 9e9de75e-ea83-40ad-b978-7beacd646cca, b86f11ea-c99a-4e4e-9a3e-aa5e23cd7a38, bba27d29-8493-4caa-8ca0-378654a70531, ec25658e-c469-48e4-a9ca-30921f279e93, fc0b63c0-bbfd-4cb0-8e6a-33e75581ced1
- **Evidencias:**
  - RUN09-P32-E1: Límite de intentos de inicio de sesión (`evidencias/v2.5/RUN09/P32/RUN09-P32-E1-captura.jpg`)
  - RUN09-P32-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN09/P32/RUN09-P32-E2-red.json`)
  - RUN09-P32-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN09/P32/RUN09-P32-E3-logs.txt`)
