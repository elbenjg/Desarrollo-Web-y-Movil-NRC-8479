# Registro de la ejecución ENSAYO1

| Campo | Valor |
|---|---|
| Ejecución | ENSAYO1 |
| Fecha y hora de inicio | 2026-11-26T23:27:20-03:00 |
| Ejecutor | Ensayo de depuración (no formal) |
| Versión | v1.3 con cambios sin registrar |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P32 |
| Fecha y hora de término | 2026-11-26T23:28:54-03:00 |

Resultado: 30 aprobadas, 1 fallida, 0 bloqueadas, 0 no ejecutadas.

## P01 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:27:20-03:00 · **Duración:** 2.1 s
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
- **Identificadores de correlación del frontend:** 2f4e676f-6dc1-4501-b646-c2b3bd1cd658, 74960b2e-77df-4f3b-a77d-9f780c5a4626, ce7fc509-48f6-4cd0-bdd5-ba05773ad55f, f43d0dd5-2b6d-4186-86b8-8f52fa586499
- **Evidencias:**
  - ENSAYO1-P01-E1: Destino del admin después de iniciar sesión (`evidencias/ensayos/ENSAYO1/P01/ENSAYO1-P01-E1-captura.jpg`)
  - ENSAYO1-P01-E2: Destino de ana después de iniciar sesión (`evidencias/ensayos/ENSAYO1/P01/ENSAYO1-P01-E2-captura.jpg`)
  - ENSAYO1-P01-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P01/ENSAYO1-P01-E3-red.json`)
  - ENSAYO1-P01-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P01/ENSAYO1-P01-E4-logs.txt`)

## P02 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:27:22-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La interfaz muestra "Correo o contraseña incorrectos." S07 responde 401. No queda sesión en el navegador.
- **Resultado observado:**
  - La pantalla muestra "Correo o contraseña incorrectos." en #error-login-general.
  - No queda sesión guardada en el navegador.
  - S07 respondió 401.
- **Identificadores de correlación del frontend:** 5d636d0e-8c2e-4346-9490-2f7d145aebce
- **Evidencias:**
  - ENSAYO1-P02-E1: Mensaje de credenciales incorrectas (`evidencias/ensayos/ENSAYO1/P02/ENSAYO1-P02-E1-captura.jpg`)
  - ENSAYO1-P02-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P02/ENSAYO1-P02-E2-red.json`)
  - ENSAYO1-P02-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P02/ENSAYO1-P02-E3-logs.txt`)

## P03 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:27:23-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Aviso "Se actualizó …". S05 responde 200. Tras recargar, la fila muestra 37 y no disponible. fn_inventory.products tiene stock 37 y disponible=false para el producto 2.
- **Resultado observado:**
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Tras recargar, el producto 2 muestra stock 37 y no disponible.
  - MongoDB: stock 37, disponible False.
  - S05 respondió 200.
  - La pantalla muestra "Se actualizó" en #aviso-inventario.
  - Restauración: el producto 2 vuelve a stock 50 y disponible.
- **Identificadores de correlación del frontend:** 1525e2bb-968c-48b4-a61d-34ac4c5ede20, 194ba3a1-fe82-41e1-870c-c3eb4a56cc95, 6e774da6-328b-40ea-95ff-7d198634b138, 925d1bb3-958d-44b1-80f8-9f0e8c45b293, bdf5d44a-1315-467a-ac21-5a5fb598d632, fbd26d44-8cf6-4e45-8202-53978c4c2355
- **Evidencias:**
  - ENSAYO1-P03-E1: Inventario antes del cambio (`evidencias/ensayos/ENSAYO1/P03/ENSAYO1-P03-E1-captura.jpg`)
  - ENSAYO1-P03-E2: Inventario después de recargar (`evidencias/ensayos/ENSAYO1/P03/ENSAYO1-P03-E2-captura.jpg`)
  - ENSAYO1-P03-E3: Producto 2 en fn_inventory.products después del cambio (`evidencias/ensayos/ENSAYO1/P03/ENSAYO1-P03-E3-datos.json`)
  - ENSAYO1-P03-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P03/ENSAYO1-P03-E4-red.json`)
  - ENSAYO1-P03-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P03/ENSAYO1-P03-E5-logs.txt`)

## P04 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:27:25-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** Avisos de agregado, guardado y eliminado. S03 201, S04 200, S06 204. En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.
- **Resultado observado:**
  - La pantalla muestra "Se agregó Cono Menta" en #aviso-inventario.
  - La pantalla muestra "Se guardaron los cambios de Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 tiene precio 4100.
  - La pantalla muestra "Se eliminó Cono Menta" en #aviso-inventario.
  - MongoDB: el producto 8 ya no existe.
  - Respuestas de S03, S04 y S06: [('POST', 201), ('PUT', 200), ('DELETE', 204)].
- **Identificadores de correlación del frontend:** 31621b99-81d3-4247-b6d1-aaea32e0f424, 6e442560-8726-4507-a053-5d0f8a0ed9e3, 764fd226-43cb-424d-a11f-3eecc2c683cc, 8af7732a-4b8a-4d8b-b4d6-0d47a7ffd205, 8eacdef0-d73d-4125-9d97-f0c361dbf92b, f622612d-13e3-4b54-962b-3d6eed2900f6, ffd732ff-3b45-4871-81f5-0d8600745894
- **Evidencias:**
  - ENSAYO1-P04-E1: Producto agregado (`evidencias/ensayos/ENSAYO1/P04/ENSAYO1-P04-E1-captura.jpg`)
  - ENSAYO1-P04-E2: Producto 8 en MongoDB después de editarlo (`evidencias/ensayos/ENSAYO1/P04/ENSAYO1-P04-E2-datos.json`)
  - ENSAYO1-P04-E3: Producto eliminado (`evidencias/ensayos/ENSAYO1/P04/ENSAYO1-P04-E3-captura.jpg`)
  - ENSAYO1-P04-E4: Búsqueda del producto 8 en MongoDB después de eliminarlo (`evidencias/ensayos/ENSAYO1/P04/ENSAYO1-P04-E4-datos.json`)
  - ENSAYO1-P04-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P04/ENSAYO1-P04-E5-red.json`)
  - ENSAYO1-P04-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P04/ENSAYO1-P04-E6-logs.txt`)

## P05 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:27:26-03:00 · **Duración:** 1.1 s
- **Resultado esperado:** La pantalla no muestra el formulario de productos. S03 responde 403 "Rol sin permiso para esta operación". No se crea ningún producto en MongoDB.
- **Resultado observado:**
  - La pantalla del dueño no muestra el formulario de productos.
  - S03 forzado desde la consola respondió 403.
  - MongoDB sigue con 7 productos.
- **Identificadores de correlación del frontend:** 144a8c90-72f7-4f88-af1c-7589264b1832, be4e7296-0cfe-43a3-9914-1893fa9590ce
- **Evidencias:**
  - ENSAYO1-P05-E1: Inventario visto por el dueño (`evidencias/ensayos/ENSAYO1/P05/ENSAYO1-P05-E1-captura.jpg`)
  - ENSAYO1-P05-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P05/ENSAYO1-P05-E2-red.json`)
  - ENSAYO1-P05-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P05/ENSAYO1-P05-E3-logs.txt`)

## P06 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:27:27-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** Aviso "El stock de … debe ser un número entero entre 0 y 100.000." No se envía ninguna solicitud S05. El stock del producto 3 no cambia en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "debe ser un número entero entre 0 y 100.000" en #aviso-inventario.
  - No se envió ninguna solicitud S05.
  - MongoDB: el stock del producto 3 sigue en 50.
- **Identificadores de correlación del frontend:** e1183cc3-54c7-42b2-905f-e722fe2247da
- **Evidencias:**
  - ENSAYO1-P06-E1: Aviso de stock inválido (`evidencias/ensayos/ENSAYO1/P06/ENSAYO1-P06-E1-captura.jpg`)
  - ENSAYO1-P06-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P06/ENSAYO1-P06-E2-red.json`)
  - ENSAYO1-P06-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P06/ENSAYO1-P06-E3-logs.txt`)

## P07 (CA02): Aprobada

- **Inicio:** 2026-11-26T23:27:29-03:00 · **Duración:** 10.1 s
- **Resultado esperado:** Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud. El gateway responde 502. Al volver el servicio, la tabla muestra los productos.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "No se pudo cargar el inventario: Error al comunicarse con el servicio" en #estado-inventario.
  - El mensaje incluye la referencia de la solicitud.
  - El gateway respondió 502.
  - Se volvió a iniciar inventory.
  - Al volver el servicio, la tabla muestra los productos.
- **Identificadores de correlación del frontend:** 765b568c-de5f-45b1-9c15-b87fea940c24, bc328959-a5cd-4ee4-aeaf-e6dc1bbcc8c4, fb5ee10e-df3a-4776-b922-5b58f7088eff
- **Evidencias:**
  - ENSAYO1-P07-E1: Inventario con el servicio detenido (`evidencias/ensayos/ENSAYO1/P07/ENSAYO1-P07-E1-captura.jpg`)
  - ENSAYO1-P07-E2: Inventario recuperado (`evidencias/ensayos/ENSAYO1/P07/ENSAYO1-P07-E2-captura.jpg`)
  - ENSAYO1-P07-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P07/ENSAYO1-P07-E3-red.json`)
  - ENSAYO1-P07-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P07/ENSAYO1-P07-E4-logs.txt`)

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-26T23:27:39-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 488bcd10-c4f8-4155-bb60-c08feb73e06b, 84a929e0-c328-4f41-90e1-610bb1bc8242
- **Evidencias:**
  - ENSAYO1-P08-E1: Productos de S01 (available=true) (`evidencias/ensayos/ENSAYO1/P08/ENSAYO1-P08-E1-datos.json`)
  - ENSAYO1-P08-E2: Carta con todos los productos disponibles (`evidencias/ensayos/ENSAYO1/P08/ENSAYO1-P08-E2-captura.jpg`)
  - ENSAYO1-P08-E3: Carta sin el producto 6 (`evidencias/ensayos/ENSAYO1/P08/ENSAYO1-P08-E3-captura.jpg`)
  - ENSAYO1-P08-E4: Producto 6 en MongoDB (`evidencias/ensayos/ENSAYO1/P08/ENSAYO1-P08-E4-datos.json`)
  - ENSAYO1-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P08/ENSAYO1-P08-E5-red.json`)
  - ENSAYO1-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P08/ENSAYO1-P08-E6-logs.txt`)

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:27:41-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 10eacd34-bfea-420f-9eed-148868c8588a, 1c60e6cb-ff92-4d2f-b883-cb31be61465c, 362ccf6a-6c81-4fb9-84c7-b8631d1286f5, 8eb97d80-4767-4264-a442-198bb6fcfba0
- **Evidencias:**
  - ENSAYO1-P09-E1: Carrito con dos productos y datos de envío (`evidencias/ensayos/ENSAYO1/P09/ENSAYO1-P09-E1-captura.jpg`)
  - ENSAYO1-P09-E2: Página de pago con el pedido creado (`evidencias/ensayos/ENSAYO1/P09/ENSAYO1-P09-E2-captura.jpg`)
  - ENSAYO1-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/ensayos/ENSAYO1/P09/ENSAYO1-P09-E3-datos.json`)
  - ENSAYO1-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/ensayos/ENSAYO1/P09/ENSAYO1-P09-E4-datos.json`)
  - ENSAYO1-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P09/ENSAYO1-P09-E5-red.json`)
  - ENSAYO1-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P09/ENSAYO1-P09-E6-logs.txt`)

## P10 (CA04): Fallida

- **Inicio:** 2026-11-26T23:27:42-03:00 · **Duración:** 15.9 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 50.
- **Resultado observado:**
- **Motivo del estado:** Se esperaba "sin stock o no disponible" en #aviso-carrito; se vio: "No se pudo crear el pedido: Revisa los datos: cantidad (Input should be less than or equal to 50) (ref. 6483d91b-a478-46ed-ac09-eac8003a44e2)"
- **Identificadores de correlación del frontend:** 6483d91b-a478-46ed-ac09-eac8003a44e2, f95dce99-b567-4d65-9ae0-366482936b7f
- **Evidencias:**
  - ENSAYO1-P10-E1: Estado de la pantalla al terminar la prueba (`evidencias/ensayos/ENSAYO1/P10/ENSAYO1-P10-E1-captura.jpg`)
  - ENSAYO1-P10-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P10/ENSAYO1-P10-E2-red.json`)
  - ENSAYO1-P10-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P10/ENSAYO1-P10-E3-logs.txt`)

## P11 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:27:58-03:00 · **Duración:** 3.2 s
- **Resultado esperado:** S26 201 con estado PENDIENTE y referencia SBX-… La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado." En MongoDB el pago queda APROBADO y el pedido PAGADO.
- **Resultado observado:**
  - La pantalla muestra "Esperando la confirmación del proveedor" en #estado-pago.
  - S28 procesó el aviso APROBADO.
  - La pantalla muestra "Pago aprobado. Tu pedido PED-000001 quedó pagado." en #estado-pago.
  - MongoDB: pago APROBADO, pedido PAGADO.
  - S26 respondió 201.
- **Identificadores de correlación del frontend:** a9b7022a-aa74-40cd-9e0e-65616c8ee5d9, e8947eeb-dfe9-42ff-9d2b-3789b8954881, ec4bc9c9-fe1a-474b-b933-0319eb516a33
- **Evidencias:**
  - ENSAYO1-P11-E1: Pago iniciado, esperando al proveedor (`evidencias/ensayos/ENSAYO1/P11/ENSAYO1-P11-E1-captura.jpg`)
  - ENSAYO1-P11-E2: Aviso firmado del proveedor de prueba y su respuesta (`evidencias/ensayos/ENSAYO1/P11/ENSAYO1-P11-E2-datos.json`)
  - ENSAYO1-P11-E3: Pago aprobado en la pantalla (`evidencias/ensayos/ENSAYO1/P11/ENSAYO1-P11-E3-captura.jpg`)
  - ENSAYO1-P11-E4: Pago y pedido en MongoDB después del aviso (`evidencias/ensayos/ENSAYO1/P11/ENSAYO1-P11-E4-datos.json`)
  - ENSAYO1-P11-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P11/ENSAYO1-P11-E5-red.json`)
  - ENSAYO1-P11-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P11/ENSAYO1-P11-E6-logs.txt`)

## P12 (CA05): Aprobada

- **Inicio:** 2026-11-26T23:28:02-03:00 · **Duración:** 0.7 s
- **Resultado esperado:** S28 responde {"procesado": false, "duplicado": true}. En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.
- **Resultado observado:**
  - S28 respondió {'procesado': False, 'duplicado': True}.
  - Hay 1 pago y 1 paso a PAGADO.
- **Identificadores de correlación del frontend:** —
- **Evidencias:**
  - ENSAYO1-P12-E1: Reenvío del mismo aviso y su respuesta (`evidencias/ensayos/ENSAYO1/P12/ENSAYO1-P12-E1-datos.json`)
  - ENSAYO1-P12-E2: Pagos e historial del pedido después del reenvío (`evidencias/ensayos/ENSAYO1/P12/ENSAYO1-P12-E2-datos.json`)
  - ENSAYO1-P12-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P12/ENSAYO1-P12-E3-logs.txt`)

## P13 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:28:02-03:00 · **Duración:** 1.2 s
- **Resultado esperado:** La lista muestra el pedido con su estado y total. El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío. Los valores coinciden con S20 y con MongoDB.
- **Resultado observado:**
  - El detalle muestra el estado PAGADO y el total $12.200.
  - El detalle muestra el pago Webpay APROBADO (payments).
  - El detalle muestra la categoría de cada producto (inventory).
  - El detalle no tiene avisos de información incompleta.
  - Las consultas GraphQL respondieron 200.
- **Identificadores de correlación del frontend:** 040cdb8a-db44-4c55-ab49-6a26851bb20d, 2e0760fc-4a53-4799-bdee-a25019ee7727
- **Evidencias:**
  - ENSAYO1-P13-E1: S20 del pedido PED-000001 (lectura autorizada posterior) (`evidencias/ensayos/ENSAYO1/P13/ENSAYO1-P13-E1-datos.json`)
  - ENSAYO1-P13-E2: Detalle del pedido en Mis pedidos (`evidencias/ensayos/ENSAYO1/P13/ENSAYO1-P13-E2-captura.jpg`)
  - ENSAYO1-P13-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P13/ENSAYO1-P13-E3-red.json`)
  - ENSAYO1-P13-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P13/ENSAYO1-P13-E4-logs.txt`)

## P14 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:28:04-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** La lista de pedro no incluye el pedido de ana. El detalle muestra un error y no muestra ítems, pagos ni envío. S20 directo responde 404.
- **Resultado observado:**
  - La lista de pedro no incluye el pedido de ana.
  - La pantalla muestra "No se pudo cargar el pedido" en #cuerpo-detalle .alert-danger.
  - El detalle no revela pagos ni envío del pedido ajeno.
  - S20 directo respondió 404.
- **Identificadores de correlación del frontend:** 4a688860-d579-48de-beec-fd0df2462021, 87a5a636-b540-46c6-9f27-016f54951509
- **Evidencias:**
  - ENSAYO1-P14-E1: S20 del pedido de ana pedido por pedro (`evidencias/ensayos/ENSAYO1/P14/ENSAYO1-P14-E1-datos.json`)
  - ENSAYO1-P14-E2: Intento de ver un pedido ajeno (`evidencias/ensayos/ENSAYO1/P14/ENSAYO1-P14-E2-captura.jpg`)
  - ENSAYO1-P14-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P14/ENSAYO1-P14-E3-red.json`)
  - ENSAYO1-P14-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P14/ENSAYO1-P14-E4-logs.txt`)

## P15 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:28:05-03:00 · **Duración:** 9.7 s
- **Resultado esperado:** Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen. La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE. Al volver el servicio, el detalle sale completo y sin aviso.
- **Resultado observado:**
  - Se detuvo el contenedor inventory.
  - La pantalla muestra "Parte de la información no está disponible" en #aviso-detalle-incompleto.
  - Los productos aparecen como No disponible; el pago sí aparece.
  - La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.
  - Se volvió a iniciar inventory.
  - Con inventory de vuelta, el detalle sale completo y sin aviso.
- **Identificadores de correlación del frontend:** 118ca982-bfb6-44b1-b9e2-57aadb8ba9dd, 387433a2-3eac-4534-b4b8-addbd9e26501, 6e4e3ccc-9960-40ca-966a-12f8fcdbf90e, d803bfbd-8bba-4b5d-bf70-922f2a8a374d
- **Evidencias:**
  - ENSAYO1-P15-E1: Detalle incompleto con inventory detenido (`evidencias/ensayos/ENSAYO1/P15/ENSAYO1-P15-E1-captura.jpg`)
  - ENSAYO1-P15-E2: Detalle completo tras la recuperación (`evidencias/ensayos/ENSAYO1/P15/ENSAYO1-P15-E2-captura.jpg`)
  - ENSAYO1-P15-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P15/ENSAYO1-P15-E3-red.json`)
  - ENSAYO1-P15-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P15/ENSAYO1-P15-E4-logs.txt`)

## P16 (CA06): Aprobada

- **Inicio:** 2026-11-26T23:28:15-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** La respuesta trae el error "Consulta demasiado profunda (máximo 5)" y no trae datos.
- **Resultado observado:**
  - GraphQL rechazó la consulta (HTTP 400): ['Consulta demasiado profunda (máximo 5)'].
- **Identificadores de correlación del frontend:** 3ed10863-6d66-45a7-a888-2260d6733bf9, f1cf3cc0-6843-4869-8b07-36a8fc20e1fd
- **Evidencias:**
  - ENSAYO1-P16-E1: Respuesta de la consulta demasiado profunda (`evidencias/ensayos/ENSAYO1/P16/ENSAYO1-P16-E1-datos.json`)
  - ENSAYO1-P16-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P16/ENSAYO1-P16-E2-red.json`)
  - ENSAYO1-P16-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P16/ENSAYO1-P16-E3-logs.txt`)

## P17 (CA07): Aprobada

- **Inicio:** 2026-11-26T23:28:16-03:00 · **Duración:** 1.5 s
- **Resultado esperado:** Aviso "El pedido … quedó anulado." S21 200. En MongoDB el pedido queda ANULADO con el motivo y el stock del producto 4 vuelve al valor anterior.
- **Resultado observado:**
  - Preparación: ana tiene el pedido PED-000002 PENDIENTE_PAGO (stock del producto 4 bajó a 48).
  - La pantalla muestra "El pedido PED-000002 quedó anulado." en #aviso-accion-pedido.
  - MongoDB: el pedido quedó ANULADO con su motivo.
  - El stock del producto 4 volvió a 50.
- **Identificadores de correlación del frontend:** 033b6958-79f3-42a8-82f8-326ff636d349, 148d07d3-ef04-4590-ba2c-e7f1e5fc8d58, 24c32263-4ef3-4259-845f-eaa30d3590ba, b90712ea-0134-435a-9098-23e4ccc68d20, c7de865f-a8ba-45a3-9c51-028379553870
- **Evidencias:**
  - ENSAYO1-P17-E1: Pedido anulado (`evidencias/ensayos/ENSAYO1/P17/ENSAYO1-P17-E1-captura.jpg`)
  - ENSAYO1-P17-E2: Pedido y stock después de anular (`evidencias/ensayos/ENSAYO1/P17/ENSAYO1-P17-E2-datos.json`)
  - ENSAYO1-P17-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P17/ENSAYO1-P17-E3-red.json`)
  - ENSAYO1-P17-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P17/ENSAYO1-P17-E4-logs.txt`)

## P18 (CA07): Aprobada

- **Inicio:** 2026-11-26T23:28:18-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Aviso "Escribe un motivo de al menos 5 caracteres." No se envía S21 y el pedido sigue PENDIENTE_PAGO.
- **Resultado observado:**
  - La pantalla muestra "Escribe un motivo de al menos 5 caracteres." en #aviso-accion-pedido.
  - No se envió S21.
  - El pedido sigue PENDIENTE_PAGO.
- **Identificadores de correlación del frontend:** 72142a32-821f-4183-82d8-c15d23f89627, 889c6cbc-f297-4d9a-bc21-345279424060
- **Evidencias:**
  - ENSAYO1-P18-E1: Rechazo del motivo corto (`evidencias/ensayos/ENSAYO1/P18/ENSAYO1-P18-E1-captura.jpg`)
  - ENSAYO1-P18-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P18/ENSAYO1-P18-E2-red.json`)
  - ENSAYO1-P18-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P18/ENSAYO1-P18-E3-logs.txt`)

## P19 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:28:19-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** S09 201 y paso a verificar_correo.html. S10 200 con aviso de correo verificado. S07 200 y sesión de cliente.
- **Resultado observado:**
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "camila.ensayo1.escritorio@correo.cl" en #aviso-verificacion.
  - Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).
  - La pantalla muestra "Tu correo quedó verificado." en #aviso-verificacion.
  - La página llega a /index.html.
  - La pantalla muestra "camila.ensayo1.escritorio@correo.cl" en #top-auth-links.
  - MongoDB: la cuenta quedó verificada en auth y clients.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 200), ('/auth/login', 200)].
- **Identificadores de correlación del frontend:** 0f76e384-5abe-4133-a0de-4eb0e1893730, 9b2cd659-9d36-413f-bb80-99e10aa68c34, 9bf5a776-557a-4738-ba9e-10adbf13cbf6
- **Evidencias:**
  - ENSAYO1-P19-E1: Correo verificado (`evidencias/ensayos/ENSAYO1/P19/ENSAYO1-P19-E1-captura.jpg`)
  - ENSAYO1-P19-E2: Usuario y cliente creados (`evidencias/ensayos/ENSAYO1/P19/ENSAYO1-P19-E2-datos.json`)
  - ENSAYO1-P19-E3: Sesión iniciada con la cuenta nueva (`evidencias/ensayos/ENSAYO1/P19/ENSAYO1-P19-E3-captura.jpg`)
  - ENSAYO1-P19-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P19/ENSAYO1-P19-E4-red.json`)
  - ENSAYO1-P19-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P19/ENSAYO1-P19-E5-logs.txt`)

## P20 (CA08): Aprobada

- **Inicio:** 2026-11-26T23:28:21-03:00 · **Duración:** 2.0 s
- **Resultado esperado:** Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09. S07 403 "Debes verificar tu correo antes de iniciar sesión". S10 400 y mensaje "El código no es válido o ya se usó."
- **Resultado observado:**
  - La pantalla muestra "RUT inválido. Formato: 12.345.678-5." en #error-run.
  - No se envió S09 con el RUT inválido.
  - La página llega a /verificar_correo.html.
  - La pantalla muestra "El código no es válido o ya se usó." en #aviso-verificacion.
  - La pantalla muestra "Debes verificar tu correo antes de iniciar sesión" en #error-login-general.
  - Respuestas: [('/clients', 201), ('/clients/verify-email', 400), ('/auth/login', 403)].
  - MongoDB: la cuenta sigue sin verificar.
- **Identificadores de correlación del frontend:** 8c1f6707-93e7-424b-9ed8-33dec82e6323, c3da2090-8aff-4676-90f4-68022d1d1c19, caba75cc-ed76-44f1-b984-a4649006c02d
- **Evidencias:**
  - ENSAYO1-P20-E1: RUT inválido rechazado (`evidencias/ensayos/ENSAYO1/P20/ENSAYO1-P20-E1-captura.jpg`)
  - ENSAYO1-P20-E2: Código inválido rechazado (`evidencias/ensayos/ENSAYO1/P20/ENSAYO1-P20-E2-captura.jpg`)
  - ENSAYO1-P20-E3: Inicio de sesión sin verificar rechazado (`evidencias/ensayos/ENSAYO1/P20/ENSAYO1-P20-E3-captura.jpg`)
  - ENSAYO1-P20-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P20/ENSAYO1-P20-E4-red.json`)
  - ENSAYO1-P20-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P20/ENSAYO1-P20-E5-logs.txt`)

## P21 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:28:23-03:00 · **Duración:** 1.6 s
- **Resultado esperado:** Aviso "Tus datos quedaron guardados." y S12 200. En la nueva sesión el teléfono sigue cambiado. fn_clients.clients tiene el teléfono nuevo.
- **Resultado observado:**
  - La pantalla muestra "Tus datos quedaron guardados." en #aviso-cuenta.
  - La página llega a /index.html.
  - La página llega a /index.html.
  - En la nueva sesión el teléfono sigue cambiado.
  - MongoDB tiene el teléfono nuevo.
- **Identificadores de correlación del frontend:** 20ff7e83-7423-4c74-9dc4-bd6b64d7425a, 33d99600-18ee-40b0-bc7e-9a674d8e96b1, 7dc7d756-c093-4094-adea-12038edbe9fc, 9f8cfeac-41ab-4679-8a4f-161fa82c00f4, eebaec5d-811c-4754-b271-93c1b3045b4e
- **Evidencias:**
  - ENSAYO1-P21-E1: Datos guardados (`evidencias/ensayos/ENSAYO1/P21/ENSAYO1-P21-E1-captura.jpg`)
  - ENSAYO1-P21-E2: Mi cuenta en una nueva sesión (`evidencias/ensayos/ENSAYO1/P21/ENSAYO1-P21-E2-captura.jpg`)
  - ENSAYO1-P21-E3: Cliente ana en fn_clients.clients (`evidencias/ensayos/ENSAYO1/P21/ENSAYO1-P21-E3-datos.json`)
  - ENSAYO1-P21-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P21/ENSAYO1-P21-E4-red.json`)
  - ENSAYO1-P21-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P21/ENSAYO1-P21-E5-logs.txt`)

## P22 (CA09): Aprobada

- **Inicio:** 2026-11-26T23:28:24-03:00 · **Duración:** 1.4 s
- **Resultado esperado:** Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11. La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."
- **Resultado observado:**
  - La pantalla muestra "Para ver esta página debes iniciar sesión." en #aviso-cuenta.
  - No se llamó a S11 sin sesión.
  - La página llega a /index.html.
  - Se revocaron en el servidor las 3 sesiones de ana (fn_auth.sessions).
  - La página llega a /iniciar_sesion.html?expirada=1.
  - La pantalla muestra "Tu sesión expiró. Inicia sesión de nuevo." en #error-login-general.
  - S12 con la sesión revocada respondió 401.
- **Identificadores de correlación del frontend:** 3d91a409-ab1a-481d-8cb7-402408019d3a, 4227b348-0dda-4859-9ca9-d140f0fb627e, 6d317531-84af-4dfa-b917-779273442166
- **Evidencias:**
  - ENSAYO1-P22-E1: Mi cuenta sin sesión (`evidencias/ensayos/ENSAYO1/P22/ENSAYO1-P22-E1-captura.jpg`)
  - ENSAYO1-P22-E2: Vuelta al login con la sesión revocada (`evidencias/ensayos/ENSAYO1/P22/ENSAYO1-P22-E2-captura.jpg`)
  - ENSAYO1-P22-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P22/ENSAYO1-P22-E3-red.json`)
  - ENSAYO1-P22-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P22/ENSAYO1-P22-E4-logs.txt`)

## P23 (CA10): Aprobada

- **Inicio:** 2026-11-26T23:28:26-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** Primero: aviso de completar con un correo válido, sin S17. Después: S17 201 y "¡Gracias …! Recibimos tu mensaje…" El mensaje queda en fn_clients.contact_messages.
- **Resultado observado:**
  - La pantalla muestra "Completa todos los campos con un correo válido." en #confirmacion-contacto.
  - No se envió S17 con el correo inválido.
  - La pantalla muestra "¡Gracias Camila! Recibimos tu mensaje" en #confirmacion-contacto.
  - MongoDB guardó el mensaje.
  - S17 respondió 201.
- **Identificadores de correlación del frontend:** 77d28555-4377-486c-8790-cc57d9b1940e
- **Evidencias:**
  - ENSAYO1-P23-E1: Confirmación del contacto (`evidencias/ensayos/ENSAYO1/P23/ENSAYO1-P23-E1-captura.jpg`)
  - ENSAYO1-P23-E2: Mensaje en fn_clients.contact_messages (`evidencias/ensayos/ENSAYO1/P23/ENSAYO1-P23-E2-datos.json`)
  - ENSAYO1-P23-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P23/ENSAYO1-P23-E3-red.json`)
  - ENSAYO1-P23-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P23/ENSAYO1-P23-E4-logs.txt`)

## P24 (CA11): Aprobada

- **Inicio:** 2026-11-26T23:28:27-03:00 · **Duración:** 1.8 s
- **Resultado esperado:** S15 200 y aviso de datos guardados. S16 204 y la fila muestra Activo: No. El login de pedro responde 403.
- **Resultado observado:**
  - La pantalla muestra "Se guardaron los datos de" en #aviso-clientes.
  - MongoDB: la comuna de pedro es Ñuñoa.
  - La pantalla muestra "Se dio de baja a" en #aviso-clientes.
  - La fila de pedro muestra Activo: No.
  - La pantalla muestra "Cuenta deshabilitada" en #error-login-general.
  - Respuestas: [('PUT', 200), ('DELETE', 204), ('POST', 403)].
- **Identificadores de correlación del frontend:** 26ad8d30-4d69-4301-8e8d-1403ff202ca0, 5560b833-4764-440f-8749-6e0b040b4511, 6de74688-14b8-47fd-a821-31534ff340c2, 92d3b203-ac02-4b95-91b6-4026df98d18f, 9d3ee67d-668e-45e5-ab10-582b1f04e73d, 9d537533-441d-4865-9e08-57df06021360, a35952f6-faa8-4e6f-9f9c-fcfdc333a0db
- **Evidencias:**
  - ENSAYO1-P24-E1: Cliente editado y dado de baja (`evidencias/ensayos/ENSAYO1/P24/ENSAYO1-P24-E1-captura.jpg`)
  - ENSAYO1-P24-E2: Pedro en clients y users (`evidencias/ensayos/ENSAYO1/P24/ENSAYO1-P24-E2-datos.json`)
  - ENSAYO1-P24-E3: Inicio de sesión de la cuenta dada de baja (`evidencias/ensayos/ENSAYO1/P24/ENSAYO1-P24-E3-captura.jpg`)
  - ENSAYO1-P24-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P24/ENSAYO1-P24-E4-red.json`)
  - ENSAYO1-P24-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P24/ENSAYO1-P24-E5-logs.txt`)

## P25 (CA12): Aprobada

- **Inicio:** 2026-11-26T23:28:28-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** S30 201 y S31 200 con sus avisos. Al entrar, la cuenta llega a despacho.html y ve el enlace Despacho, no Cajero.
- **Resultado observado:**
  - La pantalla muestra "Se creó cajero2.ensayo1.escritorio@frionatural.cl" en #aviso-usuarios.
  - La pantalla muestra "quedó con el perfil despacho" en #aviso-usuarios.
  - MongoDB: el usuario tiene el perfil ['despacho'].
  - La página llega a /despacho.html.
  - La cuenta ve el enlace Despacho y no el de Cajero.
- **Identificadores de correlación del frontend:** 08f50f50-005c-40cb-9816-2bdef29c6b91, 0aac2a45-860f-4007-9268-7f50c0f1a5ab, 10a74244-c39c-4546-a598-3e114de6cacd, 18f18bed-f0d6-4e5d-8d04-8eec021b3374, 2f71a2af-dc59-4c8a-8007-51809c240478, 464bd7e4-5425-460b-8e8d-19ffce9fcfc3, 77451990-98ee-4e5c-b721-4b8f0a129b88, 9bafb3c2-d3f8-4d83-8931-1348b9eb5bab, a1b0d966-7ae2-4097-b6cb-24a9312ea709
- **Evidencias:**
  - ENSAYO1-P25-E1: Usuario creado y con perfil cambiado (`evidencias/ensayos/ENSAYO1/P25/ENSAYO1-P25-E1-captura.jpg`)
  - ENSAYO1-P25-E2: Usuario en fn_auth.users (`evidencias/ensayos/ENSAYO1/P25/ENSAYO1-P25-E2-datos.json`)
  - ENSAYO1-P25-E3: La cuenta nueva entra con el perfil despacho (`evidencias/ensayos/ENSAYO1/P25/ENSAYO1-P25-E3-captura.jpg`)
  - ENSAYO1-P25-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P25/ENSAYO1-P25-E4-red.json`)
  - ENSAYO1-P25-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P25/ENSAYO1-P25-E5-logs.txt`)

## P26 (CA12): Aprobada

- **Inicio:** 2026-11-26T23:28:31-03:00 · **Duración:** 1.0 s
- **Resultado esperado:** Mensaje "Tu cuenta no tiene permiso para ver esta página." La API responde 403.
- **Resultado observado:**
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-administracion.
  - S29 forzado desde la consola respondió 403.
- **Identificadores de correlación del frontend:** 2de810f1-e3d8-4f5b-9cc9-b55222393a1b
- **Evidencias:**
  - ENSAYO1-P26-E1: Administración vista por un cliente (`evidencias/ensayos/ENSAYO1/P26/ENSAYO1-P26-E1-captura.jpg`)
  - ENSAYO1-P26-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P26/ENSAYO1-P26-E2-red.json`)
  - ENSAYO1-P26-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P26/ENSAYO1-P26-E3-logs.txt`)

## P27 (CA13): Aprobada

- **Inicio:** 2026-11-26T23:28:32-03:00 · **Duración:** 3.1 s
- **Resultado esperado:** En menos de 5 s aparece el evento del pedido y la fila en la tabla. S22 200 y el pedido queda EN_PREPARACION en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Preparación: ana pagó el pedido PED-000004 (pedido y aviso por la API).
  - El evento PAGADO de PED-000004 apareció en el panel en 1.22 s.
  - La pantalla muestra "El pedido PED-000004 pasó a EN_PREPARACION." en #aviso-despacho.
  - MongoDB: el pedido quedó EN_PREPARACION.
- **Identificadores de correlación del frontend:** 49f1d212-48eb-4147-98f1-0f06cbd62e60, 523b8233-5a12-4ee5-b76e-f6f8381bec5b, 78600353-a326-497d-9f91-1821181ee22d, 7c350c65-318b-42b6-8abb-4479a441fe13, be277abf-7b0c-495d-93ca-7a37a635b987, fbaf3a6a-4640-4e52-b477-0f243963f14b
- **Evidencias:**
  - ENSAYO1-P27-E1: Pedido recibido en vivo en el panel de despacho (`evidencias/ensayos/ENSAYO1/P27/ENSAYO1-P27-E1-captura.jpg`)
  - ENSAYO1-P27-E2: Pedido en MongoDB después de avanzar (`evidencias/ensayos/ENSAYO1/P27/ENSAYO1-P27-E2-datos.json`)
  - ENSAYO1-P27-E3: Pedido en preparación (`evidencias/ensayos/ENSAYO1/P27/ENSAYO1-P27-E3-captura.jpg`)
  - ENSAYO1-P27-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P27/ENSAYO1-P27-E4-red.json`)
  - ENSAYO1-P27-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P27/ENSAYO1-P27-E5-logs.txt`)

## P28 (CA13): Aprobada

- **Inicio:** 2026-11-26T23:28:35-03:00 · **Duración:** 6.6 s
- **Resultado esperado:** El indicador vuelve a "En vivo" después de la reconexión. El evento del pedido nuevo aparece sin recargar la página.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Se reinició el contenedor orders.
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - El evento del pedido PED-000005 llegó sin recargar la página.
- **Identificadores de correlación del frontend:** 51b42fc9-0132-4e56-ba9e-44cdf1990d34, 6ea21cdd-b628-470f-a856-9aa487db5a87, c6d3a227-74c6-49cf-aa4c-425ace662369, faa32740-4012-415e-bf56-87db77788aa8
- **Evidencias:**
  - ENSAYO1-P28-E1: Panel reconectado y recibiendo eventos (`evidencias/ensayos/ENSAYO1/P28/ENSAYO1-P28-E1-captura.jpg`)
  - ENSAYO1-P28-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P28/ENSAYO1-P28-E2-red.json`)
  - ENSAYO1-P28-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P28/ENSAYO1-P28-E3-logs.txt`)

## P29 (CA14): Aprobada

- **Inicio:** 2026-11-26T23:28:41-03:00 · **Duración:** 2.5 s
- **Resultado esperado:** S23 201 con neto + IVA = total. La segunda emisión devuelve el mismo número. Ana ve la boleta con el mismo número.
- **Resultado observado:**
  - La pantalla muestra "del pedido PED-000001" en #aviso-cajero.
  - La segunda emisión devolvió la misma boleta N° 1.
  - MongoDB: una boleta con neto 10252 + IVA 1948 = 12200.
  - La pantalla muestra "Boleta N° 1" en #aviso-accion-pedido.
- **Identificadores de correlación del frontend:** 3dcc7f4f-1f5b-48ab-9902-cd6bad8ffcd7, 543e3696-19fa-48fa-b831-bf4e797172a8, 69ab30ea-7540-4891-96f1-a99fd706b780, 72079a92-e786-4526-905c-d6172ea980af, b0124725-fa5d-4f70-a5b6-6bbfef5acc38, e741dba9-f4b9-4f83-bb25-a9cf557c6aac
- **Evidencias:**
  - ENSAYO1-P29-E1: Boleta emitida (`evidencias/ensayos/ENSAYO1/P29/ENSAYO1-P29-E1-captura.jpg`)
  - ENSAYO1-P29-E2: Boletas del pedido en fn_orders.receipts (`evidencias/ensayos/ENSAYO1/P29/ENSAYO1-P29-E2-datos.json`)
  - ENSAYO1-P29-E3: Ana ve la boleta en Mis pedidos (`evidencias/ensayos/ENSAYO1/P29/ENSAYO1-P29-E3-captura.jpg`)
  - ENSAYO1-P29-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P29/ENSAYO1-P29-E4-red.json`)
  - ENSAYO1-P29-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P29/ENSAYO1-P29-E5-logs.txt`)

## P30 (CA15): Aprobada

- **Inicio:** 2026-11-26T23:28:44-03:00 · **Duración:** 7.4 s
- **Resultado esperado:** El total coincide con la suma de los pedidos pagados en MongoDB y se muestra la frescura. El cajero ve "Tu cuenta no tiene permiso para ver esta página." y S25 responde 403.
- **Resultado observado:**
  - El total del reporte (23900) coincide con la suma en MongoDB (23900).
  - La pantalla muestra "Datos procesados hasta el evento" en #reporte-frescura.
  - La pantalla muestra "Tu cuenta no tiene permiso para ver esta página." en #aviso-reporte.
  - S25 pedido por el cajero respondió 403.
- **Identificadores de correlación del frontend:** 03c9b6c8-3bee-4e1f-b0fa-4443024df6ae, c1d60319-442a-4fef-bb74-4543f26f14bd
- **Evidencias:**
  - ENSAYO1-P30-E1: Pedidos vendidos del mes en fn_orders.orders (`evidencias/ensayos/ENSAYO1/P30/ENSAYO1-P30-E1-datos.json`)
  - ENSAYO1-P30-E2: Reporte del dueño (`evidencias/ensayos/ENSAYO1/P30/ENSAYO1-P30-E2-captura.jpg`)
  - ENSAYO1-P30-E3: Reporte visto por el cajero (`evidencias/ensayos/ENSAYO1/P30/ENSAYO1-P30-E3-captura.jpg`)
  - ENSAYO1-P30-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P30/ENSAYO1-P30-E4-red.json`)
  - ENSAYO1-P30-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P30/ENSAYO1-P30-E5-logs.txt`)

## P32 (CA01): Aprobada

- **Inicio:** 2026-11-26T23:28:51-03:00 · **Duración:** 3.0 s
- **Resultado esperado:** Después de 20 intentos el gateway responde 429 "Demasiadas solicitudes, intenta en un minuto" y la interfaz lo muestra.
- **Resultado observado:**
  - La pantalla muestra "Demasiadas solicitudes, intenta en un minuto" en #error-login-general.
  - Respuestas de S07: 10 veces 401 y 1 veces 429.
  - El gateway respondió 429 al superar el límite.
- **Identificadores de correlación del frontend:** 1003801b-079a-41a2-850b-fb4cc84241bf, 12f0232d-6105-4e15-854b-9acfda86e4ea, 203ee39d-163e-44f3-8a88-c8929f42f003, 3cc68711-3c41-4b72-8ef5-3a4be7c8304d, 60dbf73d-8e95-4eff-a6cb-82dc4fb8c4e3, 87f65120-d1f9-474a-9bbb-c3b181fa5151, a1ce7b42-a074-40b5-9225-838dc5e23201, a2ba36e7-c9c9-4072-909d-beb8c4b5377f, d5a768ba-0654-4b39-922d-f0b0ad8e819e, de6f114a-d8df-49c6-b5ac-229558a726b1, ee830b23-5cee-4d5d-a075-f900f4fd040f
- **Evidencias:**
  - ENSAYO1-P32-E1: Límite de intentos de inicio de sesión (`evidencias/ensayos/ENSAYO1/P32/ENSAYO1-P32-E1-captura.jpg`)
  - ENSAYO1-P32-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO1/P32/ENSAYO1-P32-E2-red.json`)
  - ENSAYO1-P32-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO1/P32/ENSAYO1-P32-E3-logs.txt`)
