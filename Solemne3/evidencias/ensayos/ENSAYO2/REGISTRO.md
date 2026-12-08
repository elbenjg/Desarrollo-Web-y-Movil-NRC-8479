# Registro de la ejecución ENSAYO2

| Campo | Valor |
|---|---|
| Ejecución | ENSAYO2 |
| Fecha y hora de inicio | 2026-11-26T23:31:55-03:00 |
| Ejecutor | Ensayo de depuración (no formal) |
| Versión | v1.3 con cambios sin registrar |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P09, P10, P33 |
| Fecha y hora de término | 2026-11-26T23:32:00-03:00 |

Resultado: 3 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P09 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:31:55-03:00 · **Duración:** 2.3 s
- **Resultado esperado:** S18 responde 201 y la página pasa a pago.html?pedido=PED-… El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor. El stock de los productos 1 y 3 baja en 2 y 1.
- **Resultado observado:**
  - La página llega a /pago.html?pedido=PED-000001.
  - MongoDB: PED-000001 en PENDIENTE_PAGO con total 12200.
  - El stock bajó de {1: 50, 3: 50} a {1: 48, 3: 49}.
  - S18 respondió 201.
- **Identificadores de correlación del frontend:** 7f21a4dc-4454-47fa-8b16-8eaed0ebedf6, 87dc83b2-b343-4462-9c6d-6db5914cb246, 94d03000-11cf-4e86-a129-f96aff64e411, ac262ac1-2fcc-4d35-9305-19e41c91d194
- **Evidencias:**
  - ENSAYO2-P09-E1: Carrito con dos productos y datos de envío (`evidencias/ensayos/ENSAYO2/P09/ENSAYO2-P09-E1-captura.jpg`)
  - ENSAYO2-P09-E2: Página de pago con el pedido creado (`evidencias/ensayos/ENSAYO2/P09/ENSAYO2-P09-E2-captura.jpg`)
  - ENSAYO2-P09-E3: Pedido PED-000001 en fn_orders.orders (`evidencias/ensayos/ENSAYO2/P09/ENSAYO2-P09-E3-datos.json`)
  - ENSAYO2-P09-E4: Stock de los productos 1 y 3 antes y después (`evidencias/ensayos/ENSAYO2/P09/ENSAYO2-P09-E4-datos.json`)
  - ENSAYO2-P09-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO2/P09/ENSAYO2-P09-E5-red.json`)
  - ENSAYO2-P09-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO2/P09/ENSAYO2-P09-E6-logs.txt`)

## P10 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:31:58-03:00 · **Duración:** 1.7 s
- **Resultado esperado:** Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)". S18 responde 409. No se crea pedido y el stock del producto 5 sigue en 3.
- **Resultado observado:**
  - Preparación: el admin dejó el producto 5 con stock 3.
  - La pantalla muestra "Producto 5 sin stock o no disponible" en #aviso-carrito.
  - S18 respondió 409.
  - No se creó ningún pedido.
  - El stock del producto 5 sigue en 3.
  - Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.
- **Identificadores de correlación del frontend:** 6a7ffeea-23c4-4a64-bb6c-c23e05435be8, 710b21c7-dfd6-43f0-b1e7-ee76c3a648ec
- **Evidencias:**
  - ENSAYO2-P10-E1: Rechazo por falta de stock (`evidencias/ensayos/ENSAYO2/P10/ENSAYO2-P10-E1-captura.jpg`)
  - ENSAYO2-P10-E2: Producto 5 en MongoDB después del rechazo (`evidencias/ensayos/ENSAYO2/P10/ENSAYO2-P10-E2-datos.json`)
  - ENSAYO2-P10-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO2/P10/ENSAYO2-P10-E3-red.json`)
  - ENSAYO2-P10-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO2/P10/ENSAYO2-P10-E4-logs.txt`)

## P33 (CA04): Aprobada

- **Inicio:** 2026-11-26T23:31:59-03:00 · **Duración:** 0.9 s
- **Resultado esperado:** La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto." No se envía ninguna solicitud al servidor.
- **Resultado observado:**
  - La pantalla muestra "Puedes pedir hasta 50 unidades de un producto." en #aviso-flotante.
  - El carrito quedó con [{'id': 1, 'cantidad': 50}].
  - La cantidad en pantalla quedó en 50.
  - No se envió ninguna solicitud al servidor.
- **Identificadores de correlación del frontend:** cf57136b-8179-4c1b-b6c7-92ef25239cd6
- **Evidencias:**
  - ENSAYO2-P33-E1: Carrito guardado en el navegador (`evidencias/ensayos/ENSAYO2/P33/ENSAYO2-P33-E1-datos.json`)
  - ENSAYO2-P33-E2: Cantidad limitada a 50 (`evidencias/ensayos/ENSAYO2/P33/ENSAYO2-P33-E2-captura.jpg`)
  - ENSAYO2-P33-E3: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/ensayos/ENSAYO2/P33/ENSAYO2-P33-E3-red.json`)
  - ENSAYO2-P33-E4: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/ensayos/ENSAYO2/P33/ENSAYO2-P33-E4-logs.txt`)
