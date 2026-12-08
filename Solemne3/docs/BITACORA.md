# Bitácora de integración

Cada incremento conecta una parte del frontend con el backend real y queda asociado a una versión del sistema, de
v1.0 (copia sin cambios de la Solemne 1 y la Solemne 2) a v2.6 (versión final). La versión vigente está en el archivo
`VERSION`. Los requisitos (RF) y servicios (S) mantienen los identificadores de la Solemne 2.

| Incremento | Fecha | Versión | Flujo | Diferencia de contrato encontrada | Cambio realizado | Prueba asociada | Estado | Siguiente acción |
|---|---|---|---|---|---|---|---|---|
| INC00 | 2026-11-15 | v1.0 | Todos | Ninguna | Línea base: copia sin cambios del frontend de la Solemne 1 y del backend de la Solemne 2 | Suite `pytest` de la Solemne 2 (41 pruebas) | Registrada | Integrar el inicio de sesión |
| INC01 | 2026-11-15 | v1.1 | F01 Iniciar y cerrar sesión (RF12; S07, S08) | El formulario de login solo validaba los campos y no creaba una sesión. Además, el navegador bloqueaba las llamadas al gateway porque el frontend corre en otro origen (CORS). | Login y logout reales contra el gateway; sesión en `sessionStorage` con vencimiento; cada solicitud envía el token y un `X-Correlation-Id`; CORS habilitado en el gateway solo para el origen del frontend | `test_cors_solo_permite_el_origen_del_frontend` y revisión manual en Chrome | Integrado | Revisar en un viewport móvil |
| INC02 | 2026-11-15 | v1.1 | F02 Mantener el inventario (RF7, RF10; S01, S03-S06) | No existía la pantalla de inventario (pendiente desde la Solemne 2) | Nueva página `inventario.html`: lista con stock, agregar, editar, cambiar stock y disponibilidad, y eliminar, según el rol | Revisión manual en Chrome y lectura de la base de datos | Integrado | Conectar la carta al catálogo de la API |
| INC03 | 2026-11-16 | v1.2 | F01 y F02: evidencia por contenedor | Los logs solo registraban método, ruta y estado. No mostraban la consulta a Vault y al Auth Service, la verificación del secreto interno ni la operación en MongoDB. Además, el gateway no enviaba el `X-Correlation-Id` al Auth Service en la introspección, así que esa llamada quedaba con otro identificador | El gateway registra la lectura en Vault, la respuesta del Auth Service y si la ruta se permite o se deniega, y propaga el identificador al Auth Service. El Auth Service registra el login y la introspección. Inventory registra la verificación del secreto y cada operación en MongoDB. Los logs no incluyen tokens, claves ni correos | Recorrido de inicio de sesión e inventario revisado en Chrome y en los logs; suite `pytest` (42 pruebas) | Integrado | Levantar el sistema con Docker Compose |
| INC04 | 2026-11-16 | v1.3 | Todos: arranque con Docker | Levantar el sistema exigía instalar Vault, MongoDB, Node y OpenSSL en Windows y usar scripts de PowerShell. | Docker Compose con un contenedor por componente y el contenedor `preparar` para los secretos, el certificado y los datos de prueba. Las pruebas que simulan caídas detienen y reinician contenedores. La prueba de carga mide CPU y memoria con una muestra de `docker compose stats` tomada durante cada escenario | Suite `pytest` (42 pruebas) y prueba de carga (`tests/carga.py`) con todos los escenarios dentro del objetivo y sin errores | Integrado | Conectar la carta, el carrito y el pago |
| INC05 | 2026-11-27 | v2.0 | F03 Carta, F04 Carrito y pedido, F05 Pago (RF1, RF2, RF14; S01, S18, S26-S28) | La carta leía la lista local de `productos.js`; el carrito no creaba pedidos y el pago no llamaba al backend. En el ensayo ENSAYO1 (P10) apareció que S18 acepta como máximo 50 unidades por ítem: el carrito permitía cualquier cantidad y el rechazo llegaba como un mensaje técnico en inglés (422) | La carta y el carrito usan S01; el carrito crea el pedido con S18, limita cada producto a 50 unidades y avisa; el pago usa S26 y consulta S27 hasta que llega la confirmación del proveedor de prueba | P08 a P12 y P33 (ENSAYO2 y ENSAYO3; ejecuciones formales desde RUN01) | Integrado | Mis pedidos |
| INC06 | 2026-11-27 | v2.0 | F08 Registro y verificación, F10 Contacto (RF5, RF6, RF11, RF15; S09, S10, S17) | El registro solo validaba el formulario y no existía la pantalla de verificación; el contacto mostraba un mensaje local. El correo es un doble de prueba: el código queda en `fn_clients.outbox` | Registro con S09 y nueva página `verificar_correo.html` con S10; el admin puede registrar clientes desde la misma página; contacto con S17; `scripts/ver_correo.py` para leer el código en las pruebas manuales | P19, P20 y P23 | Integrado | Mi cuenta |
| INC07 | 2026-11-27 | v2.1 | F06 Mis pedidos, F07 Anular, F09 Mi cuenta (RF1, RF3, RF5; S11, S12, S19-S21, S24, G01, G02) | No existían las pantallas. S21 exige un motivo de al menos 5 caracteres y el cliente solo anula pedidos PENDIENTE_PAGO o PAGADO; el campo `envio` de G01 está restringido para cajero y dueño | Nuevas páginas `mis_pedidos.html` (GraphQL G02 y G01, aviso cuando la respuesta trae errores parciales, anulación con motivo validado igual que el backend y boleta) y `mi_cuenta.html` | P13 a P18, P21 y P22 | Integrado | Pantallas del personal |
| INC08 | 2026-11-27 | v2.2 | F11, F12 Administración; F13 Despacho; F14 Cajero; F15 Reporte (RF4, RF6, RF8-RF10, RF12, RF13; S13-S16, S19, S22-S25, S29-S31, S33) | No existían las pantallas. El panel en vivo (S33) exige el token, pero `EventSource` del navegador no permite enviar el encabezado `Authorization` | Nuevas páginas `administracion.html`, `despacho.html`, `cajero.html` y `reporte.html`; el panel de despacho lee el flujo SSE con `fetch` y un lector de flujo, y se reconecta con `Last-Event-ID` | P24 a P30 | Integrado | Protocolo y ejecuciones formales |
| INC09 | 2026-11-27 | v2.3 | Todos: protocolo y pruebas desde el frontend | Ninguna | Protocolo v1 (15 criterios, 33 fichas) generado desde `tests/e2e/plan.py`; script `tests/e2e/recorridos.py` que ejecuta las pruebas en Chrome y guarda registro y evidencias; diagrama en Structurizr DSL | Ejecuciones formales RUN01 a RUN04 y regresión con `pytest` | Integrado | Analizar resultados |
| INC10 | 2026-11-27 | v2.4 | F02, F06, F11, F12, F13, F14, F15 en móvil | Las tablas de varias columnas escondían acciones y datos a la derecha en 390 px (incidencia I-05, revisión P31) | Bajo 576 px cada fila de tabla se muestra como tarjeta con sus datos etiquetados | Revisión P31-v2 y RUN05 a RUN08 | Integrado | Corregir I-06 |
| INC11 | 2026-11-27 | v2.5 | F13 Panel de despacho | Un pago que llegaba mientras el panel se reconectaba no se mostraba (incidencia I-06, RUN05 P28) | El gateway envía al abrir el flujo SSE el número de evento desde el que parte, así el panel siempre reanuda con `Last-Event-ID` | RUN09 a RUN14, revisión P31-v3 y `pytest` | Integrado | Revisión manual de la versión |
| INC12 | 2026-11-28 | v2.6 | F03 Carta, F04 Carrito, F05 Pago | S01 no informaba si un producto estaba agotado, así que la carta lo seguía ofreciendo (I-07); la página de pago no explicaba cómo confirmar el pago simulado (I-08) | S01 y S02 agregan `agotado`; la carta muestra "Sin stock" y el pago muestra el comando del proveedor simulado | RUN15 a RUN19, revisión P31-v4 y `pytest` | Integrado | Ninguna |

Los cambios de arquitectura que salieron de estos incrementos, con su motivo, están en la sección 4 del informe.

## Revisión manual de INC01 e INC02 (anterior al protocolo)

Es la prueba con que comprobamos el inicio de sesión y el inventario en el Avance 1, con el backend real y Chrome en
escritorio. Es anterior al protocolo formal (INC09), por eso no tiene criterios, fichas ni evidencias numeradas.

| Escenario | Cuenta | Resultado observado |
|---|---|---|
| Inventario sin sesión | Sin sesión | La página pide iniciar sesión y no llama a la API |
| Contraseña incorrecta | admin | "Correo o contraseña incorrectos." (401) |
| Demasiados intentos | admin | "Demasiadas solicitudes, intenta en un minuto" (429) |
| Inicio de sesión correcto | admin | Redirige al inventario; muestra los 7 productos con stock |
| Agregar producto | admin | Producto 8 creado; aparece en la tabla y en la base de datos |
| Cambiar stock y disponibilidad | admin | Stock 12 y no disponible, confirmado en la base de datos |
| Editar producto | admin | Precio de 3.900 a 4.100, confirmado en la base de datos |
| Stock inválido (-3) | admin | Aviso en pantalla; no se envía la solicitud |
| Eliminar producto | admin | Pide confirmación; luego desaparece de la tabla |
| Permisos del dueño | dueño | Sin formulario ni botones de editar o eliminar; cambia el stock; crear un producto llamando a la API da 403 |
| Permisos del cliente | cliente | Redirige al inicio; el inventario dice que no tiene permiso; cambiar stock llamando a la API da 403 |
| Sesión expirada o revocada | admin | Vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo." |
| inventory detenido | admin | "No se pudo cargar el inventario: Error al comunicarse con el servicio" con su referencia |
| Cerrar sesión | admin, dueño, cliente | Revoca el token y vuelve al inicio |

En los registros del servicio inventory aparecen los mismos identificadores de correlación que genera el
navegador, lo que permite unir cada acción en pantalla con su procesamiento en el backend.
