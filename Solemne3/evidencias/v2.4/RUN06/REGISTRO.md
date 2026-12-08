# Registro de la ejecución RUN06

| Campo | Valor |
|---|---|
| Ejecución | RUN06 |
| Fecha y hora de inicio | 2026-11-26T23:56:00-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.4 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-26T23:56:49-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:56:00-03:00 · **Duración:** 1.7 s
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
- **Identificadores de correlación del frontend:** 9874b5cb-3247-43c6-8780-9ff1c746086f, d8124171-db9b-412b-9bb7-dd6a65878b7d, d87a38d5-6d3f-41bd-b194-c1c64829ee15, f25ae9aa-13ed-4e9c-8c8a-d8dc03d12f25
- **Evidencias:**
  - RUN06-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.4/RUN06/P01/RUN06-P01-E1-captura.jpg`)
  - RUN06-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.4/RUN06/P01/RUN06-P01-E2-captura.jpg`)
  - RUN06-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P01/RUN06-P01-E3-red.json`)
  - RUN06-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P01/RUN06-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:56:02-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 46786e01-5d8f-459e-a15c-ac6f7c7cf9ec
- **Evidencias:**
  - RUN06-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.4/RUN06/P02/RUN06-P02-E1-captura.jpg`)
  - RUN06-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P02/RUN06-P02-E2-red.json`)
  - RUN06-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P02/RUN06-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:56:03-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 196d2db8-b419-4a67-9af7-04a06172625f, 1db8bb41-fd35-480f-914f-726032095c8d, 281105b7-b879-44b0-b939-48e10b2209f4, a7adac5a-0e55-42b0-830f-d16c99c362b5, c1e1ecab-ffa4-4efe-bae1-f7c45785c918, e5c712ba-9519-41b4-b54f-edc6e2bbecde
- **Evidencias:**
  - RUN06-P03-E1: Inventario antes del cambio (`evidencias/v2.4/RUN06/P03/RUN06-P03-E1-captura.jpg`)
  - RUN06-P03-E2: Inventario después de recargar (`evidencias/v2.4/RUN06/P03/RUN06-P03-E2-captura.jpg`)
  - RUN06-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.4/RUN06/P03/RUN06-P03-E3-datos.json`)
  - RUN06-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P03/RUN06-P03-E4-red.json`)
  - RUN06-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P03/RUN06-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:56:05-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 0b660c60-20a5-4953-a4cf-8c8630435575, 110373ff-e9a5-4b11-887a-0a1e12bcff6f, 6c087c9a-de67-4f96-af73-7166e0f28c74, 6f8599b4-df52-493a-ae05-45ee767b1be8, 79d6d346-d087-4d1a-ba45-e3d6fed8777b, 866b5ee2-920b-4301-a944-deb24a267887, 91ead2fa-1510-4722-bd6e-948fefd62f76
- **Evidencias:**
  - RUN06-P04-E1: Producto agregado (`evidencias/v2.4/RUN06/P04/RUN06-P04-E1-captura.jpg`)
  - RUN06-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.4/RUN06/P04/RUN06-P04-E2-datos.json`)
  - RUN06-P04-E3: Producto eliminado (`evidencias/v2.4/RUN06/P04/RUN06-P04-E3-captura.jpg`)
  - RUN06-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.4/RUN06/P04/RUN06-P04-E4-datos.json`)
  - RUN06-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P04/RUN06-P04-E5-red.json`)
  - RUN06-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P04/RUN06-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:56:07-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 4077a893-f649-4e8d-8e0a-f6db1f0e6903, c4db4185-3e41-4696-85e0-9c90432d6e77
- **Evidencias:**
  - RUN06-P05-E1: Inventario visto por el dueño (`evidencias/v2.4/RUN06/P05/RUN06-P05-E1-captura.jpg`)
  - RUN06-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P05/RUN06-P05-E2-red.json`)
  - RUN06-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P05/RUN06-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:56:08-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** 4727c355-c0f0-4893-ac6e-69befcfe1170
- **Evidencias:**
  - RUN06-P06-E1: Aviso de stock inválido (`evidencias/v2.4/RUN06/P06/RUN06-P06-E1-captura.jpg`)
  - RUN06-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P06/RUN06-P06-E2-red.json`)
  - RUN06-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P06/RUN06-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:56:09-03:00 · **Duración:** 9.9 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 2ea63ee9-4f33-40b7-9c80-6d5860fff3b1, 32e2df36-9f78-4cf3-9abf-c24bf9f66a22, 542fe72f-b002-4d8d-95ea-8c8c60d57ea6
- **Evidencias:**
  - RUN06-P07-E1: Inventario con el servicio detenido (`evidencias/v2.4/RUN06/P07/RUN06-P07-E1-captura.jpg`)
  - RUN06-P07-E2: Inventario recuperado (`evidencias/v2.4/RUN06/P07/RUN06-P07-E2-captura.jpg`)
  - RUN06-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P07/RUN06-P07-E3-red.json`)
  - RUN06-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P07/RUN06-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:56:19-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 1c0074e7-7fb1-475a-b2d8-36888c7149d4, fbe08d83-6319-4cf6-b4e6-24da324d02ba
- **Evidencias:**
  - RUN06-P08-E1: Productos de S01 (available=true) (`evidencias/v2.4/RUN06/P08/RUN06-P08-E1-datos.json`)
  - RUN06-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.4/RUN06/P08/RUN06-P08-E2-captura.jpg`)
  - RUN06-P08-E3: Carta sin el producto 6 (`evidencias/v2.4/RUN06/P08/RUN06-P08-E3-captura.jpg`)
  - RUN06-P08-E4: Producto 6 en MongoDB (`evidencias/v2.4/RUN06/P08/RUN06-P08-E4-datos.json`)
  - RUN06-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P08/RUN06-P08-E5-red.json`)
  - RUN06-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P08/RUN06-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:56:21-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 6fa50243-05de-4c9c-88d7-e05d760145fd, ab38d9eb-f787-409f-86ea-fa7f0cb60246, cd4cfae5-3ebb-439a-905b-42f1578c6c2e, f79ce406-2d56-42cc-a722-bd39cb391c09
- **Evidencias:**
  - RUN06-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.4/RUN06/P09/RUN06-P09-E1-captura.jpg`)
  - RUN06-P09-E2: Página de pago con el pedido creado (`evidencias/v2.4/RUN06/P09/RUN06-P09-E2-captura.jpg`)
  - RUN06-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.4/RUN06/P09/RUN06-P09-E3-datos.json`)
  - RUN06-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.4/RUN06/P09/RUN06-P09-E4-datos.json`)
  - RUN06-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P09/RUN06-P09-E5-red.json`)
  - RUN06-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P09/RUN06-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:56:23-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 562c2de8-747e-4b38-967c-5060fd06bf67, 9a5b44f2-e1e0-44f2-b502-5d6917ccda10
- **Evidencias:**
  - RUN06-P10-E1: Rechazo por falta de stock (`evidencias/v2.4/RUN06/P10/RUN06-P10-E1-captura.jpg`)
  - RUN06-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.4/RUN06/P10/RUN06-P10-E2-datos.json`)
  - RUN06-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P10/RUN06-P10-E3-red.json`)
  - RUN06-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P10/RUN06-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:56:24-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 4c0453d8-f97c-41ee-837a-2d3107eae33b
- **Evidencias:**
  - RUN06-P33-E1: Carrito guardado en el navegador (`evidencias/v2.4/RUN06/P33/RUN06-P33-E1-datos.json`)
  - RUN06-P33-E2: Cantidad limitada a 50 (`evidencias/v2.4/RUN06/P33/RUN06-P33-E2-captura.jpg`)
  - RUN06-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P33/RUN06-P33-E3-red.json`)
  - RUN06-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P33/RUN06-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:56:25-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 38b3da2f-370f-4051-8980-ec40a89fe532, 5bec433f-be14-4767-b024-ca52f4ea1100, 838de346-a771-42e0-ac55-78d89888c4fb
- **Evidencias:**
  - RUN06-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.4/RUN06/P11/RUN06-P11-E1-captura.jpg`)
  - RUN06-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.4/RUN06/P11/RUN06-P11-E2-datos.json`)
  - RUN06-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.4/RUN06/P11/RUN06-P11-E3-captura.jpg`)
  - RUN06-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.4/RUN06/P11/RUN06-P11-E4-datos.json`)
  - RUN06-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P11/RUN06-P11-E5-red.json`)
  - RUN06-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P11/RUN06-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:56:28-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN06-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.4/RUN06/P12/RUN06-P12-E1-datos.json`)
  - RUN06-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.4/RUN06/P12/RUN06-P12-E2-datos.json`)
  - RUN06-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P12/RUN06-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:56:29-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 444c4bbf-c91d-4e35-b4fb-261154bd845b, ff043921-e89f-49d8-acc9-a300c28eecf0
- **Evidencias:**
  - RUN06-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.4/RUN06/P13/RUN06-P13-E1-datos.json`)
  - RUN06-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.4/RUN06/P13/RUN06-P13-E2-captura.jpg`)
  - RUN06-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P13/RUN06-P13-E3-red.json`)
  - RUN06-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P13/RUN06-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:56:30-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 2088c97b-4c2c-463b-8054-b4132c23bafc, 51119b40-48c0-4d9b-9939-bc4ba24a87d1
- **Evidencias:**
  - RUN06-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.4/RUN06/P14/RUN06-P14-E1-datos.json`)
  - RUN06-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.4/RUN06/P14/RUN06-P14-E2-captura.jpg`)
  - RUN06-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P14/RUN06-P14-E3-red.json`)
  - RUN06-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P14/RUN06-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:56:32-03:00 · **Duración:** 9.8 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 2a6a3f52-5bef-49de-acba-052e4c2237ec, 5012458b-229e-422f-996a-c71fd333e36c, 99dfe10d-38ca-4693-8a32-83004ba74174, eebea12f-5ca4-43ef-ad08-63400745f0eb
- **Evidencias:**
  - RUN06-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.4/RUN06/P15/RUN06-P15-E1-captura.jpg`)
  - RUN06-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.4/RUN06/P15/RUN06-P15-E2-captura.jpg`)
  - RUN06-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P15/RUN06-P15-E3-red.json`)
  - RUN06-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P15/RUN06-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:56:42-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run06.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run06.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 30af20cb-7dc0-4fe2-8bfa-85b8ebfd963c, 59016b94-45ad-4559-b371-d4bd874f90e1, 8f53130f-6e82-4976-93a1-4a1fb27ae06d
- **Evidencias:**
  - RUN06-P19-E1: Correo verificado (`evidencias/v2.4/RUN06/P19/RUN06-P19-E1-captura.jpg`)
  - RUN06-P19-E2: Usuario y cliente creados (`evidencias/v2.4/RUN06/P19/RUN06-P19-E2-datos.json`)
  - RUN06-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.4/RUN06/P19/RUN06-P19-E3-captura.jpg`)
  - RUN06-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P19/RUN06-P19-E4-red.json`)
  - RUN06-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P19/RUN06-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:56:44-03:00 · **Duración:** 2.8 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 25dd1e6d-0d68-4d2f-9d85-db8375fc01d6, dd158371-c418-4155-bd6d-4cc033df6733, e8e15595-9462-4569-ae97-c6a4ef567c3b
- **Evidencias:**
  - RUN06-P20-E1: RUT inválido rechazado (`evidencias/v2.4/RUN06/P20/RUN06-P20-E1-captura.jpg`)
  - RUN06-P20-E2: Código inválido rechazado (`evidencias/v2.4/RUN06/P20/RUN06-P20-E2-captura.jpg`)
  - RUN06-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.4/RUN06/P20/RUN06-P20-E3-captura.jpg`)
  - RUN06-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P20/RUN06-P20-E4-red.json`)
  - RUN06-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P20/RUN06-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:56:47-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 06fc61c0-1de7-4713-9493-7191c735e2ea, 0aca2355-7ef0-40b3-a921-0316e03cfe96, 55c677ec-6d92-4931-83db-91552511d663, a7d01ec6-f0cb-4a86-b159-0f41c56bb058, d533be14-386d-4e0e-b9bf-e26054a90816
- **Evidencias:**
  - RUN06-P21-E1: Datos guardados (`evidencias/v2.4/RUN06/P21/RUN06-P21-E1-captura.jpg`)
  - RUN06-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.4/RUN06/P21/RUN06-P21-E2-captura.jpg`)
  - RUN06-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.4/RUN06/P21/RUN06-P21-E3-datos.json`)
  - RUN06-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P21/RUN06-P21-E4-red.json`)
  - RUN06-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P21/RUN06-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:56:48-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 31427c19-3327-4b82-855c-10464c3673bc, acac287b-e8ce-4b2c-91c8-76d75b9b9809, fe5f80a4-57f1-4307-bf0a-0f15391fe783
- **Evidencias:**
  - RUN06-P22-E1: Mi cuenta sin sesión (`evidencias/v2.4/RUN06/P22/RUN06-P22-E1-captura.jpg`)
  - RUN06-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.4/RUN06/P22/RUN06-P22-E2-captura.jpg`)
  - RUN06-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.4/RUN06/P22/RUN06-P22-E3-red.json`)
  - RUN06-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.4/RUN06/P22/RUN06-P22-E4-logs.txt`)
