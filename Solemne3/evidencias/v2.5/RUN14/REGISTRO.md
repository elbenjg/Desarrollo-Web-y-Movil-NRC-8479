# Registro de la ejecución RUN14

| Campo | Valor |
|---|---|
| Ejecución | RUN14 |
| Fecha y hora de inicio | 2026-11-27T00:11:54-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.5 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Restaurado con docker compose down -v y up (datos de seed.py) |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | movil 390 x 844 (emulación móvil de Chrome) |
| Pruebas | P27, P28 |
| Fecha y hora de término | 2026-11-27T00:12:04-03:00 |

Resultado: 2 aprobadas, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P27 (CA13): Aprobada

- **Inicio:** 2026-11-27T00:11:54-03:00 · **Duración:** 3.6 s
- **Resultado esperado:** En menos de 5 s aparece el evento del pedido y la fila en la tabla. S22 200 y el pedido queda EN_PREPARACION en MongoDB.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Preparación: ana pagó el pedido PED-000001 (pedido y aviso por la API).
  - El evento PAGADO de PED-000001 apareció en el panel en 1.51 s.
  - La pantalla muestra "El pedido PED-000001 pasó a EN_PREPARACION." en #aviso-despacho.
  - MongoDB: el pedido quedó EN_PREPARACION.
- **Identificadores de correlación del frontend:** 2db0882a-480b-4bd6-bbe0-5b1aeef40491, 46d88146-25b0-433b-bdeb-7ea38018806e, 8df1d299-51fc-439c-80fd-95f0a6756720, b252ab34-1aa3-4e83-b9cb-d92563ee237e, c8d43ff5-709d-473f-bcd2-ff8a2331167e, d44cc74e-bba8-4214-9887-adedc4703356, da081935-5078-467f-8d89-8e924049108b
- **Evidencias:**
  - RUN14-P27-E1: Pedido recibido en vivo en el panel de despacho (`evidencias/v2.5/RUN14/P27/RUN14-P27-E1-captura.jpg`)
  - RUN14-P27-E2: Pedido en MongoDB después de avanzar (`evidencias/v2.5/RUN14/P27/RUN14-P27-E2-datos.json`)
  - RUN14-P27-E3: Pedido en preparación (`evidencias/v2.5/RUN14/P27/RUN14-P27-E3-captura.jpg`)
  - RUN14-P27-E4: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN14/P27/RUN14-P27-E4-red.json`)
  - RUN14-P27-E5: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN14/P27/RUN14-P27-E5-logs.txt`)

## P28 (CA13): Aprobada

- **Inicio:** 2026-11-27T00:11:58-03:00 · **Duración:** 6.3 s
- **Resultado esperado:** El indicador vuelve a "En vivo" después de la reconexión. El evento del pedido nuevo aparece sin recargar la página.
- **Resultado observado:**
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - Se reinició el contenedor orders.
  - La pantalla muestra "En vivo" en #indicador-vivo.
  - El evento del pedido PED-000002 llegó sin recargar la página.
- **Identificadores de correlación del frontend:** 20dec037-de58-4f05-948c-3926956e1965, 2c54f98b-a169-44fd-a50a-eb7cb3b38e09, 52646549-7864-4d23-8e1a-40888d92a56f, e68cdd2a-769f-43f8-997b-ff1d58c9e704
- **Evidencias:**
  - RUN14-P28-E1: Panel reconectado y recibiendo eventos (`evidencias/v2.5/RUN14/P28/RUN14-P28-E1-captura.jpg`)
  - RUN14-P28-E2: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.5/RUN14/P28/RUN14-P28-E2-red.json`)
  - RUN14-P28-E3: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.5/RUN14/P28/RUN14-P28-E3-logs.txt`)
