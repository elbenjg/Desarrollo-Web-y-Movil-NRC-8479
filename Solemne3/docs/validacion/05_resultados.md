# Etapa 6. Resultados, indicadores y conclusiones por requisito

Este documento lo genera `tests/e2e/resultados.py` a partir de los registros de las ejecuciones; los números no se escribieron a mano.

- **Versión evaluada:** v2.6 (las cuatro ejecuciones formales corresponden a la misma versión).
- **Protocolo:** v1 (27-11-2026).
- **Ejecuciones consolidadas:** RUN15, RUN16, RUN17, RUN18 y la revisión manual P31.
- **Regla para consolidar repeticiones (definida en el protocolo):** una prueba cuenta como aprobada solo si aprobó en todas sus ejecuciones de la versión evaluada; si aprobó en unas y falló en otras se informa como intermitente y no cuenta como aprobada.

## Ejecuciones

| Ejecución | Fecha | Viewport | Pruebas | Aprobadas | Fallidas | Bloqueadas |
|---|---|---|---|---|---|---|
| RUN15 | 28-11-2026 | escritorio 1366 x 768 | 32 | 32 | 0 | 0 |
| RUN16 | 28-11-2026 | escritorio 1366 x 768 | 20 | 20 | 0 | 0 |
| RUN17 | 28-11-2026 | móvil 390 x 844 (emulación móvil de Chrome) | 20 | 20 | 0 | 0 |
| RUN18 | 28-11-2026 | móvil 390 x 844 (emulación móvil de Chrome) | 20 | 20 | 0 | 0 |
| P31 (revisión manual) | 28-11-2026 | móvil 390 x 844 | 1 | 1 | 0 | 0 |

En total hubo **93 ejecuciones de pruebas** (contando repeticiones) sobre **33 pruebas distintas** planificadas.

## Resultado por prueba

| Prueba | Criterio | Escenario | Recorrido | RUN15 | RUN16 | RUN17 | RUN18 | Manual | Consolidado |
|---|---|---|---|---|---|---|---|---|---|
| P01 | CA01 | Éxito | RC3 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P02 | CA01 | Rechazo | RC3 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P03 | CA02 | Éxito | RC2 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P04 | CA02 | Éxito | RC2 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P05 | CA02 | Rechazo | RC2 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P06 | CA02 | Límite | RC2 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P07 | CA02 | Recuperación | RC2 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P08 | CA03 | Éxito | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P09 | CA04 | Éxito | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P10 | CA04 | Límite | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P33 | CA04 | Límite | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P11 | CA05 | Éxito | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P12 | CA05 | Límite | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P13 | CA06 | Éxito | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P14 | CA06 | Rechazo | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P15 | CA06 | Recuperación | RC1 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P16 | CA06 | Límite | — | Aprobada | — | — | — | — | Aprobada |
| P17 | CA07 | Éxito | — | Aprobada | — | — | — | — | Aprobada |
| P18 | CA07 | Rechazo | — | Aprobada | — | — | — | — | Aprobada |
| P19 | CA08 | Éxito | RC3 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P20 | CA08 | Rechazo | RC3 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P21 | CA09 | Éxito | RC3 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P22 | CA09 | Rechazo | RC3 | Aprobada | Aprobada | Aprobada | Aprobada | — | Aprobada |
| P23 | CA10 | Éxito | — | Aprobada | — | — | — | — | Aprobada |
| P24 | CA11 | Éxito | — | Aprobada | — | — | — | — | Aprobada |
| P25 | CA12 | Éxito | — | Aprobada | — | — | — | — | Aprobada |
| P26 | CA12 | Rechazo | — | Aprobada | — | — | — | — | Aprobada |
| P27 | CA13 | Éxito | — | Aprobada | — | — | — | — | Aprobada |
| P28 | CA13 | Recuperación | — | Aprobada | — | — | — | — | Aprobada |
| P29 | CA14 | Éxito | — | Aprobada | — | — | — | — | Aprobada |
| P30 | CA15 | Éxito | — | Aprobada | — | — | — | — | Aprobada |
| P31 | CA01 a CA09 | Manual | — | — | — | — | — | Aprobada | Aprobada |
| P32 | CA01 | Límite | — | Aprobada | — | — | — | — | Aprobada |

## Conteos de pruebas distintas

| Estado consolidado | Pruebas | IDs |
|---|---|---|
| Aprobadas | 33 | P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P33, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P31, P32 |
| Fallidas o intermitentes | 0 | — |
| Bloqueadas | 0 | — |
| No ejecutadas | 0 | — |

## Indicadores

| Indicador | Definición | Valor | Cuidado de interpretación |
|---|---|---|---|
| Cobertura del diseño | Requisitos con criterios y pruebas definidos / requisitos en alcance | 15/15 = 100.0 % | Mide planificación, no logro |
| Ejecución del plan | Pruebas distintas con resultado aprobado o fallido / pruebas planificadas | 33/33 = 100.0 % | Bloqueadas: 0; no ejecutadas: 0 |
| Aprobación observada | Pruebas distintas aprobadas / pruebas distintas ejecutadas | 33/33 = 100.0 % | Consolida 93 ejecuciones con la regla de arriba |
| Logro demostrado | Requisitos con criterios cumplidos y evidencia suficiente / requisitos en alcance | 12/15 = 80.0 % | Los requisitos que dependen de un doble de prueba cuentan como parciales |

Los porcentajes describen esta versión en este entorno; no equivalen a una probabilidad de éxito en producción.

## Conclusión por requisito

| Requisito | Pruebas | Resultado | Límite de validez |
|---|---|---|---|
| RF1 El cliente arma un pedido con los productos disponibles de la carta | P08, P09, P10, P33, P13, P14, P15, P16 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF2 El pedido se prepara solo después de confirmado el pago | P11, P12, P27, P28 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF3 El cliente puede anular una compra indicando el motivo | P13, P14, P15, P16, P17, P18 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF4 Las ventas se asocian a un cajero y solo a clientes registrados | P29 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF5 Registro de clientes con sus datos y validación real del correo | P19, P20, P21, P22 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF6 El registro lo hace el cliente en la web o el administrador | P19, P20, P24 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF7 Consultar y actualizar la disponibilidad de los productos | P03, P04, P05, P06, P07, P08 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF8 Emitir una boleta digital por venta y enviarla al correo del cliente | P29 | Parcialmente demostrado | El envío de la boleta llega a la bandeja de prueba, no a un correo real |
| RF9 Reporte de ventas por período para el dueño | P30 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF10 Mantenedores de productos, usuarios y clientes | P03, P04, P05, P06, P07, P24, P25, P26 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF11 Validación del correo mediante una API de mensajería | P19, P20 | Parcialmente demostrado | El correo es un doble de prueba: se comprobó el flujo con la bandeja, no con una API de mensajería real |
| RF12 Autenticación y acceso según el perfil | P01, P02, P25, P26, P32 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF13 Órdenes de despacho en orden de llegada | P27, P28 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
| RF14 Pago en una plataforma externa | P11, P12 | Parcialmente demostrado | El proveedor de pagos es un doble de prueba: se comprobó el contrato del aviso firmado, no un proveedor real |
| RF15 Formulario de contacto | P23 | Demostrado en el entorno evaluado | Entorno local, datos ficticios, emulación móvil |
