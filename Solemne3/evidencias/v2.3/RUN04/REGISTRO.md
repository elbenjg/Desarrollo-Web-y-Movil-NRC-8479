# Registro de la ejecución RUN04

| Campo | Valor |
|---|---|
| Ejecución | RUN04 |
| Fecha y hora de inicio | 2026-11-26T23:38:49-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.3 con cambios sin registrar |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P19, P20, P21, P22 |
| Fecha y hora de término | 2026-11-26T23:39:42-03:00 |

Resultado: 20 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:38:49-03:00 · **Duración:** 2.1 s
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
- **Identificadores de correlación del frontend:** 337f5301-bc19-4ebb-a45d-0506aafc5e2d, 4965346d-2b7c-4e6e-a565-e3fa670e5427, d1b57aaa-1d81-4b35-b585-874093de2e97, e0cae9ac-7dcd-4376-8766-69da3290906d
- **Evidencias:**
  - RUN04-P01-E1: Destino del admin después de iniciar sesión (`evidencias/v2.3/RUN04/P01/RUN04-P01-E1-captura.jpg`)
  - RUN04-P01-E2: Destino de ana después de iniciar sesión (`evidencias/v2.3/RUN04/P01/RUN04-P01-E2-captura.jpg`)
  - RUN04-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P01/RUN04-P01-E3-red.json`)
  - RUN04-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P01/RUN04-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:38:51-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 0d2f3bf2-4ff5-4340-985a-4cb968130b5c
- **Evidencias:**
  - RUN04-P02-E1: Mensaje de credenciales incorrectas (`evidencias/v2.3/RUN04/P02/RUN04-P02-E1-captura.jpg`)
  - RUN04-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P02/RUN04-P02-E2-red.json`)
  - RUN04-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P02/RUN04-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:38:52-03:00 · **Duración:** 2.7 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 18671774-3733-477e-9ce9-a9dc4f4c9953, 7a626154-8623-4a27-b39e-953659032824, 7c75e9b4-c9e0-4bb7-94a5-632ea0e8196e, 94109fe3-ac30-4a66-a886-8274025a5323, a5c83849-ef4c-4d03-bd91-f2bd501a13e9, f37aede5-1d2c-4b4b-8786-ef9e47e452c3
- **Evidencias:**
  - RUN04-P03-E1: Inventario antes del cambio (`evidencias/v2.3/RUN04/P03/RUN04-P03-E1-captura.jpg`)
  - RUN04-P03-E2: Inventario después de recargar (`evidencias/v2.3/RUN04/P03/RUN04-P03-E2-captura.jpg`)
  - RUN04-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/v2.3/RUN04/P03/RUN04-P03-E3-datos.json`)
  - RUN04-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P03/RUN04-P03-E4-red.json`)
  - RUN04-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P03/RUN04-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:38:55-03:00 · **Duración:** 2.9 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 48d4cabe-7ac6-4367-93ef-333fc85d5903, 723011fb-8252-4849-920c-6c65c70c12ea, 7f1bf563-2621-423b-8aa6-5cf4e96ca1b8, 8f140546-3a80-483c-a3b9-81929a26f5ec, 93507877-02a4-4d75-9448-6662bf752e53, b36dfdb4-58b1-4d1b-bbac-832ff64aa2b9, f1b1dbf0-54f0-4f22-8836-2d22d969773b
- **Evidencias:**
  - RUN04-P04-E1: Producto agregado (`evidencias/v2.3/RUN04/P04/RUN04-P04-E1-captura.jpg`)
  - RUN04-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/v2.3/RUN04/P04/RUN04-P04-E2-datos.json`)
  - RUN04-P04-E3: Producto eliminado (`evidencias/v2.3/RUN04/P04/RUN04-P04-E3-captura.jpg`)
  - RUN04-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/v2.3/RUN04/P04/RUN04-P04-E4-datos.json`)
  - RUN04-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P04/RUN04-P04-E5-red.json`)
  - RUN04-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P04/RUN04-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:38:57-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 21806a25-f83f-42a9-9702-b978a6a2b25c, 6f0e1a2e-a1b1-41a9-a487-cf73680d68a1
- **Evidencias:**
  - RUN04-P05-E1: Inventario visto por el dueño (`evidencias/v2.3/RUN04/P05/RUN04-P05-E1-captura.jpg`)
  - RUN04-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P05/RUN04-P05-E2-red.json`)
  - RUN04-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P05/RUN04-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:38:59-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** ee5e3ce8-26df-4435-93de-f562a024070c
- **Evidencias:**
  - RUN04-P06-E1: Aviso de stock inválido (`evidencias/v2.3/RUN04/P06/RUN04-P06-E1-captura.jpg`)
  - RUN04-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P06/RUN04-P06-E2-red.json`)
  - RUN04-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P06/RUN04-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:39:00-03:00 · **Duración:** 10.4 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 0be33797-9b7d-44a0-9f44-5256b876525f, 1a522c0e-31a0-440b-b914-ac4b025d3551, 7516ab9d-c7e4-4b15-9e3f-9fb362105dfd
- **Evidencias:**
  - RUN04-P07-E1: Inventario con el servicio detenido (`evidencias/v2.3/RUN04/P07/RUN04-P07-E1-captura.jpg`)
  - RUN04-P07-E2: Inventario recuperado (`evidencias/v2.3/RUN04/P07/RUN04-P07-E2-captura.jpg`)
  - RUN04-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P07/RUN04-P07-E3-red.json`)
  - RUN04-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P07/RUN04-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:39:11-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 3c761fd2-135e-474b-b679-0281751ba14d, 8e7eebf3-d4ed-42ae-9d8a-3fd3960435a3
- **Evidencias:**
  - RUN04-P08-E1: Productos de S01 (available=true) (`evidencias/v2.3/RUN04/P08/RUN04-P08-E1-datos.json`)
  - RUN04-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.3/RUN04/P08/RUN04-P08-E2-captura.jpg`)
  - RUN04-P08-E3: Carta sin el producto 6 (`evidencias/v2.3/RUN04/P08/RUN04-P08-E3-captura.jpg`)
  - RUN04-P08-E4: Producto 6 en MongoDB (`evidencias/v2.3/RUN04/P08/RUN04-P08-E4-datos.json`)
  - RUN04-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P08/RUN04-P08-E5-red.json`)
  - RUN04-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P08/RUN04-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:39:13-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 32f770c3-27e3-4912-8385-87bea80ac50a, 649e7353-c122-47a9-a7d9-93c43c01475b, 81b1e2e5-2f86-49b3-85ca-f39ba6937e40, d542e7a5-e99c-4ea5-aa59-83642c9fa6a4
- **Evidencias:**
  - RUN04-P09-E1: Carrito con dos productos y datos de envío (`evidencias/v2.3/RUN04/P09/RUN04-P09-E1-captura.jpg`)
  - RUN04-P09-E2: Página de pago con el pedido creado (`evidencias/v2.3/RUN04/P09/RUN04-P09-E2-captura.jpg`)
  - RUN04-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/v2.3/RUN04/P09/RUN04-P09-E3-datos.json`)
  - RUN04-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/v2.3/RUN04/P09/RUN04-P09-E4-datos.json`)
  - RUN04-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P09/RUN04-P09-E5-red.json`)
  - RUN04-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P09/RUN04-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:39:15-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** b4b49070-3e7e-435d-81d2-77a108c53797, bef54cd1-0d4e-4dc7-8fb4-1886cd2534fc
- **Evidencias:**
  - RUN04-P10-E1: Rechazo por falta de stock (`evidencias/v2.3/RUN04/P10/RUN04-P10-E1-captura.jpg`)
  - RUN04-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/v2.3/RUN04/P10/RUN04-P10-E2-datos.json`)
  - RUN04-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P10/RUN04-P10-E3-red.json`)
  - RUN04-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P10/RUN04-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:39:16-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** d98ab238-e30b-4745-b742-164a25000dbb
- **Evidencias:**
  - RUN04-P33-E1: Carrito guardado en el navegador (`evidencias/v2.3/RUN04/P33/RUN04-P33-E1-datos.json`)
  - RUN04-P33-E2: Cantidad limitada a 50 (`evidencias/v2.3/RUN04/P33/RUN04-P33-E2-captura.jpg`)
  - RUN04-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P33/RUN04-P33-E3-red.json`)
  - RUN04-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P33/RUN04-P33-E4-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:39:17-03:00 · **Duración:** 3.3 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** 3f6bfb90-8c69-4891-8446-2573f10fed66, 4268bc3c-1ca7-4f64-adff-96421e06810a, 859d49df-76a0-4623-a2ed-2df729889e43
- **Evidencias:**
  - RUN04-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/v2.3/RUN04/P11/RUN04-P11-E1-captura.jpg`)
  - RUN04-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/v2.3/RUN04/P11/RUN04-P11-E2-datos.json`)
  - RUN04-P11-E3: Pago aprobado en la pantalla (`evidencias/v2.3/RUN04/P11/RUN04-P11-E3-captura.jpg`)
  - RUN04-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/v2.3/RUN04/P11/RUN04-P11-E4-datos.json`)
  - RUN04-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P11/RUN04-P11-E5-red.json`)
  - RUN04-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P11/RUN04-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:39:21-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - RUN04-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/v2.3/RUN04/P12/RUN04-P12-E1-datos.json`)
  - RUN04-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/v2.3/RUN04/P12/RUN04-P12-E2-datos.json`)
  - RUN04-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P12/RUN04-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:39:21-03:00 · **Duración:** 1.3 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 595f73af-7862-465d-96bc-e9696003f81d, df99c12a-30fb-4e87-873a-af234bc0b719
- **Evidencias:**
  - RUN04-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/v2.3/RUN04/P13/RUN04-P13-E1-datos.json`)
  - RUN04-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/v2.3/RUN04/P13/RUN04-P13-E2-captura.jpg`)
  - RUN04-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P13/RUN04-P13-E3-red.json`)
  - RUN04-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P13/RUN04-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:39:23-03:00 · **Duración:** 1.9 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 0aedb0ed-b0f5-41ee-a30c-c38ac08acf0e, 4104276a-3986-4c45-b6aa-3862baa6c2a6
- **Evidencias:**
  - RUN04-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/v2.3/RUN04/P14/RUN04-P14-E1-datos.json`)
  - RUN04-P14-E2: Intento de ver un pedido ajeno (`evidencias/v2.3/RUN04/P14/RUN04-P14-E2-captura.jpg`)
  - RUN04-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P14/RUN04-P14-E3-red.json`)
  - RUN04-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P14/RUN04-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:39:25-03:00 · **Duración:** 10.1 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 1d3bfb36-55c5-4247-b66a-f4c369f2f3db, 3a28d083-a182-42a5-819d-d55ce29b3df1, e0927762-d08a-4fdc-9c36-644862ab57b5, f98d16d5-35e7-4430-8942-bbffee260c73
- **Evidencias:**
  - RUN04-P15-E1: Detalle incompleto con inventory detenido (`evidencias/v2.3/RUN04/P15/RUN04-P15-E1-captura.jpg`)
  - RUN04-P15-E2: Detalle completo tras la recuperación (`evidencias/v2.3/RUN04/P15/RUN04-P15-E2-captura.jpg`)
  - RUN04-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P15/RUN04-P15-E3-red.json`)
  - RUN04-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P15/RUN04-P15-E4-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:39:35-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.run04.movil@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.run04.movil@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 87da676e-d273-487f-826e-db4fb3edb0c4, 9628e5c2-1e50-4d82-8029-d9237d1337ca, ceb03dd8-3508-4cbc-b6fb-f603efa4f487
- **Evidencias:**
  - RUN04-P19-E1: Correo verificado (`evidencias/v2.3/RUN04/P19/RUN04-P19-E1-captura.jpg`)
  - RUN04-P19-E2: Usuario y cliente creados (`evidencias/v2.3/RUN04/P19/RUN04-P19-E2-datos.json`)
  - RUN04-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/v2.3/RUN04/P19/RUN04-P19-E3-captura.jpg`)
  - RUN04-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P19/RUN04-P19-E4-red.json`)
  - RUN04-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P19/RUN04-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:39:36-03:00 · **Duración:** 2.5 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 0b4eda0e-540a-4818-99c0-629210e0b2b3, 7290b004-d070-415d-a0d3-02ecd90ae0b9, ab1f8c68-45ce-4e89-9dbb-5ef4c0aafd7a
- **Evidencias:**
  - RUN04-P20-E1: RUT inválido rechazado (`evidencias/v2.3/RUN04/P20/RUN04-P20-E1-captura.jpg`)
  - RUN04-P20-E2: Código inválido rechazado (`evidencias/v2.3/RUN04/P20/RUN04-P20-E2-captura.jpg`)
  - RUN04-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/v2.3/RUN04/P20/RUN04-P20-E3-captura.jpg`)
  - RUN04-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P20/RUN04-P20-E4-red.json`)
  - RUN04-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P20/RUN04-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:39:39-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 28074b0b-5e2c-4cbc-b7b2-9eb6acce6546, 46bcc369-4f86-437c-a398-cb65a8db3c4d, 4b8a12a6-eb21-40a4-aa34-53a7c8874757, b0ec7e06-675d-4aa6-b844-97f269cde78b, b5cc0296-94ee-4780-b30c-32767fac58e2
- **Evidencias:**
  - RUN04-P21-E1: Datos guardados (`evidencias/v2.3/RUN04/P21/RUN04-P21-E1-captura.jpg`)
  - RUN04-P21-E2: Mi cuenta en una nueva sesión (`evidencias/v2.3/RUN04/P21/RUN04-P21-E2-captura.jpg`)
  - RUN04-P21-E3: Cliente ana en fn_clients.clients (`evidencias/v2.3/RUN04/P21/RUN04-P21-E3-datos.json`)
  - RUN04-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P21/RUN04-P21-E4-red.json`)
  - RUN04-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P21/RUN04-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:39:41-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** b4cb182f-3ad6-45cb-9e8d-96faaa3abf70, b5ec4930-ca85-410d-a11a-ff66878eb22a, f7529b0a-fad7-4ee1-a97d-c2fb525f06bc
- **Evidencias:**
  - RUN04-P22-E1: Mi cuenta sin sesión (`evidencias/v2.3/RUN04/P22/RUN04-P22-E1-captura.jpg`)
  - RUN04-P22-E2: Vuelta al login con la sesión revocada (`evidencias/v2.3/RUN04/P22/RUN04-P22-E2-captura.jpg`)
  - RUN04-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.3/RUN04/P22/RUN04-P22-E3-red.json`)
  - RUN04-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.3/RUN04/P22/RUN04-P22-E4-logs.txt`)
