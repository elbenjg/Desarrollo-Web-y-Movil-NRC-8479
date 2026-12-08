# Registro de la ejecución RUN19

| Campo | Valor |
|---|---|
| Ejecución | RUN19 |
| Fecha y hora de inicio | 2026-11-28T15:04:18-03:00 |
| Ejecutor | Benjamín (script lanzado en su equipo) |
| Versión | v2.6 |
| Protocolo | v1 (27-11-2026) |
| Entorno | Docker Compose local, Windows 11; límite general del gateway 600/min (el de inicio de sesión se mantiene en 20/min) |
| Estado inicial | Sin restaurar |
| Navegador | Google Chrome 158.0.8127.88 controlado por Playwright |
| Viewport | escritorio 1366 x 768 |
| Pruebas | P08 |
| Fecha y hora de término | 2026-11-28T15:04:20-03:00 |

Resultado: 1 aprobada, 0 fallidas, 0 bloqueadas, 0 no ejecutadas.

## P08 (CA03): Aprobada

- **Inicio:** 2026-11-28T15:04:18-03:00 · **Duración:** 2.5 s
- **Resultado esperado:** Los productos y precios de la carta son los de S01 con disponible=true. Tras el cambio, el producto 6 no aparece.
- **Resultado observado:**
  - La carta muestra los productos [1, 2, 3, 4, 5, 6, 7], los mismos de S01.
  - Los nombres de la carta coinciden con S01.
  - El admin marcó el producto 6 como no disponible.
  - Tras recargar, el producto 6 ya no aparece en la carta.
  - Restauración: el producto 6 vuelve a estar disponible.
- **Identificadores de correlación del frontend:** 2224eb8e-1e07-4d59-a329-11b171f667dc, 8e124782-fdeb-43bb-968b-d2e8aabf7c62
- **Evidencias:**
  - RUN19-P08-E1: Productos de S01 (available=true) (`evidencias/v2.6/RUN19/P08/RUN19-P08-E1-datos.json`)
  - RUN19-P08-E2: Carta con todos los productos disponibles (`evidencias/v2.6/RUN19/P08/RUN19-P08-E2-captura.jpg`)
  - RUN19-P08-E3: Carta sin el producto 6 (`evidencias/v2.6/RUN19/P08/RUN19-P08-E3-captura.jpg`)
  - RUN19-P08-E4: Producto 6 en MongoDB (`evidencias/v2.6/RUN19/P08/RUN19-P08-E4-datos.json`)
  - RUN19-P08-E5: Solicitudes del frontend al API Gateway durante la prueba (sin credenciales) (`evidencias/v2.6/RUN19/P08/RUN19-P08-E5-red.json`)
  - RUN19-P08-E6: Líneas de los logs de los contenedores con los identificadores de correlación de la prueba (`evidencias/v2.6/RUN19/P08/RUN19-P08-E6-logs.txt`)

**Preparación de esta ejecución dirigida (incidencia I-07):** se restauró el estado inicial con `docker compose down -v` y `up`, y el admin dejó el producto 7 con stock 0 (S05) antes de lanzar P08 con `--sin-reiniciar`. Así la carta tiene un producto agotado.
