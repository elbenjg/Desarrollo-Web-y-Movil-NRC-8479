# Informe de la Unidad 3: integración del frontend con el backend y validación basada en evidencias

**Caso:** Heladería Frío Natural. **Integrantes:** Jaime y Benjamín. **Versión evaluada:** v2.6.

Cada versión del sistema tiene un número y corresponde a un incremento de la bitácora: v1.0 es la copia sin cambios
del frontend de la Solemne 1 y del backend de la Solemne 2, v1.3 la del Avance 1, sobre la que registramos la línea
base, y v2.6 la versión final. La versión vigente está en el archivo `VERSION`. Después de v2.6 solo
se agregaron documentos y evidencias y se corrigió cómo el script de pruebas guarda los logs (incidencia I-09), sin
cambiar el sistema.

## Índice

1. [Caso y alcance](#1-caso-y-alcance)
2. [Línea base](#2-línea-base)
3. [Criterios y protocolos](#3-criterios-y-protocolos)
4. [Estrategia incremental](#4-estrategia-incremental)
5. [Resultados](#5-resultados)
6. [Incidencias y correcciones](#6-incidencias-y-correcciones)
7. [Indicadores](#7-indicadores)
8. [Conclusiones y limitaciones](#8-conclusiones-y-limitaciones)
9. [Componentes condicionales: analítica y gRPC](#9-componentes-condicionales-analítica-y-grpc)
10. [Entregables y cómo reproducir](#10-entregables-y-cómo-reproducir)
11. [Aportes de cada integrante](#11-aportes-de-cada-integrante)

## 1. Caso y alcance

Frío Natural es una heladería que vende en su local y en línea, con despacho. En las unidades anteriores construimos
el frontend responsivo (Unidad 1) y un backend seguro de microservicios (Unidad 2): API Gateway, Auth Service, Vault
como administrador de secretos, GraphQL Gateway, los subsistemas `inventory`, `orders`, `clients` y `payments`, y los
componentes condicionales `analytics` y el canal gRPC de seguimiento de pedidos.

En esta unidad conectamos todas las pantallas a ese backend real y validamos la integración siguiendo una cadena que
parte en cada requisito y termina en su conclusión: requisito, criterio de aceptación, prueba, ejecución, evidencia y
conclusión.

El alcance son los 15 requisitos funcionales del caso (RF1 a RF15) y sus 15 flujos con servicio (F01 a F15); F16
(páginas informativas) no usa servicios. Se mantienen los identificadores de la Unidad 2: requisitos RF, servicios S01
a S33 y operaciones GraphQL G01 a G03.

## 2. Línea base

Detalle completo en [`validacion/01_linea_base.md`](validacion/01_linea_base.md).

- **Estado inicial** (versión v1.3): solo estaban integrados el inicio de sesión (F01) y el inventario (F02). La
  carta usaba una lista local de productos, el carrito no creaba pedidos, el pago y el registro no llamaban al backend
  y no existían las pantallas de Mis pedidos, Mi cuenta, administración, despacho, cajero ni reporte.
- **Entorno reproducible:** Docker Compose con un contenedor por componente, imágenes con versión fija, secretos
  aleatorios generados en Vault en cada arranque, datos ficticios y cuentas por perfil. El estado inicial se restaura
  con `docker compose down -v`.
- **Componentes reales y dobles de prueba:** todos los subsistemas propios corren de verdad. Son dobles de prueba el
  proveedor de pagos (sandbox simulado con avisos firmados con HMAC) y el servicio de correo (bandeja en MongoDB).
- **Recorridos críticos:** RC1 compra completa (F03 → F04 → F05 → F06; inventory, orders, payments y GraphQL), RC2
  mantención del inventario (F02) y RC3 registro y perfil del cliente (F08 → F01 → F09; clients y auth). Juntos
  cubren lectura, cambio persistente de estado y acceso protegido.
- **Diagrama del recorrido de las solicitudes:** [`diagramas/recorrido.dsl`](diagramas/recorrido.dsl), hecho en
  Structurizr DSL y ajustado a la implementación real. Tiene vistas de contexto,
  contenedores, una vista dinámica por recorrido crítico, el panel de despacho en vivo y el despliegue con Docker
  Compose. Para verlas basta con pegar el archivo en https://playground.structurizr.com/.

Las dos vistas centrales, exportadas desde Structurizr a PNG:

**Backends principales** (vista `Backends_principales`): el gateway como única entrada, los cuatro servicios que
sostienen la venta y una base de datos por servicio.

![Backends principales de Frío Natural](diagramas/Backends_principales_DSL.png)

**Seguridad** (vista `Seguridad`): una solicitud protegida de punta a punta, con el secreto leído desde Vault, la sesión
y el rol validados en Auth Service y el secreto interno verificado por el servicio antes de escribir en MongoDB.

![Seguridad: recorrido de una solicitud protegida](diagramas/Seguridad_DSL.png)

## 3. Criterios y protocolos

Detalle completo en [`validacion/02_protocolo.md`](validacion/02_protocolo.md).

- **15 criterios de aceptación** (CA01 a CA15), uno por flujo, redactados en términos observables: lo que debe mostrar
  la interfaz, el contrato esperado y el efecto permitido sobre los datos.
- **33 fichas de prueba** (P01 a P33) con identificación, precondiciones, procedimiento, resultado esperado,
  verificación y restauración. 20 corresponden a los recorridos críticos, y cada recorrido tiene al menos un escenario
  exitoso, uno de rechazo o fallo y uno de límite o recuperación.
- **Verificación independiente de la pantalla:** cada cambio de datos se comprueba con una consulta directa a MongoDB
  del entorno de prueba y, cuando aplica, con una lectura autorizada posterior por la API. La acción en pantalla, la
  solicitud, los logs de cada contenedor y la lectura en la base se unen por el identificador de correlación que el
  frontend envía en cada solicitud (`X-Correlation-Id`).
- **Una sola fuente:** las fichas se generan desde `tests/e2e/plan.py`, el mismo archivo que usa el script de las
  pruebas, así que lo que dice el protocolo y lo que se ejecuta no se pueden separar.
- **Antes de ejecutar:** revisamos el protocolo entre los dos y lo registramos en git como v1, junto con la
  versión v2.3 del sistema, antes de la primera ejecución formal. Sus dos cambios (rediseño de P10 y nueva P33)
  ocurrieron durante los ensayos de depuración, antes de congelarlo, y quedan explicados en la incidencia I-03.
  Después no tuvo cambios.
- **Rendimiento:** no se evalúa en esta unidad y no se sacan conclusiones de rendimiento. La única medida de tiempo es
  la llegada de los eventos al panel de despacho (menos de 5 s, CA13).

## 4. Estrategia incremental

Detalle completo en [`BITACORA.md`](BITACORA.md).

Integramos de lo más acotado a lo más dependiente: primero el inicio de sesión y el inventario (INC01, INC02); luego
la evidencia por contenedor y el arranque con Docker (INC03, INC04); después la compra completa del cliente (INC05),
el registro y el contacto (INC06), Mis pedidos con GraphQL y Mi cuenta (INC07), y por último las pantallas del
personal, que necesitan pedidos ya creados: administración, despacho en vivo, cajero y reporte (INC08). El protocolo y
el script de pruebas cierran la integración (INC09). Las ejecuciones formales encontraron dos fallos más, que se
corrigieron en INC10 (tablas en móvil, I-05) e INC11 (reconexión del panel de despacho, I-06). Una revisión manual
de esa versión encontró dos problemas de uso que se corrigieron en INC12 (carta sin stock,
I-07, y confirmación del pago simulado, I-08).

Cada incremento quedó como una versión del sistema, con la diferencia de contrato que apareció, el cambio realizado y su prueba. Las
diferencias más relevantes fueron:

- La carta y el carrito trabajaban con datos locales: ahora todo pasa por el API Gateway.
- S18 acepta como máximo 50 unidades por producto y el carrito no tenía ese límite (incidencia I-03).
- El panel en vivo exige el token, pero `EventSource` no permite enviar el encabezado `Authorization`: el panel lee el
  flujo SSE con `fetch`.

Antes de pasar al siguiente incremento se repitieron los anteriores: la suite del backend (`pytest`, 42 pruebas) y,
desde INC09, las 20 pruebas críticas desde el frontend.

**Cambios de arquitectura respecto de la Unidad 2 y su motivo:**

| Cambio | Motivo |
|---|---|
| Todo el sistema corre con Docker Compose, un contenedor por componente. El contenedor `preparar` crea en cada arranque los secretos en Vault, el certificado TLS de gRPC y los datos de prueba (INC04) | En la Unidad 2 había que instalar Vault, MongoDB, Node y OpenSSL en Windows y usar scripts de PowerShell. Con Docker otra persona levanta la misma versión con un comando y vuelve al estado inicial con `down -v` |
| El gateway acepta CORS, solo desde el origen del frontend (INC01) | El frontend se sirve en otro puerto (5500) que el gateway (8000), así que el navegador bloqueaba las llamadas |
| El gateway envía el identificador de correlación al Auth Service, y los servicios registran la lectura en Vault, la validación del token, la verificación del secreto y cada operación en MongoDB, sin tokens ni claves (INC03, I-01 e I-02) | Sin esto, los logs no permitían seguir una acción del navegador hasta la base de datos |
| MongoDB se publica en `127.0.0.1:27018` | Comprobar los datos fuera de la pantalla, con consultas directas o Compass, sin chocar con un MongoDB ya instalado |
| Al abrir el flujo SSE del panel de despacho, el gateway informa el número de evento desde el que parte (INC11, I-06) | Que el panel retome desde ahí al reconectarse y no pierda pedidos |
| S01 y S02 informan `agotado`, sin revelar la cantidad (INC12, I-07) | Que la carta no ofrezca productos sin stock |
| Analítica y gRPC se mantienen (sección 9) | Los motivos de la Unidad 2 siguen vigentes |

## 5. Resultados

Detalle en [`validacion/05_resultados.md`](validacion/05_resultados.md), generado desde los registros de las
ejecuciones con `tests/e2e/resultados.py` (los números no se escribieron a mano).

**Ejecuciones de la versión final v2.6** (protocolo v1, estado inicial restaurado antes de cada una):

| Ejecución | Qué se ejecutó | Viewport | Resultado |
|---|---|---|---|
| RUN15 | Las 32 pruebas automatizadas | Escritorio 1366 x 768 | 32 de 32 aprobadas |
| RUN16 | Las 20 pruebas críticas | Escritorio 1366 x 768 | 20 de 20 |
| RUN17 y RUN18 | Las 20 pruebas críticas | Móvil 390 x 844, emulado en Chrome | 20 de 20 en cada una |
| P31-v4 | Protocolo manual responsivo (15 pantallas) | Móvil 390 x 844 | Aprobada |
| RUN19 | P08 con un producto sin stock, dirigida a la incidencia I-07 | Escritorio 1366 x 768 | 1 de 1 |
| Regresión | `pytest`, 42 pruebas de API | No aplica | 42 aprobadas |

En total, 93 ejecuciones de pruebas sobre 33 pruebas distintas: las 33 quedaron aprobadas con la regla del protocolo
(una prueba cuenta como aprobada solo si aprobó en todas sus ejecuciones de la versión evaluada). Los recorridos
críticos se ejecutaron cuatro veces cada uno, dos en escritorio y dos en móvil.

**Cobertura mínima de escenarios:**

| Ámbito | Pruebas |
|---|---|
| Funcionalidad y datos | P03, P04, P09, P11, P13 (cambio de estado verificado en MongoDB y en pantalla); P21 (persiste en una nueva sesión); P03 (persiste al recargar) |
| Reglas del negocio | P06, P10, P18, P20, P33 (datos inválidos y límites); P12 y P29 (un reintento no duplica el efecto) |
| Identidad y permisos | P22 (sin sesión y con sesión revocada); P05, P26, P30 (perfil sin permiso); P14 (pedido ajeno). El rechazo se comprueba con la respuesta 401 o 403 y el log de la ruta denegada; en P05 además se cuenta en MongoDB que no se creó ningún producto |
| Fallo y recuperación | P07 y P15 (inventory detenido: mensaje comprensible y recuperación); P28 (orders reiniciado) |
| GraphQL | P13 (agregación de pedido, productos y pagos), P14 (recurso ajeno), P15 (dato parcial con error), P16 (consulta que excede la profundidad) |
| Servicios condicionales | P27 y P28 (gRPC hacia SSE, resultado y recuperación), P30 (analítica, resultado y rechazo) |
| Frontend responsivo | RUN17 y RUN18 (acciones, validaciones y mensajes en móvil con el mismo backend) y P31 |

**Evolución respecto de la línea base y de las ejecuciones intermedias:**

- Línea base (v1.3): 2 de 15 flujos con servicio integrados (F01 y F02). Versión final: 15 de 15.
- RUN01 a RUN04 (v2.3): todas aprobadas, pero la revisión responsiva P31 falló y de ahí salió la incidencia I-05.
- RUN05 a RUN08 (v2.4, con I-05 corregida): P28 falló en RUN05, aunque había aprobado en RUN01. Así apareció la
  incidencia I-06, un fallo que depende del momento en que llega el pago.
- RUN09 a RUN14 (v2.5, con I-06 corregida): sin fallos. La revisión manual de esa versión encontró que la
  carta ofrecía un producto sin stock y que la página de pago no explicaba cómo confirmar el pago simulado
  (incidencias I-07 e I-08).
- RUN15 a RUN19 (v2.6, con I-07 e I-08 corregidas): sin fallos. Las ejecuciones anteriores se conservan en
  `evidencias/`, en una carpeta por versión, y no se mezclan con la consolidación final.

**Ejemplo de cadena de evidencia (RUN15, P09: el cliente crea un pedido desde el carrito).** La acción en pantalla
(`RUN15-P09-E1` y `E2`, capturas), la solicitud del navegador (`E5`, `POST /api/v1/orders` con respuesta 201), los logs de cada
contenedor (`E6`) y la lectura directa en MongoDB (`E3` y `E4`, pedido `PED-000001` con total $12.200 y el stock
descontado) comparten el mismo identificador de correlación `72f30f28-…`. En los logs se ve el recorrido completo:
el Auth Service valida el token de `CLI-ANA`, el gateway permite S18 al perfil cliente, `inventory` verifica el
secreto interno y reserva el stock, y `orders` responde 201.

## 6. Incidencias y correcciones

Detalle en [`validacion/04_incidencias.md`](validacion/04_incidencias.md). Las nueve quedaron cerradas, cada una con
su evidencia de origen, la causa confirmada, la versión de la corrección y una nueva ejecución:

| ID | Qué se observó | Corrección | Validación posterior | Estado |
|---|---|---|---|---|
| I-01 | El identificador de correlación no llegaba al Auth Service | v1.2 | Los logs de RUN01 a RUN19 muestran el mismo identificador en el gateway, el Auth Service y el servicio | Cerrada |
| I-02 | Los logs no mostraban Vault, el Auth Service ni MongoDB | v1.2 | Los logs de cada prueba, de RUN01 a RUN19 | Cerrada |
| I-03 | Más de 50 unidades por producto daban un mensaje técnico | v2.0 | ENSAYO2 (P09, P10 y P33) y RUN01 a RUN04 | Cerrada |
| I-04 | `pytest` dependía de los datos que dejaba una prueba manual | v1.3 y v2.3 | `pytest` con los datos restaurados, una regresión por versión | Cerrada |
| I-05 | En móvil, las tablas escondían columnas y acciones | v2.4 | P31-v2 y RUN05 a RUN08 | Cerrada |
| I-06 | Un pago que llegaba durante la reconexión no aparecía en el panel de despacho | v2.5 | P28 en RUN09, y P27 y P28 en RUN13 y RUN14 | Cerrada |
| I-07 | La carta dejaba agregar un producto sin stock; el rechazo llegaba recién al crear el pedido | v2.6 | RUN19, P08 con un producto en stock 0 | Cerrada |
| I-08 | El pago simulado quedaba esperando sin decir cómo confirmarlo | v2.6 | P11 en RUN15 a RUN18 | Cerrada |
| I-09 | Los archivos de logs de la evidencia mostraban mal las tildes | Script de pruebas; el sistema sigue en v2.6 | Los logs leídos de nuevo con el script corregido | Cerrada |

No quedan incidencias abiertas, y las ejecuciones de la versión final no encontraron fallos nuevos.

Ningún fallo dejó un flujo completo sin funcionar; cada uno se limitaba a una condición. I-05 aparecía solo en
pantallas de teléfono; I-06, solo cuando el pago llegaba mientras el panel se reconectaba; I-07, solo con un producto
en stock 0, y aun así el backend rechazaba el pedido; I-03, solo al pedir más de 50 unidades; e I-08, solo al probar
a mano con el proveedor simulado. I-01, I-02, I-04 e I-09 afectaban a la evidencia o a la repetición de las pruebas,
no al uso del sistema.

## 7. Indicadores

| Indicador | Valor | Cómo leerlo |
|---|---|---|
| Cobertura del diseño | 15/15 = 100 % | Todos los requisitos tienen criterio y pruebas. Mide planificación, no logro |
| Ejecución del plan | 33/33 = 100 % | Ninguna prueba quedó bloqueada ni sin ejecutar |
| Aprobación observada | 33/33 = 100 % | Consolida 93 ejecuciones; no hubo intermitentes en la versión final |
| Logro demostrado | 12/15 = 80 % | RF8, RF11 y RF14 cuentan como parciales porque dependen de un doble de prueba |

Los porcentajes describen esta versión en este entorno; no equivalen a una probabilidad de éxito en producción.

## 8. Conclusiones y limitaciones

**Por flujo.** La conclusión de cada requisito está en `validacion/05_resultados.md` y la trazabilidad completa
(pantalla, rol, servicio, criterio, prueba, ejecuciones y evidencias) en `validacion/matriz_trazabilidad.csv`.
"crít." indica que la prueba pertenece a un recorrido crítico y se ejecutó en RUN15 a RUN18; las demás, en RUN15.

| Flujo | Afirmación | Criterio | Ejecuciones y evidencias | Resultado | Límite de validez | Riesgo pendiente | Próxima acción |
|---|---|---|---|---|---|---|---|
| F01 Sesión (RF12) | Solo una clave válida abre sesión, cada perfil llega a su página y los intentos repetidos se limitan | CA01 | P01, P02 (crít.); P32 | Demostrado | Entorno local | Bajo | Ninguna |
| F02 Inventario (RF7, RF10) | El admin cambia productos y persiste en MongoDB; otro perfil no puede, un dato inválido se rechaza y si inventory cae la pantalla avisa y se recupera | CA02 | P03 a P07 (crít.) | Demostrado | Entorno local, datos ficticios | Dos administradores editando a la vez | Prueba de edición concurrente |
| F03 Carta (RF1, RF7) | La carta muestra lo que entrega la API | CA03 | P08 (crít.); P08 en RUN19 con un producto sin stock | Demostrado | Catálogo de 7 productos | Bajo | Ninguna |
| F04 Carrito y pedido (RF1) | El pedido se crea con el stock reservado; sin stock o sobre 50 unidades se rechaza con un mensaje claro | CA04 | P09, P10, P33 (crít.) | Demostrado | Sin concurrencia | Dos clientes comprando la última unidad | Prueba de concurrencia del stock |
| F05 Pago (RF2, RF14) | Con el aviso firmado del proveedor el pedido queda pagado; un aviso repetido no tiene un segundo efecto | CA05 | P11, P12 (crít.) | RF2 demostrado; RF14 parcial | El proveedor es un doble de prueba | Diferencias con un proveedor real | Probar con el sandbox del proveedor |
| F06 Mis pedidos con GraphQL (RF1, RF3) | El cliente ve sus pedidos igual que en el backend, no ve los ajenos, el detalle avisa si falta un dato y una consulta demasiado profunda se rechaza | CA06 | P13 a P15 (crít.); P16 | Demostrado | Entorno local | Bajo | Ninguna |
| F07 Anular pedido (RF3) | El cliente anula un pedido pendiente con motivo y el stock vuelve; un motivo corto se rechaza | CA07 | P17, P18 | Demostrado | Una ejecución en la versión final | Bajo | Repetir en móvil |
| F08 Registro y verificación (RF5, RF6, RF11) | El cliente se registra, verifica el correo con el código y entra; un RUT inválido, un código inválido o una cuenta sin verificar se rechazan | CA08 | P19, P20 (crít.) | RF5 y RF6 demostrados; RF11 parcial | El correo es una bandeja de prueba | Entrega real del correo | Probar con una API de mensajería real |
| F09 Mi cuenta (RF5) | Un cambio persiste en una nueva sesión; sin sesión válida no se accede | CA09 | P21, P22 (crít.) | Demostrado | Entorno local | Bajo | Ninguna |
| F10 Contacto (RF15) | El mensaje llega y queda guardado | CA10 | P23 | Demostrado | Una ejecución | Bajo | Ninguna |
| F11 Administrar clientes (RF6, RF10) | El admin edita y da de baja a un cliente | CA11 | P24 | Demostrado | Una ejecución | Bajo | Ninguna |
| F12 Usuarios y perfiles (RF10, RF12) | El admin crea usuarios y cambia perfiles; un cliente no puede | CA12 | P25, P26 | Demostrado | Una ejecución | Bajo | Ninguna |
| F13 Despacho en vivo (RF13, RF2) | Los pedidos pagados llegan al panel en menos de 5 s y en orden, y el panel se recupera tras reiniciar orders sin perder eventos | CA13 | P27, P28 en RUN15; antes en RUN09, RUN13 y RUN14 (v2.5, mismo código del panel y del gateway) | Demostrado | Cuatro ejecuciones después de corregir I-06, una en la versión final | Otro fallo dependiente del tiempo | Repetir P28 más veces |
| F14 Cajero y boleta (RF4, RF8) | El cajero emite una boleta por venta sin duplicarla | CA14 | P29 | RF4 demostrado; RF8 parcial | La boleta llega a la bandeja de prueba | Entrega real del correo | La misma de F08 |
| F15 Reporte (RF9) | El total coincide con los pedidos pagados en MongoDB y el cajero no accede | CA15 | P30 | Demostrado | Una ejecución, datos ficticios | Bajo | Ninguna |

F16 (páginas informativas) no usa servicios; su revisión en móvil es parte de P31.

**Conclusión global.** En el entorno evaluado, el frontend quedó conectado al backend real en los 15 flujos con
servicio, y los tres recorridos críticos funcionan de forma repetida en escritorio y en móvil, con persistencia,
permisos y recuperación verificados fuera de la pantalla. Doce requisitos quedan demostrados; RF8, RF11 y RF14 quedan
parcialmente demostrados porque el correo y el proveedor de pagos son dobles de prueba. Con estas pruebas no podemos
afirmar que el sistema funcione con un proveedor de pagos o de correo reales, con varios usuarios a la vez, en un
teléfono físico ni en otro entorno.

**Amenazas a la validez:**

- **Observador:** las pruebas las diseñó y ejecutó el mismo equipo que construyó el sistema.
- **Datos:** pocos y ficticios (7 productos, una cuenta por rol del personal y dos clientes).
- **Dobles de prueba:** el proveedor de pagos y el correo. Lo que concluimos de RF8, RF11 y RF14 se limita a su
  contrato simulado.
- **Entorno:** un solo equipo Windows con Docker, sin red real; no se probó concurrencia ni carga. Las pruebas
  automáticas levantan el gateway con el límite general en 600 solicitudes por minuto (el normal es 120), porque el
  script hace muchas solicitudes seguidas. El límite de inicio de sesión no cambia (20 por minuto, P32).
- **Móvil:** emulación en Chrome (390 x 844), no un teléfono físico.
- **Pasos sin control en pantalla:** algunos intentos no tienen un botón en la interfaz, así que la prueba los envía
  desde la sesión del navegador o directo a la API: el dueño creando un producto (P05), el pedido ajeno (P14), la
  consulta GraphQL demasiado profunda (P16) y el rechazo de la API al cliente en la administración y al cajero en el
  reporte (P26 y P30). El aviso del proveedor de pagos lo envía el script, porque el proveedor es un doble (P11 y P12),
  y la sesión se revoca borrándola en la base (P22).
- **Fallos no probados:** solo se detuvo inventory (P07 y P15) y se reinició orders (P28). No se probó la caída de
  payments, clients, el Auth Service, Vault, MongoDB, GraphQL ni analytics.
- **Repeticiones:** las pruebas que no son críticas se ejecutaron una vez en la versión final (RUN15). P27 y P28 se
  habían repetido en RUN13 y RUN14 sobre v2.5 por ser el origen de I-06; I-07 e I-08 no cambiaron el panel ni
  el gateway.
- **Fallos que dependen del momento:** I-06 muestra que un fallo así puede pasar varias ejecuciones sin aparecer. Que
  no se repitiera en cuatro ejecuciones de P28 no prueba que no exista otro de ese tipo.

**Acciones pendientes:**

| Riesgo o evidencia faltante | Acción |
|---|---|
| Pago y correo probados solo con dobles (RF8, RF11 y RF14) | Repetir P11, P12, P19, P20 y P29 con el sandbox de un proveedor real |
| Móvil solo emulado | Repetir los recorridos críticos en un teléfono físico |
| Dos clientes comprando la última unidad | Prueba de concurrencia del stock |
| Dos administradores editando el mismo producto | Prueba de edición concurrente |
| Caídas no probadas de payments, clients, el Auth Service, Vault, MongoDB, GraphQL y analytics | Fichas como P07 y P28 para esos servicios |
| Otro fallo que dependa del momento, como I-06 | Repetir P27 y P28 más veces |
| Pruebas no críticas con una sola ejecución en la versión final | Repetirlas en otra ejecución, también en móvil |

## 9. Componentes condicionales: analítica y gRPC

Se mantienen las dos decisiones de la Unidad 2, porque los motivos siguen vigentes y ahora tienen un consumidor real
en el frontend:

- **ADR-01, analítica separada.** El reporte de ventas del dueño (RF9) se calcula en `analytics`, alimentado por los
  eventos de pedidos, para no cargar a `orders` con consultas de agregación. En esta unidad se integró con la pantalla
  `reporte.html`, que muestra el total, el detalle por producto y la frescura de los datos (hasta qué evento está
  procesado y cuánto retraso se acepta). P30 comprobó que el total coincide con la suma de los pedidos pagados en
  MongoDB y que un perfil sin permiso recibe el rechazo.
- **ADR-02, gRPC para el seguimiento de pedidos.** `orders` publica los eventos de pedidos por gRPC con TLS; los
  consumen `analytics` y el gateway, que los convierte en SSE para el panel de despacho (RF13). En esta unidad se
  integró `despacho.html`, que muestra en vivo los pedidos pagados en orden de llegada. P27 midió que el evento de un
  pago llega al panel en menos de 5 s y P28 comprobó que, si `orders` se reinicia, el panel se reconecta solo con
  `Last-Event-ID` y sigue recibiendo eventos, sin perder los que llegaron durante la reconexión (incidencia I-06).

## 10. Entregables y cómo reproducir

| Entregable | Dónde está |
|---|---|
| Aplicación integrada | `frontend/`, `backend/`, `docker-compose.yml`, `Dockerfile`; contratos vigentes en [`CONTRATOS.md`](CONTRATOS.md), con un único cambio aditivo respecto de la Unidad 2 (S01 y S02 informan `agotado`, I-07); datos ficticios en `backend/seed.py` |
| Informe | Este documento |
| Matriz de trazabilidad | `validacion/matriz_trazabilidad.csv` (editable, separada por punto y coma) y la conclusión por requisito en `validacion/05_resultados.md` |
| Paquete de evidencias | `evidencias/`, con una carpeta por versión (la final es `v2.6/`), su índice `evidencias/INDICE.md` y el registro de cada ejecución en `evidencias/<versión>/<ejecución>/REGISTRO.md` |
| Pruebas y reproducción | `tests/e2e/recorridos.py` (recorridos desde el frontend), `tests/e2e/responsivo.py` (apoyo del protocolo responsivo), `tests/test_backend.py` (42 pruebas de API) y `validacion/03_protocolo_responsivo.md` |
| Bitácora y contribuciones | `BITACORA.md` (incrementos y versiones), `validacion/04_incidencias.md` y la sección 11 de este informe |

**Cómo reproducir:** levantar el sistema, volver al estado inicial y repetir las pruebas está explicado paso a paso
en [`INICIO.md`](INICIO.md). Requieren intervención manual: confirmar un pago (`scripts/simular_pago.py`, porque el
proveedor es un doble de prueba), leer el código de verificación del registro (`scripts/ver_correo.py`, porque el
correo es un doble de prueba) y la revisión visual de las capturas del protocolo responsivo.

## 11. Aportes de cada integrante

Nos repartimos el trabajo por mitades. Cada uno quedó a cargo de ocho flujos, los mismos que aparecen como
responsables en la línea base, y de la mitad de las tareas de validación y documentación. El protocolo lo revisamos
juntos antes de ejecutarlo.

**Integración del frontend con el backend**

| Aporte | Responsable | Respaldo |
|---|---|---|
| F01 Iniciar y cerrar sesión (login real, sesión con vencimiento, redirección por perfil) | Jaime | INC01, `frontend/api.js`, `frontend/formularios.js` |
| F02 Mantener el inventario | Benjamín | INC02, `frontend/inventario.html`, `frontend/inventario.js` |
| F03 Carta conectada a la API | Jaime | INC05, `frontend/productos.js`, `frontend/render.js` |
| F04 Carrito con pedido real y límite de 50 unidades | Jaime | INC05, `frontend/carrito.js`, `frontend/formularios.js` |
| F05 Pago con el proveedor de prueba | Jaime | INC05, `frontend/pago.html`, `frontend/formularios.js` |
| F06 y F07 Mis pedidos con GraphQL, anulación y boleta | Jaime | INC07, `frontend/mis_pedidos.html` y `.js` |
| F08 Registro y verificación del correo | Benjamín | INC06, `frontend/registrarse.html`, `frontend/verificar_correo.html`, `scripts/ver_correo.py` |
| F09 Mi cuenta | Benjamín | INC07, `frontend/mi_cuenta.html` y `.js` |
| F10 Contacto | Benjamín | INC06, `frontend/contacto.html` |
| F11 y F12 Administración de clientes, usuarios y perfiles | Benjamín | INC08, `frontend/administracion.html` y `.js` |
| F13 Panel de despacho en vivo (eventos gRPC convertidos en SSE y leídos con `fetch`) | Jaime | INC08, `frontend/despacho.html` y `.js` |
| F14 Panel del cajero | Benjamín | INC08, `frontend/cajero.html` y `.js` |
| F15 Reporte de ventas | Jaime | INC08, `frontend/reporte.html` y `.js` |
| Arranque con Docker Compose y logs de evidencia por contenedor | Benjamín | INC03, INC04, `docker-compose.yml`, `backend/preparar.py` |
| Tablas apiladas en móvil (corrección de I-05) | Benjamín | INC10, versión v2.4 |
| Panel de despacho que no pierde pedidos al reconectarse (corrección de I-06) | Jaime | INC11, versión v2.5 |
| Carta que marca los productos sin stock (corrección de I-07) | Benjamín | INC12, versión v2.6 |
| Pago que indica cómo confirmar el pago simulado (corrección de I-08) | Jaime | INC12, versión v2.6 |

**Resumen**

| Integrante | Flujos a cargo | Validación y documentación |
|---|---|---|
| Jaime | F01, F03, F04, F05, F06, F07, F13 y F15 (8) | Fichas y pruebas de RC1, F13 y F15; ejecuciones en escritorio (en la versión final, RUN15, RUN16 y RUN19); registro de incidencias y correcciones de I-06, I-08 e I-09; diagrama |
| Benjamín | F02, F08, F09, F10, F11, F12, F14 y F16 (8) | Línea base; fichas y pruebas de RC2, RC3, F10 a F12 y F14; ejecuciones en móvil y protocolo responsivo (en la versión final, RUN17, RUN18 y P31-v4); correcciones de I-05 e I-07; resultados y matriz |
