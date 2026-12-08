# Registro de la ejecución RUN10

| Campo | Valor |
|---|---|
| Ejecución | RUN10 |
| Fecha y hora de inicio | 2026-11-27T00:07:53-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.5 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-27T00:08:42-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:07:53-03:00 · **Duración:** 1.6 s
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
- **Identificadores de correlación del frontend:** 4ad1bbf5-3d99-44b3-876a-0c1b7d173e3d, 654fce3d-c9e7-4d1d-af7f-b813f9f6047c, 869b82b7-163f-4a14-974a-f3be91bc189d, c26bfda4-b4d2-4d68-98cb-eff988208eaa
- **Evidencias:**
  - RUN10-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.5/RUN10/P01/RUN10-P01-E1-captura.jpg`)
  - RUN10-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.5/RUN10/P01/RUN10-P01-E2-captura.jpg`)
  - RUN10-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P01/RUN10-P01-E3-red.json`)
  - RUN10-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P01/RUN10-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-27T00:07:55-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** ab9a4e34-1cac-4065-99b4-dce6aa0d1fad
- **Evidencias:**
  - RUN10-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.5/RUN10/P02/RUN10-P02-E1-captura.jpg`)
  - RUN10-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P02/RUN10-P02-E2-red.json`)
  - RUN10-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P02/RUN10-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:07:56-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 1ea66d4a-355a-4bb4-aea6-1d246d44ce47, 3d842abc-f3f5-4461-9b16-48007b2df623, 42ddab0b-6b81-4b53-bc97-8b019c1d0e3d, 8d923f82-5ba5-40ea-9959-a77f41846cce, bbd988ac-b9c7-4c8e-92b2-dc511eadde06, cfb1971e-6eac-466e-8c4a-531807ba48ac
- **Evidencias:**
  - RUN10-P03-E1: Inventario antes del cambio (`evidencias/v2.5/RUN10/P03/RUN10-P03-E1-captura.jpg`)
  - RUN10-P03-E2: Inventario después de recargar (`evidencias/v2.5/RUN10/P03/RUN10-P03-E2-captura.jpg`)
  - RUN10-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.5/RUN10/P03/RUN10-P03-E3-datos.json`)
  - RUN10-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P03/RUN10-P03-E4-red.json`)
  - RUN10-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P03/RUN10-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:07:58-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 061c7456-cae8-410f-b629-fac52c09966b, 1fd95ba5-8187-458c-bf1c-4c6df6754aee, 2616628d-23d4-45c0-86a1-2f736255b978, 48dc68f2-064d-4023-b177-541ab09f66f6, a59650f9-a9ac-44d4-b205-be96c092fecb, b68a25fb-bf81-48bc-bbee-d0aec091cf97, dbd3dc8e-5036-4201-baa9-f3ad0ac8b9f5
- **Evidencias:**
  - RUN10-P04-E1: Producto agregado (`evidencias/v2.5/RUN10/P04/RUN10-P04-E1-captura.jpg`)
  - RUN10-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.5/RUN10/P04/RUN10-P04-E2-datos.json`)
  - RUN10-P04-E3: Producto eliminado (`evidencias/v2.5/RUN10/P04/RUN10-P04-E3-captura.jpg`)
  - RUN10-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.5/RUN10/P04/RUN10-P04-E4-datos.json`)
  - RUN10-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P04/RUN10-P04-E5-red.json`)
  - RUN10-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P04/RUN10-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:07:59-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 0b113af3-d7b7-4cfa-8b13-2046b2bed1b4, 4f31301b-ec94-43c9-a778-20a83f110368
- **Evidencias:**
  - RUN10-P05-E1: Inventario visto por el dueño (`evidencias/v2.5/RUN10/P05/RUN10-P05-E1-captura.jpg`)
  - RUN10-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P05/RUN10-P05-E2-red.json`)
  - RUN10-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P05/RUN10-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:08:00-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** a1ea8cc0-c483-4f85-9515-5af1225accf3
- **Evidencias:**
  - RUN10-P06-E1: Aviso de stock inválido (`evidencias/v2.5/RUN10/P06/RUN10-P06-E1-captura.jpg`)
  - RUN10-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P06/RUN10-P06-E2-red.json`)
  - RUN10-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P06/RUN10-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-27T00:08:01-03:00 · **Duración:** 10.4 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 0ba9d5a4-c54b-4731-abae-de754bac9dfb, ad3441ea-4ea5-41fb-8a97-f7fa1fe50eb2, f25690ab-718e-4282-9137-48b83b6fe0ef
- **Evidencias:**
  - RUN10-P07-E1: Inventario con el servicio detenido (`evidencias/v2.5/RUN10/P07/RUN10-P07-E1-captura.jpg`)
  - RUN10-P07-E2: Inventario recuperado (`evidencias/v2.5/RUN10/P07/RUN10-P07-E2-captura.jpg`)
  - RUN10-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P07/RUN10-P07-E3-red.json`)
  - RUN10-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P07/RUN10-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-27T00:08:12-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 4db2d0f4-93cb-4d73-841c-985749bbbb3e, 68e393ea-8db9-4370-bd3e-9a91b097d970
- **Evidencias:**
  - RUN10-P08-E1: Productos de S01 (available=true) (`evidencias/v2.5/RUN10/P08/RUN10-P08-E1-datos.json`)
  - RUN10-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.5/RUN10/P08/RUN10-P08-E2-captura.jpg`)
  - RUN10-P08-E3: Carta sin el producto 6 (`evidencias/v2.5/RUN10/P08/RUN10-P08-E3-captura.jpg`)
  - RUN10-P08-E4: Producto 6 en MongoDB (`evidencias/v2.5/RUN10/P08/RUN10-P08-E4-datos.json`)
  - RUN10-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P08/RUN10-P08-E5-red.json`)
  - RUN10-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P08/RUN10-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:08:14-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 0f6adc0a-c700-47ca-9d51-3fdb2ce8ef23, 0fdc09e8-bc98-47b2-87a3-29ef0ab0e0d8, aa57c16a-4736-4b77-b5bf-d47b98cfd5a0, c37317ee-663b-4840-bc3b-7670ce169def
- **Evidencias:**
  - RUN10-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.5/RUN10/P09/RUN10-P09-E1-captura.jpg`)
  - RUN10-P09-E2: Página de pago con el pedido creado (`evidencias/v2.5/RUN10/P09/RUN10-P09-E2-captura.jpg`)
  - RUN10-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.5/RUN10/P09/RUN10-P09-E3-datos.json`)
  - RUN10-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.5/RUN10/P09/RUN10-P09-E4-datos.json`)
  - RUN10-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P09/RUN10-P09-E5-red.json`)
  - RUN10-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P09/RUN10-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:08:15-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** da1d3bfd-a6d1-4bbd-83b9-4015c06e7d1b, f7ce261c-ffbf-4313-9185-4693959af517
- **Evidencias:**
  - RUN10-P10-E1: Rechazo por falta de stock (`evidencias/v2.5/RUN10/P10/RUN10-P10-E1-captura.jpg`)
  - RUN10-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.5/RUN10/P10/RUN10-P10-E2-datos.json`)
  - RUN10-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P10/RUN10-P10-E3-red.json`)
  - RUN10-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P10/RUN10-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-27T00:08:17-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** b264a232-52f0-4dfe-ade2-13e97adebb89
- **Evidencias:**
  - RUN10-P33-E1: Carrito guardado en el navegador (`evidencias/v2.5/RUN10/P33/RUN10-P33-E1-datos.json`)
  - RUN10-P33-E2: Cantidad limitada a 50 (`evidencias/v2.5/RUN10/P33/RUN10-P33-E2-captura.jpg`)
  - RUN10-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P33/RUN10-P33-E3-red.json`)
  - RUN10-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P33/RUN10-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:08:18-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 134e3dcd-5373-43b3-b967-6289475fde3a, c25a9525-22f1-447f-9aac-711bb05b0fc0, c5d92b1a-2a42-42ae-bdd2-d35363c0258c
- **Evidencias:**
  - RUN10-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.5/RUN10/P11/RUN10-P11-E1-captura.jpg`)
  - RUN10-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.5/RUN10/P11/RUN10-P11-E2-datos.json`)
  - RUN10-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.5/RUN10/P11/RUN10-P11-E3-captura.jpg`)
  - RUN10-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.5/RUN10/P11/RUN10-P11-E4-datos.json`)
  - RUN10-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P11/RUN10-P11-E5-red.json`)
  - RUN10-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P11/RUN10-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-27T00:08:21-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN10-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.5/RUN10/P12/RUN10-P12-E1-datos.json`)
  - RUN10-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.5/RUN10/P12/RUN10-P12-E2-datos.json`)
  - RUN10-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P12/RUN10-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:08:22-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 4466a889-7aad-46f2-bfae-b2a2d0300757, 52de3e56-b162-4f9a-8722-bd892366907e
- **Evidencias:**
  - RUN10-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.5/RUN10/P13/RUN10-P13-E1-datos.json`)
  - RUN10-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.5/RUN10/P13/RUN10-P13-E2-captura.jpg`)
  - RUN10-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P13/RUN10-P13-E3-red.json`)
  - RUN10-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P13/RUN10-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:08:23-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 41663168-98b2-4ee4-ab67-f2d756261c2d, 936dab1d-d5c1-44ed-b1a1-77daf1cdcc1f
- **Evidencias:**
  - RUN10-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.5/RUN10/P14/RUN10-P14-E1-datos.json`)
  - RUN10-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.5/RUN10/P14/RUN10-P14-E2-captura.jpg`)
  - RUN10-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P14/RUN10-P14-E3-red.json`)
  - RUN10-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P14/RUN10-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-27T00:08:25-03:00 · **Duración:** 10.0 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 2b0a6d4c-8f85-41f6-88f8-0e14e2b0c19b, 7cbc230f-dc1d-4034-bf42-e3ba057f3ed7, b6fb5f8b-72b4-44bf-97cc-7d6d539a0c71, efde8642-69e3-47a9-b7f3-b04aaa3da20f
- **Evidencias:**
  - RUN10-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.5/RUN10/P15/RUN10-P15-E1-captura.jpg`)
  - RUN10-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.5/RUN10/P15/RUN10-P15-E2-captura.jpg`)
  - RUN10-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P15/RUN10-P15-E3-red.json`)
  - RUN10-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P15/RUN10-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:08:35-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run10.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run10.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 83b65116-50c9-47e5-9a3f-61cce99904d1, b18c74e3-3f54-4d61-829c-b96583599495, d21a9a25-0472-4492-843d-ea298ff73432
- **Evidencias:**
  - RUN10-P19-E1: Correo verificado (`evidencias/v2.5/RUN10/P19/RUN10-P19-E1-captura.jpg`)
  - RUN10-P19-E2: Usuario y cliente creados (`evidencias/v2.5/RUN10/P19/RUN10-P19-E2-datos.json`)
  - RUN10-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.5/RUN10/P19/RUN10-P19-E3-captura.jpg`)
  - RUN10-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P19/RUN10-P19-E4-red.json`)
  - RUN10-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P19/RUN10-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-27T00:08:37-03:00 · **Duración:** 2.4 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 562fb4ec-06c4-4b93-a53c-5339bd878c68, 8812f076-3b59-4b53-9e97-b93b4d83057b, cb433636-fb65-41eb-a284-da760f317e82
- **Evidencias:**
  - RUN10-P20-E1: RUT inválido rechazado (`evidencias/v2.5/RUN10/P20/RUN10-P20-E1-captura.jpg`)
  - RUN10-P20-E2: Código inválido rechazado (`evidencias/v2.5/RUN10/P20/RUN10-P20-E2-captura.jpg`)
  - RUN10-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.5/RUN10/P20/RUN10-P20-E3-captura.jpg`)
  - RUN10-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P20/RUN10-P20-E4-red.json`)
  - RUN10-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P20/RUN10-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:08:39-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 02d91319-14f6-4e3b-a721-2ae3686bcb38, 1e95fef0-04cc-4945-bc53-e722a3095f32, 77ddb2db-1296-45a7-a5cd-62f27ad94607, 850a1c0c-d164-4eb3-8607-fbb437f88de3, d7e099a8-f79d-44a8-b8f9-4dc1bd835107
- **Evidencias:**
  - RUN10-P21-E1: Datos guardados (`evidencias/v2.5/RUN10/P21/RUN10-P21-E1-captura.jpg`)
  - RUN10-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.5/RUN10/P21/RUN10-P21-E2-captura.jpg`)
  - RUN10-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.5/RUN10/P21/RUN10-P21-E3-datos.json`)
  - RUN10-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P21/RUN10-P21-E4-red.json`)
  - RUN10-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P21/RUN10-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-27T00:08:41-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 421e5118-48d6-41ae-8717-338dfddd517a, 4484e89f-7b23-42d2-ab05-e58ca4e98e1c, 74a73261-5d6d-46e1-90b7-2c588aea2b6a
- **Evidencias:**
  - RUN10-P22-E1: Mi cuenta sin sesión (`evidencias/v2.5/RUN10/P22/RUN10-P22-E1-captura.jpg`)
  - RUN10-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.5/RUN10/P22/RUN10-P22-E2-captura.jpg`)
  - RUN10-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN10/P22/RUN10-P22-E3-red.json`)
  - RUN10-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN10/P22/RUN10-P22-E4-logs.txt`)
