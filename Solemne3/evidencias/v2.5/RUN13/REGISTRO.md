# Registro de la ejecución RUN13

| Campo | Valor |
|---|---|
| Ejecución | RUN13 |
| Fecha y hora de inicio | 2026-11-27T00:11:26-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.5 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P27, P28 |
| Fecha y hora de término | 2026-11-27T00:11:37-03:00 |

Resultado: 2 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P27 (CA13): Aprobada

- **Inicio:** 2026-11-27T00:11:26-03:00 · **Duración:** 3.9 s
- **Resultado esperado:** En menos de 5 s aparece el evento del pedido y la fila en la tabla. S22 200 y el pedido queda EN_PREPARACION en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Preparación: ana pagó el pedido PED-000001 (pedido y aviso por la API).
  - El evento PAGADO de PED-000001 apareció en el panel en 1.49 s.
  - La pantalla muestra "El pedido PED-000001 pasó a EN_PREPARACION." en #aviso-despacho.
  - MongoDB: el pedido quedó EN_PREPARACION.
- **Identificadores de correlación del frontend:** 0386c716-4311-4d62-947a-014ea0eaaa1e, 406e7ac4-d03b-4830-a41d-f0e16835c4c0, 6c32d8a6-10eb-44d4-82e5-7d01ea25b6f9, ac7673e2-d3bb-451b-8a4c-7270614b48da, b46adc55-8f14-4556-9d3b-c8764c6e14d6, df80b2cc-ecd0-427f-9596-992077b6af43
- **Evidencias:**
  - RUN13-P27-E1: Pedido recibido en vivo en el panel de despacho (`evidencias/v2.5/RUN13/P27/RUN13-P27-E1-captura.jpg`)
  - RUN13-P27-E2: Pedido en MongoDB después de avanzar (`evidencias/v2.5/RUN13/P27/RUN13-P27-E2-datos.json`)
  - RUN13-P27-E3: Pedido en preparación (`evidencias/v2.5/RUN13/P27/RUN13-P27-E3-captura.jpg`)
  - RUN13-P27-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN13/P27/RUN13-P27-E4-red.json`)
  - RUN13-P27-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN13/P27/RUN13-P27-E5-logs.txt`)

## P28 (CA13): Aprobada

- **Inicio:** 2026-11-27T00:11:30-03:00 · **Duración:** 6.5 s
- **Resultado esperado:** El indicador vuelve a "En vivo" después de la reconexión. El evento del pedido nuevo aparece sin recargar la página.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Se reinició el contenedor orders.
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - El evento del pedido PED-000002 llegó sin recargar la página.
- **Identificadores de correlación del frontend:** 1279d46d-8d6c-447e-8c09-fcdc870213f1, bea29d15-a3b6-4ba5-93fb-a1969fc7a02a, d1a67d82-175e-40f3-8b77-597b610090a3, e57c13a7-9368-4060-92d9-0d446f150968
- **Evidencias:**
  - RUN13-P28-E1: Panel reconectado y recibiendo eventos (`evidencias/v2.5/RUN13/P28/RUN13-P28-E1-captura.jpg`)
  - RUN13-P28-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN13/P28/RUN13-P28-E2-red.json`)
  - RUN13-P28-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN13/P28/RUN13-P28-E3-logs.txt`)
