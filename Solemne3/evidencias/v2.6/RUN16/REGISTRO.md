# Registro de la ejecución RUN16

| Campo | Valor |
|---|---|
| Ejecución | RUN16 |
| Fecha y hora de inicio | 2026-11-28T14:56:18-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.6 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-28T14:57:08-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:56:19-03:00 · **Duración:** 2.1 s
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
- **Identificadores de correlación del frontend:** 067dec0d-ad29-4223-82d4-f8e716e05a74, 76fe9685-1c31-4ade-85ed-faa1c1f6b543, 80dced41-a098-4780-94cc-9e21b240c806, d0c736b8-2491-48e1-8b07-16d5f7588996
- **Evidencias:**
  - RUN16-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.6/RUN16/P01/RUN16-P01-E1-captura.jpg`)
  - RUN16-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.6/RUN16/P01/RUN16-P01-E2-captura.jpg`)
  - RUN16-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P01/RUN16-P01-E3-red.json`)
  - RUN16-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P01/RUN16-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-28T14:56:21-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** fb3ae94a-9d03-4700-855e-8a45365a3c66
- **Evidencias:**
  - RUN16-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.6/RUN16/P02/RUN16-P02-E1-captura.jpg`)
  - RUN16-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P02/RUN16-P02-E2-red.json`)
  - RUN16-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P02/RUN16-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:56:22-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 0c302e79-c8d9-46d0-b072-03b70ee987cf, 18521b0d-83e3-4af5-9c36-7c5a98bb9c79, 2ba58bcf-718d-4e58-96f0-464e29215c1e, 3a76b775-0c80-4ff9-9e61-ace6ce883983, aaf43fbb-dc9c-49dc-bec9-e4429371cb42, ba23714b-150f-430d-a47c-59b8274f33f4
- **Evidencias:**
  - RUN16-P03-E1: Inventario antes del cambio (`evidencias/v2.6/RUN16/P03/RUN16-P03-E1-captura.jpg`)
  - RUN16-P03-E2: Inventario después de recargar (`evidencias/v2.6/RUN16/P03/RUN16-P03-E2-captura.jpg`)
  - RUN16-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.6/RUN16/P03/RUN16-P03-E3-datos.json`)
  - RUN16-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P03/RUN16-P03-E4-red.json`)
  - RUN16-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P03/RUN16-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:56:23-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 3a844814-4b40-468b-8498-6a0c6088e552, 41aadb99-f75f-42d9-be67-b3dfb4b5a3bd, 59d2f2cb-d808-418d-a16f-0749cabf2e35, 78bdedcd-ca36-4678-b28e-09fa6e0a2123, 8ad26708-47a2-47e6-bf96-e72978f7f7f7, a38d616d-6c09-4281-a640-6c3c32db0856, adcf14bc-d096-4e71-b4ab-373db7341a8f
- **Evidencias:**
  - RUN16-P04-E1: Producto agregado (`evidencias/v2.6/RUN16/P04/RUN16-P04-E1-captura.jpg`)
  - RUN16-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.6/RUN16/P04/RUN16-P04-E2-datos.json`)
  - RUN16-P04-E3: Producto eliminado (`evidencias/v2.6/RUN16/P04/RUN16-P04-E3-captura.jpg`)
  - RUN16-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.6/RUN16/P04/RUN16-P04-E4-datos.json`)
  - RUN16-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P04/RUN16-P04-E5-red.json`)
  - RUN16-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P04/RUN16-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:56:25-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 34364a9f-96e3-43e2-9160-95464921c67a, d0f9d515-f5ab-4e08-aaba-23b87de77a23
- **Evidencias:**
  - RUN16-P05-E1: Inventario visto por el dueño (`evidencias/v2.6/RUN16/P05/RUN16-P05-E1-captura.jpg`)
  - RUN16-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P05/RUN16-P05-E2-red.json`)
  - RUN16-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P05/RUN16-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:56:26-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** e18a65c2-5619-425c-9b5e-903ca98dbfb5
- **Evidencias:**
  - RUN16-P06-E1: Aviso de stock inválido (`evidencias/v2.6/RUN16/P06/RUN16-P06-E1-captura.jpg`)
  - RUN16-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P06/RUN16-P06-E2-red.json`)
  - RUN16-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P06/RUN16-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-28T14:56:27-03:00 · **Duración:** 10.2 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 4c226a86-8719-47c8-8207-7fa3b11cc7ed, 8b1a8f72-ce1f-4e9e-99bf-455ef8b09e7c, a7cb3305-49fd-4f10-85a6-7a8c04f376db
- **Evidencias:**
  - RUN16-P07-E1: Inventario con el servicio detenido (`evidencias/v2.6/RUN16/P07/RUN16-P07-E1-captura.jpg`)
  - RUN16-P07-E2: Inventario recuperado (`evidencias/v2.6/RUN16/P07/RUN16-P07-E2-captura.jpg`)
  - RUN16-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P07/RUN16-P07-E3-red.json`)
  - RUN16-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P07/RUN16-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-28T14:56:37-03:00 · **Duración:** 2.2 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 1d7b9051-dd91-4f51-a4fb-ea104dca1a1f, 9a236870-1d7b-4145-a57e-cde95870b55f
- **Evidencias:**
  - RUN16-P08-E1: Productos de S01 (available=true) (`evidencias/v2.6/RUN16/P08/RUN16-P08-E1-datos.json`)
  - RUN16-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.6/RUN16/P08/RUN16-P08-E2-captura.jpg`)
  - RUN16-P08-E3: Carta sin el producto 6 (`evidencias/v2.6/RUN16/P08/RUN16-P08-E3-captura.jpg`)
  - RUN16-P08-E4: Producto 6 en MongoDB (`evidencias/v2.6/RUN16/P08/RUN16-P08-E4-datos.json`)
  - RUN16-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P08/RUN16-P08-E5-red.json`)
  - RUN16-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P08/RUN16-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:56:40-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 59e29d8c-e36e-4caf-b75c-029774f4ed10, 9d219a69-f810-475b-a469-003d5b038963, bdf21c0f-a2cf-42ae-8e0c-6fd92afc8b15, e4a75cad-80a9-4e16-afb5-1b09931bfba5
- **Evidencias:**
  - RUN16-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.6/RUN16/P09/RUN16-P09-E1-captura.jpg`)
  - RUN16-P09-E2: Página de pago con el pedido creado (`evidencias/v2.6/RUN16/P09/RUN16-P09-E2-captura.jpg`)
  - RUN16-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.6/RUN16/P09/RUN16-P09-E3-datos.json`)
  - RUN16-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.6/RUN16/P09/RUN16-P09-E4-datos.json`)
  - RUN16-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P09/RUN16-P09-E5-red.json`)
  - RUN16-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P09/RUN16-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:56:41-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 06f06562-6cc8-47f1-98ab-f106fd589975, 1c6f714e-be46-4deb-ac3f-e1fd3d9ca663
- **Evidencias:**
  - RUN16-P10-E1: Rechazo por falta de stock (`evidencias/v2.6/RUN16/P10/RUN16-P10-E1-captura.jpg`)
  - RUN16-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.6/RUN16/P10/RUN16-P10-E2-datos.json`)
  - RUN16-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P10/RUN16-P10-E3-red.json`)
  - RUN16-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P10/RUN16-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-28T14:56:43-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** 75e2b980-199f-45a0-82c8-2747ec1808e6
- **Evidencias:**
  - RUN16-P33-E1: Carrito guardado en el navegador (`evidencias/v2.6/RUN16/P33/RUN16-P33-E1-datos.json`)
  - RUN16-P33-E2: Cantidad limitada a 50 (`evidencias/v2.6/RUN16/P33/RUN16-P33-E2-captura.jpg`)
  - RUN16-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P33/RUN16-P33-E3-red.json`)
  - RUN16-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P33/RUN16-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:56:44-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 94d9cfbd-dea1-4614-b602-1883348ef0f3, 9f7c5149-c3d5-4c25-838a-63d5cc2cbee8, f7065c4f-9263-491d-b6f4-738e5c829759
- **Evidencias:**
  - RUN16-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.6/RUN16/P11/RUN16-P11-E1-captura.jpg`)
  - RUN16-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.6/RUN16/P11/RUN16-P11-E2-datos.json`)
  - RUN16-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.6/RUN16/P11/RUN16-P11-E3-captura.jpg`)
  - RUN16-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.6/RUN16/P11/RUN16-P11-E4-datos.json`)
  - RUN16-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P11/RUN16-P11-E5-red.json`)
  - RUN16-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P11/RUN16-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-28T14:56:47-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN16-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.6/RUN16/P12/RUN16-P12-E1-datos.json`)
  - RUN16-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.6/RUN16/P12/RUN16-P12-E2-datos.json`)
  - RUN16-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P12/RUN16-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:56:48-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** d0bdfe64-b03e-4414-8608-ddc367b5d3bb, fca8e7f9-cd19-4eb3-a8d4-baa9b241972d
- **Evidencias:**
  - RUN16-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.6/RUN16/P13/RUN16-P13-E1-datos.json`)
  - RUN16-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.6/RUN16/P13/RUN16-P13-E2-captura.jpg`)
  - RUN16-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P13/RUN16-P13-E3-red.json`)
  - RUN16-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P13/RUN16-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:56:49-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 3f4398b3-04b6-405b-96f1-9443cd9e61bd, 41c77b42-7254-49d9-b151-2414deeecb1b
- **Evidencias:**
  - RUN16-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.6/RUN16/P14/RUN16-P14-E1-datos.json`)
  - RUN16-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.6/RUN16/P14/RUN16-P14-E2-captura.jpg`)
  - RUN16-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P14/RUN16-P14-E3-red.json`)
  - RUN16-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P14/RUN16-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-28T14:56:51-03:00 · **Duración:** 9.6 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 14985bac-d45c-4996-9a6d-be40f70fa016, 1addde8e-b302-49e7-b109-999a716b34c9, 64e5d33d-47fa-42ea-bcea-9bdba71127cd, 85d0ec40-9441-4dcd-9d37-2c60f1860eaa
- **Evidencias:**
  - RUN16-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.6/RUN16/P15/RUN16-P15-E1-captura.jpg`)
  - RUN16-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.6/RUN16/P15/RUN16-P15-E2-captura.jpg`)
  - RUN16-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P15/RUN16-P15-E3-red.json`)
  - RUN16-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P15/RUN16-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:57:00-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run16.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run16.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 26818879-b047-4aaa-8cf5-503c96286082, 2f28b53c-1935-4023-9ead-e553f558fd73, 5bd20b15-a3b6-47c9-902b-ccea5f5d10a7
- **Evidencias:**
  - RUN16-P19-E1: Correo verificado (`evidencias/v2.6/RUN16/P19/RUN16-P19-E1-captura.jpg`)
  - RUN16-P19-E2: Usuario y cliente creados (`evidencias/v2.6/RUN16/P19/RUN16-P19-E2-datos.json`)
  - RUN16-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.6/RUN16/P19/RUN16-P19-E3-captura.jpg`)
  - RUN16-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P19/RUN16-P19-E4-red.json`)
  - RUN16-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P19/RUN16-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-28T14:57:02-03:00 · **Duración:** 2.7 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 2eb7851d-9f71-45a3-8c49-dae96f7587c6, 5935e36b-d153-4fae-b519-a04164e86a4e, c27fd5a2-c34c-4e3b-82be-43e30c6dc0ba
- **Evidencias:**
  - RUN16-P20-E1: RUT inválido rechazado (`evidencias/v2.6/RUN16/P20/RUN16-P20-E1-captura.jpg`)
  - RUN16-P20-E2: Código inválido rechazado (`evidencias/v2.6/RUN16/P20/RUN16-P20-E2-captura.jpg`)
  - RUN16-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.6/RUN16/P20/RUN16-P20-E3-captura.jpg`)
  - RUN16-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P20/RUN16-P20-E4-red.json`)
  - RUN16-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P20/RUN16-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:57:05-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 74ecd6f5-3c1e-4429-bcb9-7a491a610598, 75b1504e-eeec-430c-8412-7d019e3bd065, a9af8ac0-1eb7-4391-8a9a-2d7252176693, bb8ecc1f-94e4-415d-ae6c-ac417b4b5c40, c116aa46-d754-474b-b100-ef66de8d3556
- **Evidencias:**
  - RUN16-P21-E1: Datos guardados (`evidencias/v2.6/RUN16/P21/RUN16-P21-E1-captura.jpg`)
  - RUN16-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.6/RUN16/P21/RUN16-P21-E2-captura.jpg`)
  - RUN16-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.6/RUN16/P21/RUN16-P21-E3-datos.json`)
  - RUN16-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P21/RUN16-P21-E4-red.json`)
  - RUN16-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P21/RUN16-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-28T14:57:06-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 87317dea-8e87-44e6-b3c6-060f10fd58a6, a007eda6-bf47-4edf-a32e-351b4c91d6f2, f484a53c-2253-40a2-b3b4-5cb2aa8c8cf5
- **Evidencias:**
  - RUN16-P22-E1: Mi cuenta sin sesión (`evidencias/v2.6/RUN16/P22/RUN16-P22-E1-captura.jpg`)
  - RUN16-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.6/RUN16/P22/RUN16-P22-E2-captura.jpg`)
  - RUN16-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN16/P22/RUN16-P22-E3-red.json`)
  - RUN16-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN16/P22/RUN16-P22-E4-logs.txt`)
